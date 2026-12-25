# API 与 Webhook：让 `my-site` 和外部世界接上

> **层次**：核心主线（必读） · 第 29 章 / 30 · 项目：`my-site`
>
> **这一章解决**：用 REST API 读写仓库数据，用 Webhook 接收事件，知道认证、限流和验签怎么做。
>
> **接着上一章**：安全设置做完了。最后一章把 GitHub 从一个网页变成可以被脚本调用的平台。
>
> **上一篇**：[安全与权限：密钥泄露之后，删文件已经晚了](28-security-permissions.md)

很多自动化不需要写 Action：你在自己的服务器上定时检查 Issue，外部系统要在发布时发通知，或者想批量给仓库打标签。这些都要通过 API 或 Webhook 完成。

## REST API：先跑通一个请求

GitHub REST API 的根地址是 `https://api.github.com`。用 curl 查 `my-site` 的仓库信息：

```bash
curl -s \
  -H "Accept: application/vnd.github+json" \
  -H "Authorization: Bearer $GH_TOKEN" \
  -H "X-GitHub-Api-Version: 2022-11-28" \
  https://api.github.com/repos/你的用户名/my-site
```

返回的 JSON 里有 `full_name`、`default_branch`、`html_url`、`visibility`、`stargazers_count` 等字段。几个细节：

- `Accept` 和 `X-GitHub-Api-Version` 指定 API 版本，避免默认行为变化。
- `Authorization` 用 Bearer token。**不要把 token 拼在 URL 的 `?access_token=` 里**，会被日志和代理记录下来。
- 未认证调用每小时只有 60 次；认证后一般 5,000 次/小时。检查余额：

  ```bash
  curl -s -H "Authorization: Bearer $GH_TOKEN" https://api.github.com/rate_limit
  ```

  返回里的 `resources.core.remaining` 就是剩余次数。

### 创建 Issue

```bash
curl -s -X POST \
  -H "Accept: application/vnd.github+json" \
  -H "Authorization: Bearer $GH_TOKEN" \
  -H "X-GitHub-Api-Version: 2022-11-28" \
  https://api.github.com/repos/你的用户名/my-site/issues \
  -d '{"title":"发布后检查移动端","body":"v1.0.0 发布后复查 375px 宽度。","labels":["task"]}'
```

成功返回 `201 Created`，JSON 里有 `number`、`html_url`。常见错误：

- `401 Bad credentials`：token 错、过期，或少了 `Bearer`。
- `403 Resource not accessible by integration`：token 权限不够，特别是 fine-grained token 没勾 Issues 写权限。
- `422 Unprocessable Entity`：缺 `title` 或字段格式错，看返回的 `errors` 数组。
- `404 Not Found`：仓库名错，或者 token 没权限访问私有仓库。

### 分页和筛选

列表接口默认每页 30 条，通过 `per_page`（最大 100）和 `page` 翻页；响应头 `Link` 里有 `next` / `last` 地址。筛选用查询参数，例如：

```
/repos/{owner}/{repo}/issues?state=open&labels=bug&per_page=100
```

注意 `/issues` 也会返回 PR（PR 在 API 里本质是 Issue），要过滤 `pull_request` 字段。

## `gh api`：省掉认证和拼 URL

```bash
gh api repos/你的用户名/my-site/issues --paginate
gh api repos/你的用户名/my-site/issues --method POST -f title="测试" -f body="来自 gh api"
gh api graphql -f query='{ viewer { login } }'
```

`--paginate` 自动翻页；`-f` 传字符串，`-F` 传数字/布尔。日常脚本用 `gh api` 比手写 curl 少很多样板。

## GraphQL：一次取多个资源

GraphQL 端点只有一个：`https://api.github.com/graphql`，用 POST。适合“一次要仓库、Issue、PR、release 多个字段”的场景，减少请求数：

```graphql
query {
  repository(owner: "你的用户名", name: "my-site") {
    name
    issues(first: 5, states: OPEN) {
      nodes { number title labels(first: 3) { nodes { name } } }
    }
    releases(first: 1) { nodes { tagName publishedAt } }
  }
}
```

```bash
gh api graphql -f query='query { repository(owner: "你的用户名", name: "my-site") { name } }'
```

GraphQL 的错误可能在 `errors` 数组里而 HTTP 仍是 200，写脚本时要同时检查。

## Webhook：让 GitHub 主动通知你

REST API 是你去问，Webhook 是 GitHub 主动推。仓库 **Settings → Webhooks → Add webhook**：

- **Payload URL**：你的服务地址，比如 `https://example.com/hooks/github`。
- **Content type**：`application/json`。
- **Secret**：填一个随机字符串，用来验签。
- **Events**：选 `Issues`、`Pull request`、`Release`、`Push` 等。
- **Active**：勾上。

事件发生时，GitHub 发一个 POST，带这些头：

```
X-GitHub-Event: issues
X-GitHub-Delivery: 72d3162e-cc78-11e3-81ab-4c9367dc0958
X-Hub-Signature-256: sha256=...
```

处理逻辑至少要做三件事：

1. **验签**：用 secret 和**原始请求体**算 HMAC SHA-256，和 `X-Hub-Signature-256` 比较。不要用解析后的 JSON 重新序列化，字段顺序会变导致验签失败。
2. **按事件类型分发**：`issues` 的 `action` 可能是 `opened`、`closed`，只处理你关心的。
3. **快速返回 2xx**：GitHub 期待 10 秒内响应，超时会重试。耗时任务丢队列异步做。重试可能重复，处理要幂等（用 `X-GitHub-Delivery` 去重）。

本地调试可以用 smee.io 或 ngrok 把公网地址转到 localhost，不需要先买服务器。

## 选 Webhook 还是 GitHub App

- **Webhook**：仓库级配置，发事件，不需要安装授权。适合简单通知和内部自动化。
- **GitHub App**：可以请求细粒度权限、安装到多个仓库、用 installation token 调 API；适合要做成产品、被别人安装的集成。
- **OAuth App**：代表用户操作，权限通常比 App 大（经典 OAuth App 拿 `repo` scope 就是全仓库），今优先考虑 GitHub App 或 fine-grained PAT。

权限最小化在哪种方式都成立。为 `my-site` 做的简单通知，一个仓库 Webhook 就够；要和外部 SaaS 集成，优先官方 App。

## 安全与限流

- token 存环境变量或 Secret，不写进代码和 URL。
- Webhook secret 用随机值，验签失败直接返回 400/401，不处理。
- 给脚本用 fine-grained token，限定到单个仓库和必要权限。
- 注意限流：认证 5,000 次/小时，GitHub App 更高；批量操作看 `x-ratelimit-remaining`，必要时等待重置或分批。
- 日志不要打完整 token、请求体里的敏感字段。

## 新手最容易翻车的地方

- **在 URL 里放 `?access_token=`**：泄露到日志。用请求头。
- **不验 Webhook 签名**：任何人都能伪造 POST 调你的接口。必须验 `X-Hub-Signature-256`。
- **处理超过 10 秒**：GitHub 超时重试，重复执行。先返回，再异步处理。
- **没处理重试幂等**：同一个事件执行两次，创建两条 Issue。按 delivery ID 去重。
- **用 classic PAT 图省事**：权限太大，泄露影响所有仓库。用 fine-grained。
- **把错误响应当成功**：GraphQL 的 200 里可能有 `errors`；REST 也要看状态码和返回体。

## 两个常见问题

**Webhook 一直重试、日志里重复处理怎么办？** 多半是处理超过 10 秒或返回了非 2xx。先把 `X-GitHub-Delivery` 存起来去重，快速返回 202，再异步执行；重试用同一 delivery ID，幂等处理即可。

**REST 返回 403 但 token 看起来没错？** 先看响应体和 `X-RateLimit-Remaining`：可能是限流，也可能是 fine-grained token 没勾对应仓库权限。打印 `X-Accepted-GitHub-Permissions` 或响应里的 message，比猜快。

**GraphQL 明明报错，HTTP 状态却是 200？** GraphQL 把业务错误放在 `errors` 数组里，HTTP 仍可能 200。脚本必须检查 `errors`，不能只看状态码。`gh api graphql` 返回的 JSON 同样如此。

## 最后一条建议

API 调用的第一原则是把 token 当密码，第二原则是处理失败：网络会断、限流会来、Webhook 会重试。脚本里给请求设超时、检查状态码、按 `Retry-After` 等待、记录 `X-GitHub-Delivery` 去重。先用 `gh api` 把请求调通，再移植到正式代码，能省掉大量认证和编码问题。

日常先用 `curl -i` 或 `gh api --include` 看响应头，确认限流、分页和错误信息；把常用请求写成脚本前，先手动跑通一次。API 变更时官方会在响应头里给弃用提示，脚本要记录这些头，方便排查。

把 API 版本写进请求头而不是依赖默认值，GitHub 升级 API 时你会更早收到提示；Webhook 的 secret 也要定期轮换，轮换时先配置新 secret 并允许双 secret 过渡，再删旧的。

处理分页时优先用 `--paginate` 或跟随 `Link` 头，不要自己猜总页数。

Webhook 重试有上限，别把它当消息队列；关键业务要用自己的队列持久化事件。

## 记住这两件事

1. REST 调 `https://api.github.com`，带 `Authorization: Bearer` 和 `X-GitHub-Api-Version`；认证后 5,000 次/小时，用 `gh api` 省样板。
2. Webhook 要验 `X-Hub-Signature-256`、快速返回 2xx、异步处理并幂等，token/secret 不进日志。

## 下一站

主线到这里结束。把前面的 Issue、PR、CI、Pages、Release、安全设置串起来，做一遍毕业项目：

[开源项目毕业设计：从零发布一个可维护的 RepoPulse →](Y2-open-source-capstone.md)

**配套练习**：[练习 33：GitHub API 集成](../exercises/exercise-33-github-api-integration.md)（本章学完即可做；练习 39 是整套教程的毕业交付。）

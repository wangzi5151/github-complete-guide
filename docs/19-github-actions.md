# GitHub Actions：让机器每次替你检查 `my-site`

> **层次**：核心主线（必读） · 第 19 章 / 30 · 项目：`my-site`
>
> **这一章解决**：写第一个工作流，在 push 和 PR 时自动跑链接检查。
>
> **接着上一章**：PR 靠人看容易漏。把机械检查交给 Actions，人只负责真正需要判断的部分。
>
> **上一篇**：[Code Review：别只说 LGTM，也别把审查变成挑刺](18-code-review.md)

先写一个不依赖任何第三方包的检查脚本。它扫描 `index.html` 里所有相对 `href` / `src`，确认目标文件存在：

```javascript
// scripts/check-links.mjs
import { readFileSync, existsSync } from "node:fs";
import { resolve, dirname } from "node:path";

const file = "index.html";
const html = readFileSync(file, "utf8");
const pattern = /(?:href|src)="([^"]+)"/g;
let match;
let failures = 0;

while ((match = pattern.exec(html)) !== null) {
  const target = match[1];
  if (/^(https?:|mailto:|#|data:)/.test(target)) continue;
  const path = resolve(dirname(file), target.split("#")[0]);
  if (!existsSync(path)) {
    console.error(`Broken local link: ${target}`);
    failures += 1;
  }
}

if (failures > 0) {
  console.error(`${failures} broken link(s) in ${file}`);
  process.exit(1);
}
console.log(`All local links OK in ${file}`);
```

本地跑一下：

```bash
node scripts/check-links.mjs
# All local links OK in index.html
```

然后提交这个脚本。CI 配置要放到仓库根目录的 `.github/workflows/ci.yml`，注意是 `workflows` 复数：

```yaml
name: CI

on:
  push:
    branches: [main]
  pull_request:
  workflow_dispatch:

permissions:
  contents: read

jobs:
  links:
    runs-on: ubuntu-latest
    steps:
      - name: Checkout
        uses: actions/checkout@v7

      - name: Set up Node
        uses: actions/setup-node@v7
        with:
          node-version: 22

      - name: Check local links
        run: node scripts/check-links.mjs
```

逐段解释：

- `on`：触发事件。推到 `main`、开/更新 PR、也可以手动点按钮运行（`workflow_dispatch`）。
- `permissions: contents: read`：只给只读权限，最小权限原则。第 28 章会展开。
- `jobs.links`：一个任务，名字叫 `links`。`runs-on` 选 GitHub 提供的 Ubuntu 虚拟机。
- `steps`：按顺序执行。先用官方 action 拉代码，再装 Node 22，最后跑脚本。
- `uses: actions/checkout@v7`：引用市场里的 action；版本号要固定，不要写 `@main`。
- `run:`：在虚拟机上执行的 shell 命令。
- 每个 step 成功才会继续；失败则整个 job 红。

## 提交并在 PR 里看结果

开一个分支试一下：

```bash
git switch -c ci/link-check
git add scripts/check-links.mjs .github/workflows/ci.yml
git commit -m "ci: add local link checker workflow"
git push -u origin ci/link-check
```

在 GitHub 上开 PR 后，页面底部会出现 **Checks**，点进去能看到 `CI / links` 在跑。第一次通常 15–30 秒。日志里能看到：

```
Run node scripts/check-links.mjs
All local links OK in index.html
```

如果故意把 `index.html` 里一个 `href` 改成不存在的文件，再 push，检查会变红并退出码 1，PR 显示 `Some checks were unsuccessful`。修好再 push，同一分支会重新触发，变绿。合并后这条检查也会在 `main` 的每次 push 上跑。

## 工作流的几个常用概念

- **事件**：`push`、`pull_request`、`schedule`（cron）、`workflow_dispatch`、`release`。`on: push` 和 `on: pull_request` 同时配时，同一条 PR 分支推送可能触发两次，正常。
- **上下文**：`${{ github.ref }}`、`${{ github.event_name }}`、`${{ github.repository }}`。例如在日志里打印 `echo "ref=${{ github.ref }}"`。
- **环境变量**：`env:` 定义在 workflow/job/step 级；敏感值用 `secrets`，不要写进 YAML。
- **依赖关系**：多个 job 时用 `needs: build` 控制顺序；默认并行。
- **矩阵**：`strategy.matrix.node: [20, 22]` 可以一次跑多个版本，第 W9 章会展开。
- **缓存**：`actions/setup-node` 配 `cache: npm` 或 `pnpm`，省安装时间。

## 常见报错和坑

**`Invalid workflow file: .github/workflows/ci.yml`**：YAML 缩进错了。YAML 用空格，不用 Tab；`steps` 下的 `-` 对齐要一致。错误行号通常能指出问题。

**工作流根本没触发**：文件放成了 `.github/workflow/`（少了 s），或者当前分支没有这个文件，或者仓库 Settings → Actions 被禁用。`workflow_dispatch` 可以在 Actions 页面手动运行，适合排查。

**`Error: Cannot find file 'scripts/check-links.mjs'`**：忘了 `actions/checkout`，或者文件没提交到触发分支。检查 `git ls-files scripts/`。

**`npm ERR!` / `node: command not found`**：用了 `setup-node` 但版本写错，或者步骤顺序不对。确认 `node --version` 能输出。

**PR 里 Secrets 为空**：来自 fork 的 PR 默认拿不到仓库 Secrets，这是安全设计。需要密钥的检查不要依赖 fork PR 直接跑，或用 `pull_request_target` 要把权限收得很紧（不要把不可信代码 checkout 后执行）。

**`Resource not accessible by integration`**：`GITHUB_TOKEN` 权限不够。在 workflow 里显式写 `permissions`，或者检查仓库设置。

**日志里输出了密钥**：立刻吊销并删除 secret，重写日志没有必要；GitHub 会尝试打码，但不要依赖它。

## 安全提醒

Actions 能运行任意命令，安全边界要想清楚：

- **固定 action 版本**：`@v7` 比 `@main` 稳，敏感仓库可以固定到 commit SHA。
- **最小权限**：默认 `contents: read`，需要写 Issue/PR 再单独开 `issues: write`、`pull-requests: write`。
- **不要在 `pull_request_target` 里运行 PR 的代码**：那是给需要仓库权限的场景用的，直接 checkout 不可信分支会有注入风险。
- **Secrets 不写进日志**：`echo ${{ secrets.TOKEN }}` 这种绝对不要。用 `::add-mask::` 只能兜底。
- **第三方 action 要看过源码再用于生产**：尤其是要拿 secrets 的步骤。

## 新手最容易翻车的地方

- **把工作流写在仓库根目录**：必须是 `.github/workflows/*.yml`。
- **只配 `push` 不配 `pull_request`**：合并前看不到检查，合并后才发现红。两个都配。
- **每次 PR 都触发全量发布**：部署类工作流要加分支/标签条件，检查类才适合每条 PR 跑。
- **脚本本地能跑 CI 报错**：环境差异（Node 版本、路径大小写、缺少依赖）。CI 里显式写版本和安装步骤。
- **把 `node_modules` 提交上去**：CI 应该 `npm ci` 安装，不是提交依赖。
- **工作流失败但 PR 还能合**：需要在分支保护里勾选 “Require status checks to pass” 才会真正拦住，第 28 章配置。

## 本地复现、缓存和并发组

调试工作流时，不用每次都推上去等：

```bash
# 需要 Docker 和 act 工具
act pull_request
```

更常见的是先在本地把 `run` 里的命令原样跑一遍：`node scripts/check-links.mjs`，确认脚本本身没问题，再怀疑 YAML。

缓存依赖能明显缩短时间。Node 项目：

```yaml
- uses: actions/setup-node@v7
  with:
    node-version: 22
    cache: npm
```

注意 `cache` 要求仓库里有 `package-lock.json` 之类的锁文件，否则会报找不到缓存路径。用 pnpm 就把 `cache` 改成 `pnpm`，并在前面装好 pnpm。

同一个分支连续推送时，旧的运行可能已经没意义。用 `concurrency` 取消旧任务：

```yaml
concurrency:
  group: ci-${{ github.ref }}
  cancel-in-progress: true
```

部署类工作流不要随便 `cancel-in-progress: true`，避免取消正在发布的任务导致半成品；第 20 章的 Pages 工作流就设成 `false`。

多个 Node/Python 版本一起测用矩阵：

```yaml
strategy:
  matrix:
    node: [20, 22]
steps:
  - uses: actions/setup-node@v7
    with:
      node-version: ${{ matrix.node }}
```

矩阵会让任务数翻倍，公开仓库免费但也要注意总时长；私有仓库会消耗 Actions 分钟数。

## 两个常见问题

**为什么工作流显示成功，但脚本其实失败了？** 检查 `run` 命令的退出码：脚本捕获异常后仍以 0 退出，Actions 会认为成功。脚本里失败要 `process.exit(1)` 或让异常抛出。

**为什么 fork 来的 PR 里没有 Secrets？** GitHub 默认不把仓库 Secrets 暴露给 fork PR，防止泄露。需要密钥的检查不要依赖 fork PR 直接跑；确实要跑，用 `pull_request_target` 也要严格限制权限并且不执行不可信代码。

## 最后一条建议

工作流文件也是代码，改动应该走分支和 PR，不要直接在 main 上改。第一次写建议从最小可用开始：一个触发事件、一个 job、一个检查命令，确认跑通后再加矩阵、缓存、并发控制。每次加东西都问：它失败时能不能真的拦住问题？如果不能，就只是心理安慰。

Actions 日志是排错的第一现场，不要只看红绿。点进失败的 job，展开失败步骤，读最后 20 行；如果是依赖下载失败，先重跑一次，再查网络和版本锁定。

## 记住这两件事

1. 工作流放在 `.github/workflows/*.yml`，结构是 `on` + `jobs` + `steps`，先 checkout 再跑命令。
2. 权限默认只读、action 锁定版本、不要把 Secrets 写进日志；检查类工作流同时监听 push 和 pull_request。

## 下一章

[第 20 章：把 `my-site` 发布到 GitHub Pages →](20-github-pages.md)

**配套练习**：[练习 7：使用 GitHub Actions](../exercises/exercise-7-github-actions.md)（本章学完即可做；练习 12 会搭更完整的 CI/CD 流水线。）

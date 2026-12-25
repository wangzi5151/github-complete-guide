# GitHub CLI (`gh`)：把网页上的操作搬回终端

> **层次**：核心主线（必读） · 第 26 章 / 30 · 项目：`my-site`
>
> **这一章解决**：安装并登录 `gh`，用它查 Issue、切换 PR、看 CI 日志、建 Release。
>
> **接着上一章**：`my-site` v1.0.0 发出去了。现在把重复的网页点击换成命令，尤其适合每天开好几个 PR 的人。
>
> **上一篇**：[标签与发布：给 `my-site` 打上 v1.0.0](25-tags-releases.md)

`gh` 是 GitHub 官方命令行工具。它不替代 Git，管的是 Git 之外那层：Issue、PR、Actions、Release、API。装好之后不用切浏览器，很多事在仓库目录里一条命令就完成。

## 安装与登录

各平台安装：

```bash
# macOS
brew install gh

# Windows
winget install --id GitHub.cli

# Debian / Ubuntu（官方源）
type -p curl >/dev/null || sudo apt install curl -y
curl -fsSL https://cli.github.com/packages/githubcli-archive-keyring.gpg | sudo dd of=/usr/share/keyrings/githubcli-archive-keyring.gpg
sudo chmod go+r /usr/share/keyrings/githubcli-archive-keyring.gpg
echo "deb [arch=$(dpkg --print-architecture) signed-by=/usr/share/keyrings/githubcli-archive-keyring.gpg] https://cli.github.com/packages stable main" | sudo tee /etc/apt/sources.list.d/github-cli.list > /dev/null
sudo apt update && sudo apt install gh -y
```

装完验证：

```bash
gh --version
gh auth login
```

登录会问你：

1. 登录哪个主机：`GitHub.com`。
2. 协议：`SSH` 或 `HTTPS`。如果你第 04 章配了 SSH，选 SSH，它还会问要不要上传公钥。
3. 认证方式：浏览器登录（推荐）或粘贴 token。
4. 浏览器打开一个一次性验证码，输入后授权。

完成后再查状态：

```bash
gh auth status
```

应该显示 `✓ Logged in to github.com account 你的用户名`，以及 token 权限。不要把 `gh auth token` 的输出贴到任何地方——它就是你的访问凭证。共用电脑用完 `gh auth logout`。

## 常用命令：从仓库到 PR

在 `my-site` 目录里试：

```bash
# 在浏览器打开当前仓库
gh repo view --web

# 克隆仓库
gh repo clone 你的用户名/my-site

# 看 Issue 列表（表格）
gh issue list
# 1  OPEN  刷新页面后深色模式选择丢失  bug  2026-12-25

# 新建 Issue
gh issue create --title "添加 404 页面" --label enhancement --body "见 README 路线图"

# 查看第 1 条 Issue
gh issue view 1

# 关联 PR：查看当前 PR
gh pr status

# 列出 PR
gh pr list

# 在浏览器打开某个 PR
gh pr view 2 --web

# 把某个 PR 拉到本地（自动建分支）
gh pr checkout 2

# 看 PR 的 diff 和检查结果
gh pr diff 2
gh pr checks 2
```

`gh pr checks 2` 的输出会直接列每个检查的状态，红了可以加 `--watch` 实时刷新：

```
links   pass   18s   https://github.com/.../actions/runs/123
```

审查 PR：

```bash
gh pr review 2 --approve -b "链接检查通过，本地也验证了 375px 宽度。"
gh pr review 2 --request-changes -b "按钮缺少 aria-pressed，见行内评论。"
```

合并：

```bash
gh pr merge 2 --squash --delete-branch
```

它会按仓库允许的方式合并，并删除远程和本地分支。分支保护不满足时会报错，把原因告诉你。

## 看 Actions 和 Release

```bash
# 最近的工作流运行
gh run list

# 实时盯某次运行
gh run watch

# 看失败日志
gh run view 123456 --log-failed

# 手动触发 workflow_dispatch
gh workflow run ci.yml

# 发布
gh release list
gh release create v1.0.1 --generate-notes
gh release download v1.0.0
```

`gh run watch` 在等 CI 时很有用，不用反复刷页面。`gh run view --log-failed` 只打印失败步骤的日志，排查最快。

## `gh api`：不用手动拼 curl

```bash
gh api repos/你的用户名/my-site
gh api repos/你的用户名/my-site/issues --method POST -f title="测试" -f body="来自 gh api"
gh api rate_limit
```

`-f` 传字符串，`-F` 传类型（数字、布尔等）。第 29 章会讲 REST API 的细节；`gh api` 的好处是自动带上你的认证，不用自己处理 token。

## 别名和配置

```bash
gh alias set prs "pr list --state open"
gh alias set ci "run list --limit 10"
gh config set editor "code --wait"
gh config set git_protocol ssh
```

`gh prs`、`gh ci` 之后就能用。`gh config list` 查看当前配置。别把别名设得太怪，换台机器会不习惯。

## 常见报错

**`To get started with GitHub CLI, please run: gh auth login`**：没登录，或者 token 过期。重新 `gh auth login`。

**`HTTP 403: Resource not accessible by integration`**：token 权限不够，或者你在 Actions 里用 `GITHUB_TOKEN` 访问了没授权的接口。普通用户登录后一般不会遇到，检查是不是设置了权限受限的 `GH_TOKEN` 环境变量。

**`gh: command not found`**：没装或 PATH 没更新。重开终端，`which gh` 确认。

**`Could not resolve to a PullRequest with the number of 999`**：PR 编号不存在，或者当前目录对应的 remote 不是你以为的仓库。`gh repo view` 确认。

**`gh pr checkout` 报分支已存在**：本地有同名分支。先切过去 `git switch 分支` 或删掉再试。

**访问慢/超时**：`gh` 走 HTTPS，可以设 `HTTPS_PROXY` 环境变量；它和 Git 的 SSH 代理是两回事。

## 安全提醒

- `gh auth token` 等价于密码，别贴聊天、别写进脚本提交。
- CI 里优先用 `secrets.GITHUB_TOKEN`，权限按需给。
- 公共电脑登录后用 `gh auth logout`，或者用 `GH_TOKEN` 环境变量临时覆盖。
- 定期在 GitHub **Settings → Applications** 查看已授权的应用，撤销不用的。

## 新手最容易翻车的地方

- **以为装了 `gh` 就不用配 Git 身份**：`gh` 管 GitHub 平台操作，提交署名还是 `user.name` / `user.email`（第 05 章）。
- **在错误目录运行 `gh pr`**：`gh` 靠 git remote 找仓库，先确认 `git remote -v`。
- **用 `gh pr merge` 绕过审查**：分支保护会拦；别为了省事去找管理员关规则。
- **把 `--admin` 当默认**：绕过保护的合并要非常明确，别写进脚本。
- **不看 `gh pr checks` 就合**：CI 红着也能操作说明保护没配好，回第 23 章检查。

## 两个常见问题

**`gh` 和 Git 的认证是同一套吗？** 不是。`gh auth login` 认证的是 GitHub API/网页操作，并可以顺便配置 Git 用 SSH 或 HTTPS；`git push` 走的是 SSH 密钥或 credential helper。两者都要配，`gh auth status` 只说明前者。

**怎么让 `gh` 用不同的账号？** `gh auth switch` 在已登录账号间切换；`gh auth login` 可以再添加账号。脚本里需要临时覆盖时用 `GH_TOKEN` 环境变量，不要改全局登录状态。

**`gh pr checkout` 会改本地分支吗？** 它会 fetch PR 的分支并在本地创建同名分支（必要时带前缀）。如果本地已有同名分支，先切过去或删掉；在 PR 分支上不要顺手改无关文件，避免把额外提交推回 PR。

**想写脚本批量操作，用 `gh` 还是 API？** 简单查询、评论、创建 PR 用 `gh` 最快；需要复杂 JSON 处理、分页、GraphQL 时用 `gh api` 或 Octokit。脚本里不要解析人类可读输出，加 `--json` 拿结构化数据，例如 `gh pr list --json number,title,state`。

## 最后一条建议

把常用的几条 `gh` 命令记在 shell history 或团队文档里，比装一堆插件有用：`gh pr checkout`、`gh pr checks`、`gh run watch`、`gh issue create`。不要把 `gh` 当唯一入口，网页在改模板、看 diff、处理权限时仍然更直观，两者按场景切换。

另外，`gh` 的补全脚本可以加到 shell 配置里（bash/zsh/fish 都有对应命令），能少记很多参数。团队脚本里用 `gh --json` 输出结构化数据，不要依赖表格排版，版本升级时表格列可能会变。

最后一个习惯：执行任何会改远程状态的命令前，加 `--dry-run`（如果支持）或先 `view` 一遍。`gh` 把危险操作做得很顺手，顺手也意味着容易点错。

如果你在终端里同时管理个人和公司仓库，先 `gh auth status` 看当前账号，再执行 `gh pr create` 之类的写操作；`gh auth switch` 切换账号，避免把公司分支开到个人仓库，或反之。

另外，`gh repo view --json name,defaultBranchRef` 这类结构化输出适合交给 `jq` 处理，写自动化时比解析人类可读表格稳定。

把常用 `gh` 命令写进团队 onboarding 文档，比让每个人自己摸索快。

这些命令在 CI 里同样适用，配合 `GH_TOKEN` 即可。

## 记住这两件事

1. `gh auth login` 后，`gh pr checkout`、`gh run watch`、`gh release create` 能覆盖日常大部分网页操作。
2. `gh` 管平台，Git 管提交；token 等同密码，不要泄露。

## 下一章

[第 27 章：图片和视频太大？用 Git LFS 别把仓库撑爆 →](27-git-lfs.md)

**配套练习**：[练习 11：GitHub CLI 深入使用](../exercises/exercise-11-github-cli.md)（本章学完即可做，练习会把 Issue、PR、Actions 串起来。）

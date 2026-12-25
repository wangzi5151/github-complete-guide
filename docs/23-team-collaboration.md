# 团队协作：权限、分支保护和 CODEOWNERS 怎么落地

> **层次**：核心主线（必读） · 第 23 章 / 30 · 项目：`my-site`
>
> **这一章解决**：把仓库从“只有我能推”变成“几个人能协作但不互相破坏”。
>
> **接着上一章**：Fork 让你能给别人的项目提 PR。现在回到 `my-site`，假设有朋友要一起维护。
>
> **上一篇**：[Fork 与开源贡献：给别人的项目提一个能被接受的 PR](22-fork-contribute.md)

协作不是把人拉进仓库就完了。至少要定三件事：**谁能做什么**、**改动怎么进 main**、**出问题找谁**。

## 先加人，再谈权限

在仓库 **Settings → Collaborators and teams → Add people** 输入对方的 GitHub 用户名，选择权限。个人仓库常见的五档：

| 权限 | 能做什么 | 适合 |
|---|---|---|
| Read | 看代码、开 Issue | 关注项目的人 |
| Triage | 管理 Issue/PR、贴标签 | 社区管理员 |
| Write | 推分支、合并 PR | 日常开发者 |
| Maintain | 管理仓库设置，但不能删仓库/转交 | 核心维护者 |
| Admin | 全部权限，包括删仓库、加人 | 所有者，越少越好 |

给朋友先 **Write** 就够。不要因为“方便”给 Admin——账号一旦被盗，仓库可能被删或转移。组织里用 Team 管理权限，新人进组自动继承，离组即失效，比个人授权好维护。

权限原则：**默认最小，需要再加**。只读的人不需要 Write，能合并的人不需要 Admin。

## 保护 main：让改动必须走 PR

`main` 是发布分支，应该禁止直接推。新仓库用 **Rulesets** 或经典 **Branch protection rule**，路径：

**Settings → Rules → Rulesets → New ruleset → New branch ruleset**

至少勾选：

- **Restrict deletions**：禁止删 main。
- **Require a pull request before merging**：禁止直接 push，必须开 PR。
- **Require approvals**：至少 1 人批准（个人项目可以设为 0，或给自己留一个后门）。
- **Require status checks to pass**：把第 19 章的 `links` 检查设为必需。
- **Require conversation resolution**：评论必须解决。
- **Block force pushes**：禁止强推改写公共历史。

保存后，如果本地直接往 main 推，会看到：

```
remote: error: GH006: Protected branch update failed for refs/heads/main.
remote: error: Changes must be made through a pull request.
```

这不是仓库坏了，是保护生效。正确做法：开分支、推分支、开 PR。

注意：如果只有一个维护者又要求 1 个 Approve，会把自己锁死。要么允许管理员绕过（Ruleset 里有 bypass 设置），要么个人项目先不要求 Approve，只要求 CI。

## CODEOWNERS：让对的人被自动叫来

在 `.github/CODEOWNERS` 写：

```text
# 默认负责人
*                       @你的用户名

# 样式相关找设计同学
/style.css              @designer-username

# CI 配置必须由维护者看
/.github/workflows/      @你的用户名 @co-maintainer
```

PR 改了对应路径时，GitHub 会自动请求这些人的审查。前提是仓库开启了 “Require review from Code Owners” 并且他们有写权限。行内不支持通配符太复杂，路径按 gitignore 风格匹配；最后匹配的规则生效。

CODEOWNERS 不是权限系统，它只负责“叫谁来看”。真正能不能合，仍由分支保护和权限决定。

## 模板、标签和流程

团队协作最怕每个人写法不同。把规范写进仓库，而不是靠口头：

- **Issue 模板**：`.github/ISSUE_TEMPLATE/bug_report.yml`，强制填环境、复现步骤。
- **PR 模板**：`.github/PULL_REQUEST_TEMPLATE.md`，提醒关联 Issue、写验证步骤。
- **标签体系**：`bug`、`enhancement`、`documentation`、`good first issue`、`help wanted`，加上优先级标签。
- **CONTRIBUTING.md**：怎么跑本地、提交说明格式、分支命名、评审要求。
- **Discussions**：开放式的“怎么做更好”放这里，别都塞进 Issue。

这些文件不需要一次写全。先写 PR 模板和 CONTRIBUTING 的三行核心规则，遇到问题再补。

## 评审和沟通的节奏

- **PR 别放太久**：小 PR 当天看，大 PR 拆小。超过两天没人看，作者可以在评论里 @ 一下，但别每小时催。
- **审查 SLA**：团队可以约定 1 个工作日内首次响应；做不到就提前说。
- **决定写回 Issue/PR**：群里聊完的结论要贴回 Issue，不然新人看不到。
- **合并队列**：高并发仓库可以开 Merge queue，PR 通过检查后自动排队合并，避免“两个 PR 都绿，合了一个另一个就红”。
- **每周清理**：过期的 Issue 关掉或标记，长期分支合并或删除，看板对齐。

## 团队里 Actions 的权限边界

- Fork PR 拿不到 Secrets，这是保护；需要跑密钥的任务不要直接挂在 fork PR 上。
- 写 Issue/PR 的自动化，给 `GITHUB_TOKEN` 最小权限（`issues: write` 够就不要 `contents: write`）。
- 环境（Environment）可以设保护规则：部署生产需要审批，Secrets 只在受保护环境可用。第 28 章会扩展到部署环境。

## 常见报错

**`GH006: Protected branch update failed`**：直接推了被保护的分支。开分支走 PR。

**`Required status check "links" is expected`**：PR 还等 CI，或者检查名字和规则里配的不一致。等一会儿，或到 Actions 页看是否根本没触发。

**`At least 1 approving review is required`**：没人批。请有权限的同事 review；不要随便给自己 Approve（GitHub 不允许批准自己的 PR）。

**`CODEOWNERS` 没生效**：文件路径不对（必须在 `.github/CODEOWNERS`、根目录 `CODEOWNERS` 或 `docs/CODEOWNERS`），或者所有者没有写权限，或者没开 “Require review from Code Owners”。

**成员看不到仓库**：对方还没接受邀请，或者权限只给了 Team 但他不在组里。

## 新手最容易翻车的地方

- **给所有人 Admin**：方便一时，风险长期。按角色给。
- **先开保护再教流程**：成员不知道要开分支，天天撞 GH006。先讲一遍，再开规则。
- **一个人维护却要求审批**：把自己锁在 main 外面，只能临时关规则。
- **CODEOWNERS 写了一堆不存在的用户**：不会报错，但也不会真的通知到人。
- **把 Secrets 发给协作者**：应该通过仓库 Secrets 或环境 Secrets，不要发聊天。
- **没有 CONTRIBUTING**：新人靠猜，维护者重复回答同样的问题。

## 两个常见问题

**为什么我不能直接 push main？** 分支保护生效了（GH006）。开分支、推送、开 PR，让检查和你自己或同事的 review 通过后再合并。

**怎么临时让某个维护者绕过规则？** Ruleset 里可以配置 bypass 列表（如 repository admin），但只给极少数人，并记录原因。不要把 bypass 当日常流程，否则保护形同虚设。

## 最后一条建议

团队协作的很多问题不是工具能解决的：规则写清楚、评审及时、权限最小，剩下的靠沟通。新成员加入时给一份 CONTRIBUTING 和一条「从哪个 Issue 开始」的建议，比拉他进十个群有效。移除成员权限和添加权限一样重要，离职或转岗当天就处理。

## 记住这两件事

1. 权限按最小原则给；main 用分支保护要求 PR + CI，管理员越少越好。
2. CODEOWNERS 负责自动请求审查，模板和 CONTRIBUTING 负责统一流程。

## 下一章

[第 24 章：工作流不是背出来的，是按团队规模选出来的 →](24-git-workflow.md)

**配套练习**：[练习 35：GitHub 团队协作](../exercises/exercise-35-github-team-collaboration.md)（本章学完即可做；练习 18 会配置企业级策略。）

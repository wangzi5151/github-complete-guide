# GitHub Projects：把 v1.0 要做的事摊在一张看板上

> **层次**：核心主线（必读） · 第 21 章 / 30 · 项目：`my-site`
>
> **这一章解决**：创建一个关联仓库的项目看板，把 Issue 按状态和优先级排好。
>
> **接着上一章**：`my-site` 已经上线。现在问题不再是“能不能跑”，而是“接下来先做哪个”。
>
> **上一篇**：[GitHub Pages：把 `my-site` 变成一个能发给朋友的网址](20-github-pages.md)

`my-site` 的 v1.0 还有几件事：补「关于」区块（Issue #2）、加 404 页面、检查移动端、准备发布。事情一多，靠脑子记就会漏。GitHub Projects 是一块可以自定义字段和视图的看板，和 Issue、PR 直接联动，不用另开一份任务清单。

## 建项目并关联仓库

进入仓库的 **Projects** 标签页，点 **New project**（或者从个人主页的 Projects 新建）。模板选 **Board** 或 **Table** 都行，名字写 `my-site v1.0`。

关键一步：在项目右上角 **... → Settings → Manage access / Linked repositories**，把 `my-site` 关联进来。关联后，在这个仓库新建的 Issue 和 PR 才能自动出现在项目里；不关联的话，你得手动 Add item，很容易漏。

项目有两种归属：仓库级（跟着仓库走）和个人/组织级（跨仓库）。一个人练手用仓库级最省事；团队多仓库用组织级。可见性有 Public/Private，公开项目别人能看但不能改。

## 看板字段：够用就好

打开默认 Board 视图，一般有三列：Todo、In Progress、Done。这些列来自一个叫 **Status** 的单选字段。建议再加两个字段：

- **Priority**：P0 / P1 / P2，决定先做哪个。
- **Size**：S / M / L，粗略估工作量，别精细到小时。

自定义字段在 **... → Settings → Fields** 里加。不要一开始加十几个字段——填字段本身会变成负担。两三个能帮助你排序的就够。

在 Board 视图里，直接拖动卡片就能改 Status。也可以点开卡片，在右侧栏改 Status、Priority、Assignees、Milestone。

## 把 Issue 放进去

仓库里新建 Issue `#3`：`feat: 添加自定义 404 页面`，标签 `enhancement`，Milestone 选 `v1.0`（如果还没建，先在 Issues → Milestones 建一个）。如果项目已关联仓库并且启用了自动加入，Issue 会出现在 Todo 列。没有的话，在项目里点 **Add item**，搜索 `#3` 加进来。

再把 `#2`「关于我区块」、`#4`「移动端检查」加进来。现在看板长这样：

```
Todo              In Progress        Done
#2 关于我区块      #1 深色模式修复     ...
#3 404 页面
#4 移动端检查
```

（`#1` 已经关闭，会自动落到 Done，或者在视图里被隐藏。）

## 自动化：让状态自己动

Project 自带几个内置工作流，在 **... → Workflows** 里开启：

- **Item added to project → Status: Todo**：新加的 Issue 自动进 Todo。
- **Item closed → Status: Done**：Issue 或 PR 关闭后自动进 Done。
- **Pull request merged → Status: Done**：PR 合并后自动完成对应条目。

这样你不需要每次手动拖。PR 描述里写 `Closes #2`，PR 合并后 Issue 关闭，卡片自动到 Done，三步对齐。

更复杂的自动化可以用 Actions 或 GraphQL API，但小项目别过度设计。

## 视图：同一批数据，不同看法

项目可以有多个视图：

- **Board**：按 Status 分列，日常推进用。
- **Table**：类似表格，适合批量改字段、排序。
- **Roadmap**：按日期排期，需要 Milestone 或日期字段。

每个视图顶部都能筛选和分组，比如：

```
is:open label:bug
```

或者按 Priority 分组。筛选语法和 GitHub 搜索类似，支持 `assignee:@me`、`label:`、`is:issue` 等。视图配置是每个人自己的还是共享的取决于项目和权限，团队里最好把关键视图固定下来。

## Milestone 和 Project 的分工

两者容易混：

| | Milestone | Project |
|---|---|---|
| 作用 | 版本/时间目标，比如 `v1.0` | 工作流和看板 |
| 粒度 | 一个 Issue 属于一个 Milestone | 一个 Issue 可以进多个 Project |
| 展示 | Issue 列表按 Milestone 分组、进度条 | 自定义字段、多视图 |
| 适合 | “这个版本要发什么” | “现在做到哪、谁在做” |

`my-site` 的 v1.0 可以同时用：Issue 挂 Milestone `v1.0`，Project 看状态。两者不冲突。

## 命令行和 API

`gh project list`、`gh project item-add` 可以脚本化；更细的操作走 GraphQL API（第 29 章）。学习阶段先把网页用顺，第 20 道练习会带你建一个完整的看板。

## 新手最容易翻车的地方

- **项目没关联仓库**：新建 Issue 不出现，以为看板坏了。检查 Settings → Linked repositories。
- **看板长期不更新**：卡片永远在 Todo，看板就失去意义。至少每天推进时拖一下，或开内置自动工作流。
- **字段太多**：Priority、Size、Estimate、Start、End、Sprint……填完比写代码还累。先两三个。
- **把 Project 当聊天区**：讨论放在 Issue 评论里，看板只放状态。
- **公开项目暴露内部信息**：公开项目的 Issue 标题和内容所有人可见，敏感项目用私有。
- **用 Projects 替代 Milestone**：发布目标还是用 Milestone，看板负责过程。

## 迭代、视图权限和自动化进阶

团队做双周迭代时，可以加一个 **Iteration** 字段，每个迭代自动生成时间段，把 Issue 拖进对应迭代。注意 Iteration 是组织级项目更完整的功能，个人项目用 Milestone 或日期字段更简单。

Project 的视图也可以共享给不同角色：给维护者一个按 Priority 分组的 Board，给外部贡献者一个只看 `good first issue` 的 Table，避免所有人看到同一堆卡片。公开项目里不要放客户名、内部排期或未公开的安全问题。

内置工作流不够时，可以用 GitHub Actions 配合 `gh project` 或 GraphQL API 自动加卡片、改状态。但先问自己：这个自动化是不是每周能省下十分钟？如果只是“看起来很酷”，维护成本会超过收益。小项目保持三个字段、两个视图、三条自动规则，已经足够。

## 两个常见问题

**为什么新建的 Issue 没出现在看板？** 项目没有关联仓库，或者内置 “Auto-add to project” 工作流没开。到项目 Settings → Workflows 检查，也可以在项目里手动 Add item。

**看板上的卡片和 Issue 状态不同步？** 卡片 Status 是项目字段，不等于 Issue 的 open/closed。开启 “Item closed → Done” 和 “PR merged → Done” 才会自动同步；否则手动拖一下。

## 最后一条建议

看板的目的是让「现在做到哪」一眼可见，不是记录所有细节。卡片标题用动词开头（「修复移动端导航」「添加 404 页面」），一个卡片对应一个 Issue 或 PR；讨论、日志、设计稿都留在 Issue 里。每周花五分钟清理 Done 列和过期卡片，比加十个字段更有效。

## 记住这两件事

1. Project 要先关联仓库，Issue/PR 才能自动进入；Status 字段驱动看板列。
2. 看板只放“状态 + 少量优先级”，Milestone 管版本目标，两者配合。

## 下一章

[第 22 章：Fork 别人的项目，提一个能被接受的 PR →](22-fork-contribute.md)

**配套练习**：[练习 20：GitHub Projects 看板管理](../exercises/exercise-20-project-board.md)（学完本章即可做，正好把 `my-site` 的 v1.0 任务排一遍。）

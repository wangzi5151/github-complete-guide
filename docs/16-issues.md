# Issue：把「页面有问题」写成一条能干活的任务

> **层次**：核心主线（必读） · 第 16 章 / 30 · 项目：`my-site`
>
> **这一章解决**：开一条清晰的 Issue，让问题可复现、可分配、可关闭。
>
> **接着上一章**：README 让人知道项目是什么。现在有人用 `my-site` 时发现了一个问题，需要有个地方记下来。
>
> **上一篇**：[README 与文档：让别人 30 秒看懂 `my-site`](15-readme-docs.md)

先在脑子里过一遍真实场景：你在手机上打开 `my-site`，点了「切换深色」，刷新页面——又变回浅色了。如果你只在群里发一句“深色模式坏了”，三天后没人记得复现步骤，也没人知道修没修。Issue 就是把这句话变成一条有编号、有状态、有关联提交的任务记录。

## 开一条 Issue

打开仓库，点 **Issues → New issue**。标题和正文按下面的结构写：

**标题**：说清现象和触发条件，不要写“有个 Bug”。

- 差：`深色模式有问题`
- 好：`刷新页面后深色模式选择丢失，应记住上次选择`

**正文**：用一个小模板就够：

```markdown
## 现象

点击「切换深色」后页面变深色，但刷新页面立刻回到浅色。

## 复现步骤

1. 打开 https://你的用户名.github.io/my-site/ （或本地 `index.html`）
2. 点击「切换深色」按钮
3. 按 F5 刷新

## 期望结果

刷新后仍保持深色，和上次选择一致。

## 实际结果

刷新后变回浅色，按钮文字也没有变化。

## 环境

- Chrome 131 / macOS 15
- 375px 宽度下同样复现
```

右侧栏可以设置：

- **Labels**：`bug`（修 Bug）、`enhancement`（新功能）、`good first issue`（适合新手）等。
- **Assignees**：谁来做。自己练手就 assign 给自己。
- **Projects / Milestone**：关联到第 21 章的看板或 v1.0 里程碑。
- **Type**：新版 GitHub 有 Type 字段，可选 Bug/Feature/Task。

点 **Submit new issue**，你会得到编号，比如 `#1`。标题下面会显示 `#1 opened by 你的用户名`，这个编号就是以后在提交、PR、评论里引用的地址。

再开一条 `#2`：`feat: 添加关于我区块`，类型选 Feature，正文写清想要的文案和位置。第 17 章会先解决 `#1`。

## Issue 的生命周期

一条 Issue 不是只有开和关：

- **Open**：待处理。
- **Closed**：已解决、已取消或重复。
- **评论**：补充信息、贴截图、@ 负责人。
- **关联提交 / PR**：在提交说明里写 `Closes #1`，PR 合并后自动关闭；提交说明里的 `#1` 会变成可点击链接。
- **引用而不关闭**：写 `Refs #1` 或 `Related to #1`。
- **重新打开**：关闭后发现问题还在，可以 Reopen，保留完整讨论。

关闭关键词不止 `Closes`：`close`、`closed`、`fix`、`fixes`、`fixed`、`resolve`、`resolves`、`resolved` 都行，大小写不敏感。但别把关键词写在不相关的提交里，否则 PR 一合并，Issue 莫名其妙关了。

如果问题敏感（比如安全漏洞、泄露的密钥），**不要开公开 Issue**。用仓库的 **Security → Report a vulnerability** 走私有流程，第 28 章会讲。

## 模板：把格式固定下来

团队里每个人的写法不一样，维护者会疯。可以在仓库建 `.github/ISSUE_TEMPLATE/`：

```text
.github/ISSUE_TEMPLATE/
├── bug_report.yml
└── feature_request.yml
```

GitHub 会在 New issue 时让用户选模板，表单会强制填复现步骤、环境等信息。第 24 道练习会做 Issue Forms，W3 章节有完整 YAML 写法。小项目也可以先用 Markdown 模板（`.md`），不用一上来就上表单。

另外可以设置 **Config** 让空白 Issue 不可用，或者把安全报告、讨论区链接放到新建 Issue 页侧边。

## 用标签和看板管理

Issue 多了以后，靠翻列表是不行的。先建几个基础标签：

| 标签 | 含义 |
|---|---|
| `bug` | 功能不符合预期 |
| `enhancement` | 新功能或改进 |
| `documentation` | 文档问题 |
| `good first issue` | 适合第一次贡献者 |
| `help wanted` | 维护者希望有人接手 |
| `question` | 使用问题，不是 Bug |

第 21 章会把 Issue 拖进 GitHub Projects 看板，形成 Todo / In Progress / Done 三列。标签和看板不冲突：标签说明“是什么”，看板说明“做到哪”。

## 命令行也能开

装了 `gh` 后：

```bash
gh issue create --title "刷新页面后深色模式选择丢失" --label bug --body "见复现步骤..."
gh issue list --label bug
gh issue view 1
```

第 26 章会展开。现在用网页开就很好，界面直观。

## 新手最容易翻车的地方

- **标题太笼统**：“不能用”“有问题”“优化一下”。维护者无法排序，也无法搜索。
- **没有复现步骤**：只说结果不说怎么触发。至少写清浏览器、屏幕宽度、操作顺序。
- **一个 Issue 塞五件事**：讨论会发散，关闭时也不知道关的是哪件。一条 Issue 一个可验证的问题。
- **把 Issue 当聊天**：补充信息可以，但最终结论要回到正文或一条总结评论，别让关键结论埋在 30 条回复里。
- **直接在公开 Issue 贴 token / 密码 / 截图里的个人信息**：打码或走私密渠道。
- **重复开 Issue**：先搜索已有 Issue，重复的可以引用原 Issue 并关闭。

## 搜得到、管得动

Issue 多了以后，搜索语法比翻页有用：

```
is:open label:bug assignee:@me
is:issue created:>2026-12-01
label:enhancement no:assignee
```

在 Issues 列表上方直接输入即可，也支持 `sort:updated-desc` 排序。批量操作可以选中多条 Issue 后统一改标签、指派、关闭；从 Issue 右侧栏可以把它转成 Discussion（适合开放讨论），或在 Issue 里点 “Create a branch” 直接生成关联分支，GitHub 会自动把 Issue 编号带进分支名。

PR 和 Issue 的关联不只 `Closes`：PR 页面右侧 Development 区域可以手动链接 Issue；合并后 Issue 时间线会显示 “closed this as completed in #PR”。如果 Issue 被误关，直接 Reopen，不需要新建一条。

## 两个常见问题

**Issue 和 PR 的编号为什么共用？** GitHub 把它们放在同一个编号空间里，所以 `#1` 可能是 Issue，也可能是 PR。链接前在页面上确认类型，别把 `Closes #3` 指到一个 PR 上。

**为什么我的 PR 没有自动关闭 Issue？** 关键词要出现在 PR 描述或提交说明里，且写法是 `Closes #1`（英文关键词）；只写 `#1` 只关联不关闭。Issue 必须在同一个仓库。

## 最后一条建议

Issue 不是一次性的聊天记录，它应该能被搜索、被引用、被关闭。写完后自己用标题里的关键词搜一下，如果搜不到，说明标题太泛；在正文里放上相关日志、截图和复现命令，比在评论里补十次「还是不行」有用。关闭 Issue 时顺手写一句结论，方便后来的人直接看答案。

## 记住这两件事

1. 好 Issue = 具体标题 + 复现步骤 + 期望/实际结果 + 环境信息。
2. 在 PR 或提交里写 `Closes #编号`，合并后会自动关闭对应 Issue。

## 下一章

[第 17 章：用 Pull Request 修掉 #1，走完一次真正的协作 →](17-pull-requests.md)

**配套练习**：[练习 24：创建 Issue 表单和 PR 模板](../exercises/exercise-24-issue-forms.md)（学完本章可以先看题目；表单配置等第 23 章后再做。）

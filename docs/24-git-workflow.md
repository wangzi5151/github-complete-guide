# Git 工作流：别照抄大厂，按团队规模选一条

> **层次**：核心主线（必读） · 第 24 章 / 30 · 项目：`my-site`
>
> **这一章解决**：GitHub Flow、Git Flow、GitLab Flow、主干开发分别适合谁，以及 `my-site` 该怎么走。
>
> **接着上一章**：权限和分支保护配好了。现在缺一条所有人都知道的“从改代码到上线”的路径。
>
> **上一篇**：[团队协作：权限、分支保护和 CODEOWNERS 怎么落地](23-team-collaboration.md)

工作流不是越复杂越专业。三个人做网站却照搬 Git Flow 的 `develop`、`release`、`hotfix`，每天一半时间在合并分支；五十人做按月发布的客户端却没有发布分支，又会在发版前冻住主干。选工作流只看三件事：**发布节奏**、**团队规模**、**回滚和审计要求**。

## 五种常见工作流一眼对比

| 工作流 | 分支模型 | 适合 | 代价 |
|---|---|---|---|
| 集中式 | 只有 main，直接提交 | 1–2 人小项目、教学 | 冲突多，无法并行评审 |
| GitHub Flow | main + 短功能分支 + PR | 持续部署的 Web 项目 | 依赖 CI 和快速回滚 |
| Git Flow | main + develop + feature/release/hotfix | 有固定发布周期的产品 | 分支多，合并开销大 |
| GitLab Flow | main + 环境分支或发布分支 | 需要分环境/分版本交付 | 分支流向要约定清楚 |
| 主干开发 | 主干 + 极短分支（<1 天）+ 功能开关 | 成熟团队、强自动化 | 对测试和开关要求高 |

下面说每种怎么落地，最后给出 `my-site` 的选择。

## GitHub Flow：一条主线，短分支，PR 合并

这是 GitHub 官方推荐、也是大多数 SaaS 团队在用的流程：

1. `main` 永远可部署。
2. 每做一件事，从 `main` 开一条短分支，名字说明意图（`fix/remember-theme`）。
3. 小步提交，推送到远程。
4. 开 PR，写清改了什么、为什么、怎么验证，关联 Issue。
5. CI 跑测试/检查，至少一人 review。
6. 通过后合并（Squash 或 merge），部署。
7. 删除分支，本地同步。

`my-site` 从第 14 章到现在一直走的就是它：修深色模式开 `fix/remember-theme`，加 CI 开 `ci/link-check`。没有 `develop`，没有长期 `release` 分支。规则只有两条：**main 不能坏**、**分支活得短**。

## Git Flow：有固定发布周期时再用

Git Flow 有两个长期分支：

- `main`：只放正式发布版本，每个提交打标签。
- `develop`：日常集成分支，功能都合到这里。

再加三类短分支：

- `feature/*`：从 develop 切，做完合回 develop。
- `release/*`：发版前从 develop 切，只修 Bug，不接新功能；完成后合到 main 并打标签，同时合回 develop。
- `hotfix/*`：线上紧急修复，从 main 切，修完合 main 和 develop。

它适合有明确版本号、需要旧版本维护的产品，比如客户端、SDK、需要过合规审核的软件。不适合每天发布多次的 Web 服务：`develop` 会长期落后于部署，`release` 分支和主干反复合并，冲突成本很高。Vincent Driessen 最初提出 Git Flow 的文章后来也加了说明：如果团队做持续交付、需要简单流程，建议改用 GitHub Flow。

## GitLab Flow：把环境和版本分开

GitLab Flow 在 GitHub Flow 基础上补了“往哪部署”的问题，有两种常见形态：

- **环境分支**：`main` 合并后自动部署到 staging，再通过 PR 把 `main` 合到 `production` 分支触发生产部署；生产需要回滚就回滚对应分支。
- **发布分支**：从 `main` 按版本切 `release/1.0`，修复先合 main 再 cherry-pick 到发布分支。

它适合需要“测试环境验证后再上生产”或“同时维护多个客户版本”的团队。重点不在分支名字，而在**单向流动**：代码从 main 往环境/发布分支走，修复不要反向偷偷合回 main。

## 主干开发：分支活不过一天

主干开发（Trunk-Based Development）里，开发者每天至少合并一次到主干，分支存活不超过一天；没做完的功能用 Feature Flag 关掉，代码可以先上线但不暴露。它极大减少合并冲突，适合自动化测试齐全、能快速部署和回滚的团队。

代价也明显：

- 没有完善 CI，主干随时红，所有人被堵。
- 功能开关需要清理，否则代码里全是 `if (flag)`。
- 代码评审要快，小 PR 必须当天看。

小团队不必强行上主干开发。GitHub Flow 的短分支已经接近它，等 PR 堆积、合并冲突成为主要痛点时再考虑。

## 分支命名与提交规范

选好流程后，把命名约定写进 CONTRIBUTING：

- 分支：`feat/`、`fix/`、`docs/`、`refactor/`、`chore/`，后面跟短描述，例如 `fix/mobile-nav-overlap`。
- 提交：Conventional Commits，`type(scope): subject`，正文写 why。类型常用 `feat`、`fix`、`docs`、`style`、`refactor`、`test`、`chore`。
- 一个 PR 只做一件事；标题和合并说明保持一致，Squash 合并时默认用 PR 标题当提交标题。

提交规范不是为了好看，而是让 `git log` 可搜索、让自动生成 Release Notes 有依据（第 25 章）。

## 版本号与发布策略

-Semantic Versioning（语义化版本）`MAJOR.MINOR.PATCH`：

- `MAJOR`：不兼容的改动。
- `MINOR`：向后兼容的新功能。
- `PATCH`：向后兼容的修复。

`my-site` 的 v1.0.0 发布后，加新功能发 v1.1.0，修 Bug 发 v1.0.1。标签用带注释的 tag（第 25 章）。发布策略要和分支模型配套：GitHub Flow 直接从 main 打标签；Git Flow 从 `release/*` 或 main 打标签；GitLab Flow 从环境分支/发布分支打标签。别出现“代码在 develop，标签打在 main，线上跑的是 release”的三套版本。

## 冲突预防：流程之外的习惯

- 每天开始前同步 main，分支不要放超过几天。
- 一个 PR 控制在几百行以内；大重构拆成“先加新代码、再切调用、最后删旧代码”。
- 格式化和逻辑改动分开提交。
- 公共文件（路由表、依赖清单、配置文件）的修改先在 Issue 里说一声。
- 合并前跑 CI，不靠“我本地没问题”。

冲突处理本身在第 12 章，这里强调的是：**大多数冲突是流程问题，不是 Git 问题**。

## `my-site` 最终采用的工作流

回到我们的项目：

- **主干**：只有 `main`，受保护，必须 PR + CI。
- **分支**：`feat/*`、`fix/*`、`docs/*`、`ci/*`，完成后删。
- **合并**：Squash and merge，保持 main 线性、每个功能一个提交。
- **发布**：main 打 `v1.0.0` 标签，GitHub Release 附变更说明（下一章）。
- **紧急修复**：从 main 开 `fix/*`，修完 PR，打 `v1.0.1`。
- **不设**：`develop`、长期 `release` 分支、`hotfix` 特殊分支（普通 `fix` 即可）。

以后项目变大、需要分 staging/production，再按 GitLab Flow 加环境分支；需要维护旧版本，再从 main 切 `release/1.x`。**流程是长出来的，不是第一天铺满的。**

## 新手最容易翻车的地方

- **小团队上 Git Flow**：分支比功能多，`develop` 永远合不完，最后大家开始绕过流程。
- **只开分支不合并**：分支放两周，合的时候冲突几百行。短分支才是核心。
- **发布分支双向合并**：一边从 release 合 main，一边 cherry-pick 回 release，提交重复、历史混乱。
- **提交类型乱用**：所有提交都写 `fix:` 或 `update`，自动生成 Release Notes 没法看。
- **流程写在文档里但 CI 不检查**：靠自觉必然走样。把关键规则放进分支保护和 CI（第 19、23 章）。
- **强行照搬大厂**：人家有平台团队维护工具链，你只有三个人，复杂度要匹配。

## 记住这两件事

1. 持续部署的 Web 项目优先 GitHub Flow：main 可部署 + 短分支 + PR + 自动检查；Git Flow 留给固定发布周期和多版本维护。
2. 分支短、PR 小、CI 必过，比任何流程图都管用。

## 下一章

[第 25 章：打标签、写发布说明，发布 `my-site v1.0.0` →](25-tags-releases.md)

**配套练习**：[练习 10：Interactive Rebase 实战](../exercises/exercise-10-interactive-rebase.md)（整理分支历史的常用操作，配合本章的短分支习惯一起练。）

# 🎯 GitHub 新手学习路线

> 这份路线和 00–29 核心主线一一对应：5 个 Level，30 章，全部围绕同一个项目 `my-site`。不用跳来跳去，按顺序读完就能独立完成一次从建仓到发布的完整协作。

---

## 先看三层结构

| 层次 | 内容 | 什么时候看 |
|---|---|---|
| **核心主线（必读）** | 第 00–29 章 | 从 Level 1 按顺序读 |
| **工具参考（查阅）** | A–V、Z 等字母系列，00-* 阶段导读 | 卡住时查，不占主线进度 |
| **进阶支线（选读）** | W、X、Y 系列 | 主线完成后按方向选读 |

每一章开头都写明“解决什么问题、和上一章什么关系”，结尾有下一章和配套练习。如果你只想确认自己在哪一步，看 Level 表和章节标题即可。

---

## 路线总览

```
Level 1 ──→ Level 2 ──→ Level 3 ──→ Level 4 ──→ Level 5 ──→ 毕业项目
第 00–05 章   第 06–13 章   第 14–18 章   第 19–25 章   第 26–29 章   RepoPulse
环境与账号     本地 Git      GitHub 协作   自动化与发布    维护与扩展
1–2 天        3–5 天        1 周          1–2 周         持续
```

---

## Level 1：准备环境与账号（第 00–05 章）

**目标**：理解版本控制，装好 Git，注册 GitHub，配好 SSH 和提交身份。

| 章 | 标题 | 解决什么 |
|---|---|---|
| 00 | [版本控制到底解决什么](docs/00-what-is-version-control.md) | Git 和 GitHub 的分工，主线项目 `my-site` 是什么 |
| 01 | [GitHub 是什么](docs/01-what-is-github.md) | 仓库、Issue、PR、Actions、Pages 分别在主线哪一步用 |
| 02 | [安装 Git](docs/02-install-git.md) | 三个系统安装、PATH、版本检查 |
| 03 | [注册 GitHub 账号](docs/03-signup-github.md) | 用户名、邮箱验证、2FA、隐私邮箱 |
| 04 | [配置 SSH 密钥](docs/04-ssh-keys.md) | 生成密钥、加公钥、验证 `Hi 用户名!`、443 端口 |
| 05 | [Git 配置](docs/05-git-config.md) | 身份、默认分支、编辑器、`pull.ff only`、中文文件名 |

**完成标准**

- [ ] 能说清 Git（本地）和 GitHub（远端协作）的区别。
- [ ] `git --version` 有输出，`ssh -T git@github.com` 显示成功。
- [ ] `git config --global --list` 里 `user.name`、`user.email`、`init.defaultBranch=main` 正确。
- [ ] GitHub 账号已开 2FA，恢复码已离线保存。

**卡住时查**：[阶段导读：安装 Git 与初始配置](docs/00-git-installation-guide.md)、[阶段导读：注册账号与账号安全](docs/00-github-signup-guide.md)、[C 常见问题](docs/C-faq.md)。

---

## Level 2：本地 Git 基本功（第 06–13 章）

**目标**：在 `my-site` 里独立完成提交、看历史、开分支、合并、解决冲突、撤销。

| 章 | 标题 | 解决什么 |
|---|---|---|
| 06 | [Git 工作原理](docs/06-how-git-works.md) | 工作区/暂存区/仓库，commit、tree、blob |
| 07 | [创建与克隆仓库](docs/07-init-clone.md) | `git init` 建 `my-site`，`git clone` 的区别 |
| 08 | [暂存与提交](docs/08-add-commit.md) | `add`/`commit`、提交说明、`.gitignore`、不提交密钥 |
| 09 | [查看历史与差异](docs/09-log-diff.md) | `log`、`diff`、`show`、`blame`、`bisect` |
| 10 | [分支操作](docs/10-branching.md) | 开 `feature/dark-mode`，切换、查看、删除分支 |
| 11 | [合并与变基](docs/11-merge-rebase.md) | 快进合并、三方合并、merge 与 rebase 的取舍 |
| 12 | [解决冲突](docs/12-resolve-conflicts.md) | 冲突标记、双方意图、`merge --abort` |
| 13 | [撤销操作](docs/13-undo.md) | `restore`、`reset`、`revert`、`reflog`、`stash` |

**完成标准**

- [ ] 能解释 `git status` 的三种区域和 `git diff` / `--staged` 的区别。
- [ ] 能在一个分支上提交，再合并回 `main`，并删除分支。
- [ ] 遇到冲突知道先看 `git status`，能保留双方意图后完成提交。
- [ ] 知道没推送用 `reset`，已推送用 `revert`，`--hard` 前先确认。

**卡住时查**：[阶段导读：Git 基础命令地图](docs/00-git-basics-guide.md)、[A 常用命令](docs/A-common-commands.md)、[M 错误排查](docs/M-troubleshooting.md)。

**配套练习**：练习 2、4、9、10。

---

## Level 3：GitHub 协作（第 14–18 章）

**目标**：把 `my-site` 推到 GitHub，用 Issue 记录问题，用 PR 完成一次真实协作和审查。

| 章 | 标题 | 解决什么 |
|---|---|---|
| 14 | [创建和管理仓库](docs/14-create-repo.md) | 建空仓、加 remote、第一次 push |
| 15 | [README 与文档](docs/15-readme-docs.md) | 30 秒看懂项目的 README、LICENSE、docs 拆分 |
| 16 | [Issue 问题追踪](docs/16-issues.md) | 可复现的 Bug 报告、标签、`Closes #N` |
| 17 | [Pull Request 协作](docs/17-pull-requests.md) | 分支→推送→PR→审查→合并→清理，三种合并方式 |
| 18 | [Code Review](docs/18-code-review.md) | 看什么、怎么评论、Approve/Request changes |

**完成标准**

- [ ] `my-site` 在 GitHub 上，`main` 与本地一致。
- [ ] 开过至少一条带复现步骤的 Issue，并在 PR 里用 `Closes #N` 关联。
- [ ] 完整合并过一个 PR，并删除分支、同步本地 `main`。
- [ ] 审查过至少一个 PR，写出有原因和改法的评论。

**卡住时查**：[阶段导读：GitHub 功能地图](docs/00-github-features-guide.md)、[阶段导读：协作与开源地图](docs/00-team-collaboration-guide.md)。

**配套练习**：练习 1、3、24。

---

## Level 4：自动化与发布（第 19–25 章）

**目标**：让机器检查 `my-site`，用 Pages 上线，用看板管理，按工作流发布 v1.0.0。

| 章 | 标题 | 解决什么 |
|---|---|---|
| 19 | [GitHub Actions](docs/19-github-actions.md) | 工作流结构、链接检查、权限、常见 YAML 错 |
| 20 | [GitHub Pages](docs/20-github-pages.md) | 两种发布方式、项目站点路径、404 排查 |
| 21 | [GitHub Projects](docs/21-github-projects.md) | 看板字段、关联仓库、自动状态、Milestone 分工 |
| 22 | [Fork 与开源贡献](docs/22-fork-contribute.md) | fork/upstream、同步、从 fork 提 PR、CLA/DCO |
| 23 | [团队协作](docs/23-team-collaboration.md) | 角色权限、分支保护、CODEOWNERS、模板 |
| 24 | [Git 工作流](docs/24-git-workflow.md) | GitHub Flow/Git Flow/GitLab Flow/主干开发怎么选 |
| 25 | [标签与发布](docs/25-tags-releases.md) | 附注标签、GitHub Release、自动发布、标签不可移动 |

**完成标准**

- [ ] 每次 push/PR 自动跑链接检查，红了能拦住合并。
- [ ] `my-site` 有可访问的 Pages 地址，资源用相对路径。
- [ ] Issue 在看板上按 Todo/In Progress/Done 流动。
- [ ] 打过 `v1.0.0` 标签并发布 Release，写清变更说明。
- [ ] 说得出自己的项目为什么选 GitHub Flow，而不是 Git Flow。

**卡住时查**：[阶段导读：安全与自动化地图](docs/00-security-devops-guide.md)、[W9 Actions 高级](docs/W9-actions-advanced.md)、[W26 团队规范](docs/W26-team-collaboration.md)。

**配套练习**：练习 5、6、7、15、20、35、36、38。

---

## Level 5：维护与扩展（第 26–29 章）

**目标**：把日常操作搬进终端，处理大文件，做安全基线，用 API/Webhook 接外部系统。

| 章 | 标题 | 解决什么 |
|---|---|---|
| 26 | [GitHub CLI](docs/26-github-cli.md) | `gh auth login`、PR/Issue/Actions/Release 命令 |
| 27 | [Git LFS](docs/27-git-lfs.md) | 大文件报错、track、迁移、配额与替代方案 |
| 28 | [安全与权限](docs/28-security-permissions.md) | 2FA、token、Secret Scanning、Actions 权限、泄露处置 |
| 29 | [API 与 Webhooks](docs/29-api-webhooks.md) | REST/GraphQL、限流、Webhook 验签与幂等 |

**完成标准**

- [ ] 能用 `gh` 完成 checkout PR、看 CI 日志、建 Release。
- [ ] 知道超过 100 MB 的文件为什么会 push 失败，以及怎么处理。
- [ ] 仓库开启 secret scanning / push protection，Actions 权限最小化。
- [ ] 能用 `gh api` 列 Issue，知道 Webhook 必须验签、快速返回、幂等处理。

**卡住时查**：[阶段导读：进阶支线怎么选](docs/00-advanced-features-guide.md)、[O 安全最佳实践](docs/O-security-best-practices.md)、[P API 指南](docs/P-github-api.md)。

**配套练习**：练习 11、14、27、28、29、33。

---

## 毕业项目

主线学完，用 [毕业设计：RepoPulse](docs/Y2-open-source-capstone.md) 和 [练习 39](exercises/exercise-39-open-source-capstone.md) 检验自己：从 Issue 到 PR、CI、安全、文档、Release，独立交付一个可安装、可测试、可维护的项目。

---

## 按当前水平选起点

| 你的情况 | 从哪里开始 |
|---|---|
| 完全没用过 Git/GitHub | Level 1 第 00 章 |
| 会 `add`/`commit`，没推过 PR | Level 3 第 14 章（先扫一遍第 06–13 章的自查） |
| 用过 PR，没配过 Actions/Pages | Level 4 第 19 章 |
| 会日常操作，想补安全和自动化 | Level 5 第 26 章，或直接看 W/X 支线 |

不用为了“补完”从头刷。看每章开头的两句话和结尾的“记住这两件事”，能答上来就跳到下一章。

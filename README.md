> 🌐 [中文](#chinese) | [English](#english)

🌐 **在线阅读：** [GitHub Complete Guide](https://wangzi5151.github.io/github-complete-guide/)

```
 ╔══════════════════════════════════════════════════════════════╗
 ║                                                              ║
 ║     🇨🇳  GitHub 中文完全指南                                    ║
 ║                                                              ║
 ║     Git 小白 → GitHub 入门 → Actions 自动化 → 开源贡献        ║
 ║                                                              ║
 ║     111 篇教程 · 39 个实战练习 · 192,210 汉字 · 完全免费           ║
 ║                                                              ║
 ╚══════════════════════════════════════════════════════════════╝
```

<a id="chinese"></a>

# 🇨🇳 GitHub 中文完全指南

> 面向中文开发者的 GitHub 完全指南：从 Git/GitHub 入门，到 Actions、AI、DevOps、开源协作，包含 111 篇教程与 39 个实战练习，共 192,210 个汉字。

⭐ **如果这个项目帮助了你，欢迎 [Star](https://github.com/wangzi5151/github-complete-guide) 支持！**

---

## 🧭 这本书怎么读：三层结构

| 层次 | 包含 | 怎么读 |
|---|---|---|
| **核心主线（必读）** | 第 00–29 章，共 30 章 | 从第 00 章开始按顺序读，边读边敲 |
| **工具参考（查阅）** | A–V、Z 等字母系列，以及 00-* 阶段导读 | 遇到问题按标题查，不必通读 |
| **进阶支线（选读）** | W、X、Y 系列 | 主线学完后按工作方向选读 |

主线围绕一个项目 **`my-site`** 展开：从建本地仓库、第一次提交、开分支、解决冲突，到推到 GitHub、开 Issue、提 PR、配 Actions、开 Pages、打 v1.0.0 标签。每章开头写明“解决什么问题、和上一章什么关系”，结尾给出下一章和对应练习。

如果你只有 30 秒：先看 [前言](docs/00-preface.md) → [第 00 章](docs/00-what-is-version-control.md)，或者直接打开 [学习路线图](BEGINNER.md)。

---

## 🚀 你能学到什么？

| 技能领域 | 你将掌握 |
|----------|----------|
| **Git 基础** | 版本控制、分支管理、合并冲突、撤销操作 |
| **GitHub 核心** | 仓库管理、Issue、Pull Request、Code Review |
| **自动化** | GitHub Actions CI/CD、Docker 部署、自动测试 |
| **AI / ML** | GitHub Copilot、Models API、机器学习工作流 |
| **DevOps** | Kubernetes、Terraform、云原生部署 |
| **开源协作** | Fork 工作流、开源协议、社区运营、技术写作 |
| **团队协作** | 分支策略、权限管理、企业治理、项目管理 |
| **中国开发者专区** | 国内加速、镜像配置、国内平台对比 |

---

## 🎯 新手从这里开始

> 不知道从哪看起？按这 6 步走，每一步都在同一个 `my-site` 项目上继续。

| 步骤 | 学什么 | 教程链接 |
|:----:|--------|----------|
| 1 | 版本控制解决什么，Git 和 GitHub 各管什么 | [第 00 章](docs/00-what-is-version-control.md) |
| 2 | GitHub 是什么，项目最后放在哪 | [第 01 章](docs/01-what-is-github.md) |
| 3 | 安装 Git、注册账号、配 SSH 和身份 | [第 02 章](docs/02-install-git.md) → [第 05 章](docs/05-git-config.md) |
| 4 | 创建 `my-site` 并做出第一个提交 | [第 07 章](docs/07-init-clone.md) → [第 08 章](docs/08-add-commit.md) |
| 5 | 推到 GitHub，用 Issue 记录问题 | [第 14 章](docs/14-create-repo.md) → [第 16 章](docs/16-issues.md) |
| 6 | 用 Pull Request 完成一次真实协作 | [第 17 章](docs/17-pull-requests.md) |

📘 **需要更完整的学习路线？** → 看 [🎯 新手学习路线图](BEGINNER.md)（Level 1–5 与第 00–29 章一一对应）

---

## 毕业项目：把知识变成作品

学完基础和进阶内容后，用一条 7 天路线独立交付一个真正可安装、可测试、可发布、可维护的开源项目。项目以 RepoPulse 仓库健康检查器为例，完整串起 Issue、PR、Actions、安全、文档、Release 与维护流程。

- [开源项目毕业设计：从零发布一个可维护的 RepoPulse](docs/Y2-open-source-capstone.md)
- [练习 39：完成 RepoPulse 开源毕业项目](exercises/exercise-39-open-source-capstone.md)

---

## 📚 完整教程目录

🌐 网页版：[GitHub Complete Guide](https://wangzi5151.github.io/github-complete-guide/)

> 网页版支持搜索、阅读进度、继续上次阅读和未读筛选；进度只保存在当前浏览器，不会上传任何数据。

> **网页目录顺序说明：** Pages 首页按文件名中的数字自然排序，编号 2 会排在编号 10 前面；教程章节和实战练习按编号顺序浏览。README 下方的目录也按学习路线分部分排列。

### 核心主线（必读）：00–29 章

#### 第一部分：基础准备
- [前言：这本指南怎么读](docs/00-preface.md)
- [第 00 章：版本控制到底解决什么](docs/00-what-is-version-control.md)
- [什么是 GitHub？](docs/01-what-is-github.md)
- [安装与配置 Git](docs/02-install-git.md)
- [注册 GitHub 账号](docs/03-signup-github.md)
- [配置 SSH 密钥](docs/04-ssh-keys.md)
- [Git 基本配置](docs/05-git-config.md)

#### 第二部分：Git 核心命令
- [Git 工作原理](docs/06-how-git-works.md)
- [创建与克隆仓库](docs/07-init-clone.md)
- [暂存与提交](docs/08-add-commit.md)
- [查看历史与差异](docs/09-log-diff.md)
- [分支操作](docs/10-branching.md)
- [合并与变基](docs/11-merge-rebase.md)
- [解决冲突](docs/12-resolve-conflicts.md)
- [撤销操作](docs/13-undo.md)

#### 第三部分：GitHub 核心功能
- [创建和管理仓库](docs/14-create-repo.md)
- [README 与文档](docs/15-readme-docs.md)
- [Issue 问题追踪](docs/16-issues.md)
- [Pull Request 协作](docs/17-pull-requests.md)
- [Code Review 代码审查](docs/18-code-review.md)
- [GitHub Actions 自动化](docs/19-github-actions.md)
- [GitHub Pages 静态网站](docs/20-github-pages.md)
- [GitHub Projects 项目管理](docs/21-github-projects.md)

#### 第四部分：协作与发布
- [Fork 与开源贡献](docs/22-fork-contribute.md)
- [团队协作最佳实践](docs/23-team-collaboration.md)
- [Git 工作流](docs/24-git-workflow.md)
- [标签与发布](docs/25-tags-releases.md)
- [GitHub CLI 命令行工具](docs/26-github-cli.md)
- [Git LFS 大文件管理](docs/27-git-lfs.md)
- [安全与权限管理](docs/28-security-permissions.md)
- [GitHub API 与 Webhooks](docs/29-api-webhooks.md)

### 工具参考（查阅）：阶段导读
- [阶段导读：安装 Git 与初始配置](docs/00-git-installation-guide.md)
- [阶段导读：注册账号与账号安全](docs/00-github-signup-guide.md)
- [阶段导读：Git 基础命令地图](docs/00-git-basics-guide.md)
- [阶段导读：GitHub 功能地图](docs/00-github-features-guide.md)
- [阶段导读：协作与开源地图](docs/00-team-collaboration-guide.md)
- [阶段导读：安全与自动化地图](docs/00-security-devops-guide.md)
- [阶段导读：进阶支线怎么选](docs/00-advanced-features-guide.md)

### 工具参考（查阅）：生态与外围功能
- [GitHub Copilot 介绍](docs/H-github-copilot.md)
- [GitHub Copilot 进阶功能](docs/W7-copilot-advanced.md)
- [GitHub Copilot Extensions 开发](docs/W8-copilot-extensions-dev.md)
- [GitHub Discussions 介绍](docs/I-github-discussions.md)
- [GitHub Packages 介绍](docs/J-github-packages.md)
- [GitHub Codespaces 介绍](docs/W2-github-codespaces.md)
- [GitHub Mobile 介绍](docs/K-github-mobile.md)
- [GitHub Sponsors 介绍](docs/L-github-sponsors.md)
- [GitHub Marketplace](docs/N-marketplace.md)
- [GitHub Rulesets 介绍](docs/W5-github-rulesets.md)
- [GitHub Models AI/ML](docs/W11-github-models.md)
- [Git 可视化工具介绍](docs/U-git-clients.md)

### 进阶支线（选读）：安全与 DevOps
- [GitHub 安全最佳实践](docs/O-security-best-practices.md)
- [GitHub Advanced Security](docs/W10-advanced-security.md)
- [供应链安全（SLSA/SBOM）](docs/W13-supply-chain-security.md)
- [GitHub API 使用指南](docs/P-github-api.md)
- [GitHub REST/GraphQL API 实战](docs/W21-api-advanced.md)
- [GitHub Actions 高级用法](docs/W9-actions-advanced.md)
- [Docker + GitHub Actions 容器化](docs/W17-docker-actions.md)
- [DevOps 实战](docs/W15-devops.md)
- [GitHub + Azure DevOps 集成](docs/W23-azure-devops.md)
- [数据库 CI/CD 工作流](docs/W19-database-cicd.md)
- [Feature Flags 功能开关](docs/W20-feature-flags.md)

### 进阶支线（选读）：企业与商业化
- [GitHub Enterprise 企业版功能](docs/W16-github-enterprise.md)
- [GitHub App 开发指南](docs/W14-github-app-dev.md)
- [GitHub 企业治理](docs/W25-enterprise-governance.md)
- [GitHub 团队协作规范](docs/W26-team-collaboration.md)
- [GitHub 项目管理](docs/W27-project-management.md)
- [Monorepo 管理](docs/W12-monorepo.md)
- [GitHub Code Search 高级搜索](docs/W18-code-search.md)
- [开源项目商业化运营](docs/W22-open-source-business.md)
- [GitHub Copilot 企业培训](docs/W24-copilot-training.md)
- [GitHub 性能优化](docs/W28-performance.md)
- [GitHub 开源指南](docs/W29-open-source-guide.md)
- [GitHub 认证考试](docs/W30-certification.md)

### 工具参考（查阅）：中国开发者专区
- [GitHub 国内加速指南](docs/Q-china-acceleration.md)
- [GitHub 国内直连完全指南](docs/Q2-china-direct-access.md)
- [国内 Git 托管平台](docs/R-china-platforms.md)
- [中国开发者常见问题](docs/S-china-faq.md)
- [中文 Git/GitHub 术语对照表](docs/T-chinese-glossary.md)

### 进阶支线（选读）：实战案例
- [项目实战案例](docs/V-practical-examples.md)
- [大型开源项目管理案例分析](docs/X13-real-world-project-case-studies.md)
- [双语 README 指南](docs/W6-bilingual-readme.md)
- [GitHub 教育资源](docs/W-education.md)

### 进阶支线（选读）：专题深入
- [W 系列总览：进阶专题从哪看起](docs/W1-advanced-topics-overview.md)
- [GitHub Copilot 完全指南](docs/X1-github-copilot-complete-guide.md)
- [GitHub 上的机器学习工作流](docs/X2-ml-workflow-github.md)
- [前端开发者的 GitHub 工作流](docs/X3-frontend-github-workflow.md)
- [后端开发者的 GitHub CI/CD 指南](docs/X4-backend-cicd-github.md)
- [Kubernetes + GitHub Actions 实战](docs/X5-kubernetes-github-actions.md)
- [Terraform IaC + GitHub 实践](docs/X6-terraform-iac-github.md)
- [开源协议完全指南](docs/X7-open-source-licenses-guide.md)
- [GitHub 技术写作指南](docs/X8-technical-writing-github.md)
- [移动端开发者的 GitHub 指南](docs/X9-mobile-app-github.md)
- [微服务架构的 GitHub 管理](docs/X10-microservices-github.md)
- [Git 内部机制深度解析](docs/X11-git-internals-deep-dive.md)
- [Git 性能优化完全指南](docs/X12-git-performance-optimization.md)
- [GitHub Copilot Workspace 与 AI Agent](docs/X14-github-copilot-workspace-agents.md)
- [GitHub MCP：让 AI 直接操作你的仓库](docs/X15-mcp-github.md)
- [GitHub Copilot 代码审查指南](docs/X16-copilot-code-review.md)
- [GitHub 开源项目管理完全指南](docs/Y1-open-source-project-management.md)
- [开源项目毕业设计：从零发布一个可维护的 RepoPulse](docs/Y2-open-source-capstone.md)

### 实战练习（与主线章节一一对应）
- [练习 1：创建你的第一个仓库](exercises/exercise-1-create-repo.md)
- [练习 2：分支与合并练习](exercises/exercise-2-branch-merge.md)
- [练习 3：Pull Request 工作流](exercises/exercise-3-pull-request.md)
- [练习 4：修复 Merge Conflict](exercises/exercise-4-fix-conflict.md)
- [练习 5：使用 GitHub Pages 部署网站](exercises/exercise-5-github-pages.md)
- [练习 6：参与开源项目](exercises/exercise-6-open-source.md)
- [练习 7：使用 GitHub Actions](exercises/exercise-7-github-actions.md)
- [练习 8：设置 GitHub Discussions](exercises/exercise-8-discussions.md)
- [练习 9：Git Stash 实战](exercises/exercise-9-stash.md)
- [练习 10：Interactive Rebase 实战](exercises/exercise-10-interactive-rebase.md)
- [练习 11：GitHub CLI 深入使用](exercises/exercise-11-github-cli.md)
- [练习 12：CI/CD 流水线实战](exercises/exercise-12-cicd-pipeline.md)
- [练习 13：Docker 部署实战](exercises/exercise-13-docker-deploy.md)
- [练习 14：安全扫描实战](exercises/exercise-14-security-scan.md)
- [练习 15：发布管理实战](exercises/exercise-15-release-management.md)
- [练习 16：Monorepo 管理实战](exercises/exercise-16-monorepo.md)
- [练习 17：国内环境配置实战](exercises/exercise-17-china-setup.md)
- [练习 18：GitHub 企业配置实战](exercises/exercise-18-enterprise-setup.md)
- [练习 19：GitHub Actions 复用工作流](exercises/exercise-19-reusable-workflows.md)
- [练习 20：GitHub Projects 看板管理](exercises/exercise-20-project-board.md)
- [练习 21：GitHub Copilot 入门实战](exercises/exercise-21-copilot-basics.md)
- [练习 22：配置 Dependabot 自动依赖更新](exercises/exercise-22-dependabot-setup.md)
- [练习 23：使用 GitHub Codespaces 开发](exercises/exercise-23-codespaces-dev.md)
- [练习 24：创建 Issue 表单和 PR 模板](exercises/exercise-24-issue-forms.md)
- [练习 25：Git Submodules 实战](exercises/exercise-25-submodules.md)
- [练习 26：创建可复用 GitHub Actions 工作流](exercises/exercise-26-reusable-workflows.md)
- [练习 27：使用 GitHub Models 测试 AI 模型](exercises/exercise-27-github-models.md)
- [练习 28：配置 GitHub 安全扫描](exercises/exercise-28-security-scanning.md)
- [练习 29：Git LFS 大文件管理实战](exercises/exercise-29-git-lfs-workflow.md)
- [练习 30：Terraform + GitHub Actions 基础设施自动化](exercises/exercise-30-terraform-github.md)
- [练习 31：GitHub Copilot 高级使用](exercises/exercise-31-github-copilot-advanced.md)
- [练习 32：GitHub Actions 矩阵策略](exercises/exercise-32-github-actions-matrix.md)
- [练习 33：GitHub API 集成](exercises/exercise-33-github-api-integration.md)
- [练习 34：GitHub 安全最佳实践](exercises/exercise-34-github-security-best-practices.md)
- [练习 35：GitHub 团队协作](exercises/exercise-35-github-team-collaboration.md)
- [练习 36：GitHub Pages 静态详情页公网验收](exercises/exercise-36-pages-public-acceptance.md)
- [练习 37：配置 Dependabot 并安全合并补丁更新](exercises/exercise-37-dependabot-automerge.md)
- [练习 38：用 GitHub Actions 自动生成版本发布](exercises/exercise-38-release-automation.md)
- [练习 39：完成 RepoPulse 开源毕业项目](exercises/exercise-39-open-source-capstone.md)

### 附录
- [常用命令速查表](docs/A-common-commands.md)
- [Git 别名配置](docs/B-git-aliases.md)
- [常见问题解答](docs/C-faq.md)
- [推荐学习资源](docs/D-resources.md)
- [Git 与 GitHub 术语表](docs/E-glossary.md)
- [GitHub 快捷键指南](docs/F-shortcuts.md)
- [Git 可视化指南（图解）](docs/G-visual-guide.md)
- [常见错误排查指南](docs/M-troubleshooting.md)
- [Issue/PR 模板指南](docs/W3-issue-pr-templates.md)
- [Git Submodules 使用指南](docs/W4-git-submodules.md)
- [GitHub 速查表](docs/Z-github-cheat-sheet.md)

---

## 📖 项目数据

| 📚 教程 | 🧪 练习 | 📝 中文字数 | 📁 总文件 |
|:-------:|:-------:|:-----------:|:---------:|
| 111 篇 | 39 个 | 192,210 | 319 个 |

---

## 🇨🇳 国内开发者快速开始

```bash
# 使用 HTTPS（推荐国内用户）
git clone https://github.com/wangzi5151/github-complete-guide.git

# 使用 SSH
git clone git@github.com:wangzi5151/github-complete-guide.git

# 使用 GitHub CLI
gh repo clone wangzi5151/github-complete-guide
```

若国内网络访问较慢，请先阅读 [国内网络加速方案](docs/Q-china-acceleration.md)，选择当前可用的镜像或代理；不要长期把第三方加速地址写进全局 Git 配置。

- [国内网络加速方案](docs/Q-china-acceleration.md)
- [国内直连完全指南](docs/Q2-china-direct-access.md)

---

## 🤝 贡献

欢迎贡献！请查看 [贡献指南](CONTRIBUTING.md) 了解如何参与。

## 📄 许可证

本项目采用 [MIT 许可证](LICENSE)，欢迎自由使用和分享。

## 💬 反馈

如果你有任何问题或建议，请在 [Issues](https://github.com/wangzi5151/github-complete-guide/issues) 中提出。

---

⭐ **如果这个项目对你有帮助，欢迎 Star 支持！**

---

<a id="english"></a>

```
╔══════════════════════════════════════════════════════════════╗
║                                                              ║
║     🇺🇸  GitHub Complete Guide (English)                      ║
║                                                              ║
║     Git Beginner → GitHub Basics → Actions Automation → Open Source  ║
║                                                              ║
║     111 Tutorials · 39 Hands-on Exercises · 192,210 Chinese Characters · Free     ║
║                                                              ║
╚══════════════════════════════════════════════════════════════╝
```

# 🇺🇸 GitHub Complete Guide (English)

🌐 **Read online:** [GitHub Complete Guide](https://wangzi5151.github.io/github-complete-guide/)

> A comprehensive GitHub guide for developers: from Git/GitHub basics, to Actions, AI, DevOps, and Open Source collaboration. Includes 111 tutorials and 39 hands-on exercises.

⭐ **If this project helps you, please [Star](https://github.com/wangzi5151/github-complete-guide) to support!**

---

## 🚀 What Will You Learn?

| Skill Area | What You'll Master |
|------------|-------------------|
| **Git Basics** | Version control, Branch management, Merge conflicts, Undo operations |
| **GitHub Core** | Repository management, Issues, Pull Requests, Code Review |
| **Automation** | GitHub Actions CI/CD, Docker deployment, Automated testing |
| **AI / ML** | GitHub Copilot, Models API, Machine learning workflows |
| **DevOps** | Kubernetes, Terraform, Cloud-native deployment |
| **Open Source** | Fork workflow, Open source licenses, Community management, Technical writing |
| **Team Collaboration** | Branch strategies, Permission management, Enterprise governance, Project management |

---

## 🎯 Start Here for Beginners

> Don't know where to begin? Follow these 6 steps to go from zero to GitHub.

| Step | What to Learn | Tutorial Link |
|:----:|---------------|---------------|
| 1 | What is Git? Why use version control? | [Start Learning](en/docs/00-what-is-version-control.md) |
| 2 | What is GitHub? What can it do? | [Start Learning](en/docs/01-what-is-github.md) |
| 3 | Install Git and register GitHub account | [Start Learning](en/docs/00-git-installation-guide.md) |
| 4 | Create your first repository | [Start Learning](en/exercises/exercise-1-create-repo.md) |
| 5 | Upload your first project | [Start Learning](en/docs/08-add-commit.md) |
| 6 | Learn Pull Request collaboration | [Start Learning](en/exercises/exercise-3-pull-request.md) |

📘 **Need a more complete learning path?** → See [🎯 Beginner Learning Roadmap](en/BEGINNER.md)

---

## Capstone: Turn Knowledge into a Shippable Project

After the core and advanced lessons, follow a 7-day capstone and independently deliver an open source project that can be installed, tested, released, and maintained. The RepoPulse repository health checker ties together issues, pull requests, Actions, security, documentation, releases, and maintenance.

- [Open Source Capstone: Ship a Maintainable RepoPulse](en/docs/Y2-open-source-capstone.md)
- [Exercise 39: Complete the RepoPulse Open Source Capstone](en/exercises/exercise-39-open-source-capstone.md)

---

## 📚 Complete Tutorial Directory

### Part 1: Getting Started
- [What is GitHub?](en/docs/01-what-is-github.md)
- [Install and Configure Git](en/docs/02-install-git.md)
- [Register GitHub Account](en/docs/03-signup-github.md)
- [Configure SSH Keys](en/docs/04-ssh-keys.md)
- [Basic Git Configuration](en/docs/05-git-config.md)

### Part 2: Git Core Commands
- [How Git Works](en/docs/06-how-git-works.md)
- [Create and Clone Repositories](en/docs/07-init-clone.md)
- [Stage and Commit](en/docs/08-add-commit.md)
- [View History and Diff](en/docs/09-log-diff.md)
- [Branch Operations](en/docs/10-branching.md)
- [Merge and Rebase](en/docs/11-merge-rebase.md)
- [Resolve Conflicts](en/docs/12-resolve-conflicts.md)
- [Undo Operations](en/docs/13-undo.md)

### Part 3: GitHub Core Features
- [Create and Manage Repositories](en/docs/14-create-repo.md)
- [README and Documentation](en/docs/15-readme-docs.md)
- [Issue Tracking](en/docs/16-issues.md)
- [Pull Request Collaboration](en/docs/17-pull-requests.md)
- [Code Review](en/docs/18-code-review.md)
- [GitHub Actions Automation](en/docs/19-github-actions.md)
- [GitHub Pages Static Sites](en/docs/20-github-pages.md)
- [GitHub Projects Management](en/docs/21-github-projects.md)

### Part 4: Collaboration and Advanced
- [Fork and Open Source Contribution](en/docs/22-fork-contribute.md)
- [Team Collaboration Best Practices](en/docs/23-team-collaboration.md)
- [Git Workflows](en/docs/24-git-workflow.md)
- [Tags and Releases](en/docs/25-tags-releases.md)
- [GitHub CLI](en/docs/26-github-cli.md)
- [Git LFS Large File Management](en/docs/27-git-lfs.md)
- [Security and Permissions](en/docs/28-security-permissions.md)
- [GitHub API and Webhooks](en/docs/29-api-webhooks.md)

### Part 5: GitHub Ecosystem
- [GitHub Copilot Introduction](en/docs/H-github-copilot.md)
- [GitHub Copilot Advanced](en/docs/W7-copilot-advanced.md)
- [GitHub Copilot Extensions Development](en/docs/W8-copilot-extensions-dev.md)
- [GitHub Discussions](en/docs/I-github-discussions.md)
- [GitHub Packages](en/docs/J-github-packages.md)
- [GitHub Codespaces](en/docs/W2-github-codespaces.md)
- [GitHub Mobile](en/docs/K-github-mobile.md)
- [GitHub Sponsors](en/docs/L-github-sponsors.md)
- [GitHub Marketplace](en/docs/N-marketplace.md)
- [GitHub Rulesets](en/docs/W5-github-rulesets.md)
- [GitHub Models AI/ML](en/docs/W11-github-models.md)
- [Git Visualization Tools](en/docs/U-git-clients.md)

### Part 6: Security and DevOps
- [GitHub Security Best Practices](en/docs/O-security-best-practices.md)
- [GitHub Advanced Security](en/docs/W10-advanced-security.md)
- [Supply Chain Security (SLSA/SBOM)](en/docs/W13-supply-chain-security.md)
- [GitHub API Guide](en/docs/P-github-api.md)
- [GitHub REST/GraphQL API in Practice](en/docs/W21-api-advanced.md)
- [GitHub Actions Advanced](en/docs/W9-actions-advanced.md)
- [Docker + GitHub Actions Containerization](en/docs/W17-docker-actions.md)
- [DevOps in Practice](en/docs/W15-devops.md)
- [GitHub + Azure DevOps Integration](en/docs/W23-azure-devops.md)
- [Database CI/CD Workflows](en/docs/W19-database-cicd.md)
- [Feature Flags](en/docs/W20-feature-flags.md)

### Part 7: Enterprise and Business
- [GitHub Enterprise Features](en/docs/W16-github-enterprise.md)
- [GitHub App Development Guide](en/docs/W14-github-app-dev.md)
- [GitHub Enterprise Governance](en/docs/W25-enterprise-governance.md)
- [GitHub Team Collaboration Standards](en/docs/W26-team-collaboration.md)
- [GitHub Project Management](en/docs/W27-project-management.md)
- [Monorepo Management](en/docs/W12-monorepo.md)
- [GitHub Code Search](en/docs/W18-code-search.md)
- [Open Source Business Models](en/docs/W22-open-source-business.md)
- [GitHub Copilot Enterprise Training](en/docs/W24-copilot-training.md)
- [GitHub Performance Optimization](en/docs/W28-performance.md)
- [GitHub Open Source Guide](en/docs/W29-open-source-guide.md)
- [GitHub Certification](en/docs/W30-certification.md)

### Part 8: Practical Cases
- [Project Case Studies](en/docs/V-practical-examples.md)
- [Large Open Source Project Case Studies](en/docs/X13-real-world-project-case-studies.md)
- [Bilingual README Guide](en/docs/W6-bilingual-readme.md)
- [GitHub Education Resources](en/docs/W-education.md)

### Part 9: Deep Dive Topics
- [GitHub Copilot Complete Guide](en/docs/X1-github-copilot-complete-guide.md)
- [Machine Learning Workflows on GitHub](en/docs/X2-ml-workflow-github.md)
- [Frontend Developer's GitHub Workflow](en/docs/X3-frontend-github-workflow.md)
- [Backend Developer's GitHub CI/CD Guide](en/docs/X4-backend-cicd-github.md)
- [Kubernetes + GitHub Actions in Practice](en/docs/X5-kubernetes-github-actions.md)
- [Terraform IaC + GitHub Practice](en/docs/X6-terraform-iac-github.md)
- [Open Source Licenses Complete Guide](en/docs/X7-open-source-licenses-guide.md)
- [Technical Writing Guide for GitHub](en/docs/X8-technical-writing-github.md)
- [Mobile Developer's GitHub Guide](en/docs/X9-mobile-app-github.md)
- [Microservices GitHub Management](en/docs/X10-microservices-github.md)
- [Git Internals Deep Dive](en/docs/X11-git-internals-deep-dive.md)
- [Git Performance Optimization Guide](en/docs/X12-git-performance-optimization.md)
- [GitHub Copilot Workspace and AI Agent](en/docs/X14-github-copilot-workspace-agents.md)
- [GitHub MCP: Let AI Operate Your Repositories](en/docs/X15-mcp-github.md)
- [GitHub Copilot Code Review Guide](en/docs/X16-copilot-code-review.md)
- [Open Source Project Management Guide](en/docs/Y1-open-source-project-management.md)
- [Open Source Capstone: Ship a Maintainable RepoPulse](en/docs/Y2-open-source-capstone.md)

### Part 10: Hands-on Exercises
- [Exercise 1: Create Your First Repository](en/exercises/exercise-1-create-repo.md)
- [Exercise 2: Branch and Merge Practice](en/exercises/exercise-2-branch-merge.md)
- [Exercise 3: Pull Request Workflow](en/exercises/exercise-3-pull-request.md)
- [Exercise 4: Fix Merge Conflict](en/exercises/exercise-4-fix-conflict.md)
- [Exercise 5: Deploy Website with GitHub Pages](en/exercises/exercise-5-github-pages.md)
- [Exercise 6: Contribute to Open Source](en/exercises/exercise-6-open-source.md)
- [Exercise 7: Use GitHub Actions](en/exercises/exercise-7-github-actions.md)
- [Exercise 8: Set Up GitHub Discussions](en/exercises/exercise-8-discussions.md)
- [Exercise 9: Git Stash in Practice](en/exercises/exercise-9-stash.md)
- [Exercise 10: Interactive Rebase in Practice](en/exercises/exercise-10-interactive-rebase.md)
- [Exercise 11: GitHub CLI Deep Dive](en/exercises/exercise-11-github-cli.md)
- [Exercise 12: CI/CD Pipeline in Practice](en/exercises/exercise-12-cicd-pipeline.md)
- [Exercise 13: Docker Deployment in Practice](en/exercises/exercise-13-docker-deploy.md)
- [Exercise 14: Security Scanning in Practice](en/exercises/exercise-14-security-scan.md)
- [Exercise 15: Release Management in Practice](en/exercises/exercise-15-release-management.md)
- [Exercise 16: Monorepo Management in Practice](en/exercises/exercise-16-monorepo.md)
- [Exercise 17: China Environment Setup](en/exercises/exercise-17-china-setup.md)
- [Exercise 18: GitHub Enterprise Setup](en/exercises/exercise-18-enterprise-setup.md)
- [Exercise 19: GitHub Actions Reusable Workflows](en/exercises/exercise-19-reusable-workflows.md)
- [Exercise 20: GitHub Projects Board Management](en/exercises/exercise-20-project-board.md)
- [Exercise 21: GitHub Copilot Basics](en/exercises/exercise-21-copilot-basics.md)
- [Exercise 22: Configure Dependabot Auto Updates](en/exercises/exercise-22-dependabot-setup.md)
- [Exercise 23: Develop with GitHub Codespaces](en/exercises/exercise-23-codespaces-dev.md)
- [Exercise 24: Create Issue Forms and PR Templates](en/exercises/exercise-24-issue-forms.md)
- [Exercise 25: Git Submodules in Practice](en/exercises/exercise-25-submodules.md)
- [Exercise 26: Create Reusable GitHub Actions Workflows](en/exercises/exercise-26-reusable-workflows.md)
- [Exercise 27: Test AI Models with GitHub Models](en/exercises/exercise-27-github-models.md)
- [Exercise 28: Configure GitHub Security Scanning](en/exercises/exercise-28-security-scanning.md)
- [Exercise 29: Git LFS Large File Management](en/exercises/exercise-29-git-lfs-workflow.md)
- [Exercise 30: Terraform + GitHub Actions Infrastructure Automation](en/exercises/exercise-30-terraform-github.md)
- [Exercise 31: GitHub Copilot Advanced Usage](en/exercises/exercise-31-github-copilot-advanced.md)
- [Exercise 32: GitHub Actions Matrix Strategy](en/exercises/exercise-32-github-actions-matrix.md)
- [Exercise 33: GitHub API Integration](en/exercises/exercise-33-github-api-integration.md)
- [Exercise 34: GitHub Security Best Practices](en/exercises/exercise-34-github-security-best-practices.md)
- [Exercise 35: GitHub Team Collaboration](en/exercises/exercise-35-github-team-collaboration.md)
- [Exercise 36: Public Acceptance Testing for a GitHub Pages Detail Page](en/exercises/exercise-36-pages-public-acceptance.md)
- [Exercise 37: Dependabot Updates with Safe Auto-Merge](en/exercises/exercise-37-dependabot-automerge.md)
- [Exercise 38: Automate GitHub Releases with Actions](en/exercises/exercise-38-release-automation.md)
- [Exercise 39: Complete the RepoPulse Open Source Capstone](en/exercises/exercise-39-open-source-capstone.md)

### Appendix
- [Common Commands Cheat Sheet](en/docs/A-common-commands.md)
- [Git Alias Configuration](en/docs/B-git-aliases.md)
- [FAQ](en/docs/C-faq.md)
- [Recommended Learning Resources](en/docs/D-resources.md)
- [Git and GitHub Glossary](en/docs/E-glossary.md)
- [GitHub Keyboard Shortcuts](en/docs/F-shortcuts.md)
- [Git Visualization Guide](en/docs/G-visual-guide.md)
- [Troubleshooting Guide](en/docs/M-troubleshooting.md)
- [Issue/PR Template Guide](en/docs/W3-issue-pr-templates.md)
- [Git Submodules Guide](en/docs/W4-git-submodules.md)
- [GitHub Cheat Sheet](en/docs/Z-github-cheat-sheet.md)

---

## 📖 Project Statistics

| 📚 Tutorials | 🧪 Exercises | 📝 Word Count | 📁 Total Files |
|:-------:|:-------:|:-----------:|:---------:|
| 111 | 39 | 192,210 | 319 |

---

## 🚀 Quick Start

```bash
# Using HTTPS (Recommended)
git clone https://github.com/wangzi5151/github-complete-guide.git

# Using SSH
git clone git@github.com:wangzi5151/github-complete-guide.git

# Using GitHub CLI
gh repo clone wangzi5151/github-complete-guide
```

---

## 🤝 Contributing

Contributions are welcome! Please see the [Contributing Guide](en/CONTRIBUTING.md) for how to participate.

## 📄 License

This project is licensed under the [MIT License](LICENSE). Feel free to use and share.

## 💬 Feedback

If you have any questions or suggestions, please open an [Issue](https://github.com/wangzi5151/github-complete-guide/issues).

---

⭐ **If this project helps you, please Star to support!**

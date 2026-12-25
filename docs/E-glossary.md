# Git 与 GitHub 术语表

> **层次**：工具参考（查阅） · 不属于 00–29 主线，按需查阅
>
> **怎么读**：这一篇是查阅型内容，遇到问题按标题定位，不必从头读到尾。

> 中英对照 + 一句话解释。进阶术语见文末。

## 基础概念

| 术语 | 英文 | 说明 |
|------|------|------|
| 仓库 | Repository (Repo) | 项目的存储空间，包含所有文件和历史记录 |
| 克隆 | Clone | 将远程仓库复制到本地 |
| 提交 | Commit | 把暂存区的内容保存为一次历史快照 |
| 分支 | Branch | 独立的开发线路 |
| 合并 | Merge | 将两个分支的修改合并 |
| 暂存区 | Staging Area / Index | 存放准备提交的修改 |
| 远程 | Remote | 托管在服务器上的仓库副本 |
| 工作区 | Working Directory | 你正在编辑文件的目录 |
| HEAD | HEAD | 指向当前分支最新提交的指针 |
| 主分支 | main / master | 默认主分支（GitHub 默认用 main） |

## Git 操作

| 术语 | 英文 | 说明 |
|------|------|------|
| 变基 | Rebase | 将当前分支的提交重放到目标分支上 |
| 回退 | Reset | 移动分支指针以撤销提交/暂存 |
| 反转 | Revert | 创建新提交来撤销之前的修改 |
| 检出 | Checkout | 切换分支或恢复文件（新命令 switch/restore 更清晰） |
| 暂存 | Stash | 临时保存未提交的修改 |
| 挑选 | Cherry-pick | 从其他分支选取特定提交 |
| 压缩 | Squash | 将多个提交合并为一个 |
| 快进 | Fast-forward | 合并时直接前移指针，不生成合并提交 |
| 二分查找 | Bisect | 用二分法定位引入 bug 的提交 |
| 引用日志 | Reflog | 记录 HEAD 的所有移动，用于找回丢失提交 |
| 工作树 | Worktree | 同一仓库的多个并行工作目录 |
| 子模块 | Submodule | 嵌套在仓库中的另一个仓库 |

## GitHub 功能

| 术语 | 英文 | 说明 |
|------|------|------|
| 拉取请求 | Pull Request (PR) | 请求合并代码的审核流程 |
| 问题 | Issue | 用于追踪 bug、功能请求等 |
| 分叉 | Fork | 复制别人的仓库到自己的账户 |
| 代码审查 | Code Review | 审查代码质量和安全性 |
| 动作 | Actions | GitHub 的 CI/CD 自动化平台 |
| 工作流 | Workflow | Actions 的自动化配置文件 |
| 运行器 | Runner | 执行 Actions 的服务器 |
| 页面 | Pages | 静态网站托管服务 |
| 项目 | Projects | 看板式项目管理工具 |
| 讨论 | Discussions | 社区讨论区 |
| 包 | Packages | 包管理服务（npm、Docker、Maven 等） |
| 发布 | Release | 软件版本发布（基于 Tag） |
| 标签 | Tag | 标记特定提交（通常用于版本号） |
| 规则集 | Rulesets | 新式分支/标签保护规则 |
| 组织 | Organization | 团队/公司的账户集合 |
| 代码空间 | Codespaces | 云端开发环境 |
| Copilot | Copilot | AI 编程助手（补全、对话、代理） |
| 模型 | GitHub Models | 在 GitHub 上体验各种 AI 模型 |
| 依赖机器人 | Dependabot | 自动更新依赖、修复漏洞 |
| 代码扫描 | Code Scanning | 静态安全扫描（CodeQL） |
| 秘密扫描 | Secret Scanning | 检测泄露的密钥 |
| 网络钩子 | Webhook | 事件发生时向指定 URL 发请求 |
| 要点 | Gist | 分享代码片段 |
| 社区 | Community Profile | 仓库的社区健康度配置 |

## 安全相关

| 术语 | 英文 | 说明 |
|------|------|------|
| SSH | Secure Shell | 安全的远程连接协议 |
| 密钥 | Key | 用于身份验证的加密凭证 |
| 令牌 | Token | 用于 API 认证的字符串 |
| 个人访问令牌 | PAT (Personal Access Token) | 代替密码的认证方式 |
| 二步验证 | 2FA | 两因素身份验证 |
| 依赖项 | Dependencies | 项目依赖的其他软件包 |
| 漏洞 | Vulnerability | 安全漏洞 |
| 代码所有者 | CODEOWNERS | 定义代码审查责任人的文件 |
| OIDC | OpenID Connect | 让 Actions 无密钥访问云平台 |
| 软件物料清单 | SBOM | 软件成分清单 |
| 供应链安全 | Supply Chain Security | 保障依赖与构建链路安全 |

## 工作流术语

| 术语 | 英文 | 说明 |
|------|------|------|
| 主干开发 | Trunk-Based Development | 所有人直接向主分支提交 |
| 功能开关 | Feature Flags | 运行时控制功能启用/禁用 |
| 持续集成 | CI | 自动化构建和测试 |
| 持续部署 | CD | 自动化部署到生产环境 |
| 管道 | Pipeline | CI/CD 的工作流程 |
| 矩阵 | Matrix | 一套配置多环境并行测试 |
| 构件 | Artifact | Job 之间传递的构建产物 |
| 并发 | Concurrency | 控制同时运行的工作流数量 |
| 基础设施即代码 | IaC | 用代码管理基础设施（Terraform 等） |

## 版本控制

| 术语 | 英文 | 说明 |
|------|------|------|
| 提交信息 | Commit Message | 描述提交内容的文字 |
| 哈希 | Hash | 提交的唯一标识符（SHA-1，Git 正迁移到 SHA-256） |
| 历史 | History | 提交的有序列表 |
| 冲突 | Conflict | 合并时无法自动解决的差异 |
| 基准 | Base | 比较或合并的基础分支 |
| 上游 | Upstream | 原始仓库（相对于 Fork） |
| 下游 | Downstream | Fork 出的仓库 |
| 责问 | Blame | 查看每一行是谁、哪次提交改的 |

## 常用缩写

| 缩写 | 全称 | 说明 |
|------|------|------|
| PR | Pull Request | 拉取请求 |
| MR | Merge Request | 合并请求（GitLab 用法） |
| CI | Continuous Integration | 持续集成 |
| CD | Continuous Deployment / Delivery | 持续部署 / 交付 |
| LGTM | Looks Good To Me | 审查通过 |
| WIP | Work In Progress | 进行中 |
| TBD | To Be Determined | 待定 |
| N/A | Not Applicable | 不适用 |
| RTFM | Read The Manual | 先看文档（玩笑用语） |
| FWIW | For What It's Worth | 仅供参考 |
| ACK | Acknowledged | 已确认 |
| NIT | Nitpick | 小瑕疵（审查中的小意见） |
| SGTM | Sounds Good To Me | 我觉得可以 |

## 下一步

- [中文 Git/GitHub 术语对照表（更详细）→](T-chinese-glossary.md)
- [常见问题解答 →](C-faq.md)

---

<!-- side-nav -->
**上一篇**：[推荐学习资源](D-resources.md) · **下一篇**：[GitHub 快捷键指南](F-shortcuts.md) · [返回主线目录](../README.md)

# 阶段导读：GitHub 功能地图

> **层次**：工具参考（查阅） · 阶段导读，不按主线顺序读
>
> **怎么读**：先知道每个功能解决什么问题，用到时再去对应主线章节。

GitHub 的功能很多，主线只用到其中最核心的一圈。下面按“从代码到上线”的顺序排：

| 功能 | 解决什么 | 主线章节 |
|---|---|---|
| 仓库 / Code | 放代码、看提交、切分支 | [第 14 章](14-create-repo.md) |
| README / 文档 | 让项目 30 秒被看懂 | [第 15 章](15-readme-docs.md) |
| Issues | 记录 Bug、需求、任务 | [第 16 章](16-issues.md) |
| Pull Requests | 请求合并、审查、讨论 | [第 17 章](17-pull-requests.md) |
| Code Review | 把关正确性、安全、可维护性 | [第 18 章](18-code-review.md) |
| Actions | 自动跑检查、构建、部署 | [第 19 章](19-github-actions.md) |
| Pages | 静态站点托管 | [第 20 章](20-github-pages.md) |
| Projects | 看板和任务状态 | [第 21 章](21-github-projects.md) |
| Releases | 版本发布与说明 | [第 25 章](25-tags-releases.md) |

## 外围功能什么时候看

- **Discussions**：社区问答和投票，项目有用户社区再开。见 [I](I-github-discussions.md)。
- **Packages**：发 npm/Docker 包时再用。见 [J](J-github-packages.md)。
- **Copilot**：写代码时的 AI 助手。见 [H](H-github-copilot.md) 和 [W7](W7-copilot-advanced.md)。
- **Projects 的进阶用法**：多仓库、自动化、Roadmap。见 [W27](W27-project-management.md)。
- **企业功能**：组织、审计、SSO、合规。见 [W16](W16-github-enterprise.md)。

## 一个反直觉的点

Issue 和 PR 不是“论坛”，它们是**可被提交和合并关闭的任务记录**。`Closes #1` 把代码变更和问题绑定起来，这才是 GitHub 协作的核心。不要把它们当成聊天工具。

---

<!-- stage-nav -->
**上一篇**：[阶段导读：Git 基础命令地图](00-git-basics-guide.md) · **下一篇**：[阶段导读：协作与开源地图](00-team-collaboration-guide.md) · [返回主线目录](../README.md)

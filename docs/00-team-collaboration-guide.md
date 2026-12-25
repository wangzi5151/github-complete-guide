# 阶段导读：协作与开源地图

> **层次**：工具参考（查阅） · 阶段导读，不按主线顺序读
>
> **怎么读**：这一页说明“多人一起做”的几件事分别放在哪，操作看 [第 22–24 章](22-fork-contribute.md)。

一个人写代码只需要 Git；两个人以上就要回答：谁能改、怎么提、怎么评审、怎么发。主线把这些问题拆成三章：

| 问题 | 主线章节 | 关键概念 |
|---|---|---|
| 我没有仓库写权限，怎么贡献 | [第 22 章 Fork 与开源贡献](22-fork-contribute.md) | fork、upstream、PR from fork、CLA/DCO |
| 仓库里几个人怎么分工和防误操作 | [第 23 章 团队协作](23-team-collaboration.md) | 角色权限、分支保护、CODEOWNERS、模板 |
| 日常到底按什么节奏合并和发布 | [第 24 章 Git 工作流](24-git-workflow.md) | GitHub Flow、Git Flow、GitLab Flow、主干开发 |

## 记住三个分工

- **权限** 决定“能不能做”（第 23 章）。
- **流程** 决定“应该怎么做”（第 24 章）。
- **评审** 决定“做得好不好”（第 18 章）。

三者缺一不可：有权限没流程会乱；有流程没权限走不通；有流程没评审会堆 bug。

## 团队落地的最小清单

- [ ] `main` 受保护：必须 PR、必须 CI、禁止强推。
- [ ] 至少一人 review；CODEOWNERS 覆盖工作流和发布脚本。
- [ ] PR/Issue 模板和 CONTRIBUTING 写清提交格式、分支命名、本地怎么跑。
- [ ] 权限按最小原则；离开的人及时移除。
- [ ] 约定评审响应时间和发布节奏，写进文档而不是只靠口头。

## 延伸阅读

- 更细的团队规范：[W26 团队协作规范](W26-team-collaboration.md)、[W27 项目管理](W27-project-management.md)。
- 开源项目运营：[Y1 开源项目管理](Y1-open-source-project-management.md)、[Y2 毕业项目](Y2-open-source-capstone.md)。
- 企业治理：[W16 GitHub Enterprise](W16-github-enterprise.md)、[W25 企业治理](W25-enterprise-governance.md)。

---

<!-- stage-nav -->
**上一篇**：[阶段导读：GitHub 功能地图](00-github-features-guide.md) · **下一篇**：[阶段导读：安全与自动化地图](00-security-devops-guide.md) · [返回主线目录](../README.md)

# 阶段导读：安全与自动化地图

> **层次**：工具参考（查阅） · 阶段导读，不按主线顺序读
>
> **怎么读**：安全和自动化不是独立的两块，它们交叉在 Actions、依赖、权限和发布上。先看地图，再按需进章节。

## 主线里的位置

- **Automation**：[第 19 章 Actions](19-github-actions.md) 写第一个工作流，[第 20 章 Pages](20-github-pages.md) 自动部署，[第 25 章 Releases](25-tags-releases.md) 自动发布。
- **Security**：[第 28 章 安全与权限](28-security-permissions.md) 讲账号、仓库、Actions、依赖四层，以及密钥泄露后的处理顺序。
- **权限**：[第 23 章 团队协作](23-team-collaboration.md) 的分支保护和角色，是安全能力的底座。

## 按风险排序的检查表

| 风险 | 最小动作 | 在哪学 |
|---|---|---|
| 账号被盗 | 开 2FA，保存恢复码，定期清会话 | 第 03 章 |
| token 泄露 | 用 fine-grained PAT，设过期，先吊销再清历史 | 第 28 章 |
| 密钥提交进仓库 | `.gitignore` + Secret Scanning + Push Protection | 第 08、28 章 |
| Actions 权限过大 | 默认 `contents: read`，按 job 授权 | 第 19、28 章 |
| 依赖漏洞 | Dependabot alerts + security updates + 锁文件 | 第 28 章 |
| 生产被误部署 | Environment 审批、保护分支、OIDC | 第 23、28 章 |
| 大文件撑爆仓库 | Git LFS 或 Release 附件 | 第 27 章 |

## 自动化不是越多越好

每加一个工作流，就多一份维护成本和权限面。先问三个问题：

1. 这个检查重复劳动吗？如果人每次都要做，值得自动化。
2. 失败时会拦住合并吗？不会拦住的话，绿灯只是装饰。
3. 它需要什么权限？只给最小集合，密钥放 Environment。

## 延伸阅读

- Docker、K8s、Terraform、数据库 CI/CD：[W17](W17-docker-actions.md)、[X5](X5-kubernetes-github-actions.md)、[X6](X6-terraform-iac-github.md)、[W19](W19-database-cicd.md)。
- 供应链安全：[W13](W13-supply-chain-security.md)、[W10](W10-advanced-security.md)。
- 安全最佳实践汇总：[O-security-best-practices.md](O-security-best-practices.md)。

---

<!-- stage-nav -->
**上一篇**：[阶段导读：协作与开源地图](00-team-collaboration-guide.md) · **下一篇**：[阶段导读：进阶支线怎么选](00-advanced-features-guide.md) · [返回主线目录](../README.md)

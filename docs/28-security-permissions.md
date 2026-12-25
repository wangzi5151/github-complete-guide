# 安全与权限：密钥泄露之后，删文件已经晚了

> **层次**：核心主线（必读） · 第 28 章 / 30 · 项目：`my-site`
>
> **这一章解决**：管好账号、仓库、Actions 和依赖四层权限，知道泄露时先做什么。
>
> **接着上一章**：项目能发布、能收大文件了。现在补上最容易被忽略、出事最贵的一层：安全。
>
> **上一篇**：[大文件：一张 142 MB 的图，足够把你的仓库卡死](27-git-lfs.md)

先记住一条底线：**一旦秘密进了公开仓库，就当作它已经泄露**。删文件、改提交、删分支都不能让已经克隆或爬取的人忘掉。正确的第一步永远是吊销凭证，然后才是清理历史。

## 账号层：先把入口锁好

- **两步验证**：第 03 章已经打开，确认恢复码离线保存。有条件加 Passkey 或安全密钥。
- **会话和 SSH 密钥**：定期在 Settings → Sessions 和 SSH keys 页面删掉不认识的设备。旧电脑卖了，先删密钥。
- **Personal Access Token（PAT）**：能不用就不用，优先 `gh auth login` 或 GitHub App。必须用时选 **Fine-grained token**，只给需要的仓库和权限，设置过期时间。老式 classic token 的 `repo` 权限范围太大，别用。
- **不在聊天/截图里出现 token**：`gho_`、`ghp_` 开头的字符串都当密码。看到疑似泄露立刻去 Settings → Developer settings 撤销。

## 仓库层：别让秘密进去，也别让它扩散

`.gitignore` 是第一道门（第 08 章），但人会忘。第二道门是 GitHub 的自动扫描：

- **Secret scanning**：公开仓库默认开启，检测常见凭证格式；私有仓库需要 Advanced Security（部分组织计划包含）。
- **Push protection**：在推送前就拦住包含密钥的提交。你会看到：

  ```
  remote: - Push cannot contain secrets
  remote: 
  remote:   —— GitHub Personal Access Token ——————————————————
  remote:   locations:
  remote:     - commit: 1a2b3c4
  remote:       path: config/.env:3
  remote: 
  remote:   To push, remove the secret or follow the link to allow it.
  ```

  不要点 “allow secret”，除非你确认那是测试用的假值且不会用于任何系统。

- **Dependabot alerts**：依赖有已知漏洞时提醒。在 Settings → Code security 打开 Dependabot alerts 和 security updates。
- **CodeQL / code scanning**：静态分析找注入、路径遍历等问题，公开仓库免费。
- **Private vulnerability reporting**：让安全研究者能私下报告，而不是开公开 Issue。

`my-site` 是纯静态项目，依赖少，但仍要打开 secret scanning 和 push protection；以后引入 npm 依赖，Dependabot 就有用了。

## Actions 层：自动化也是攻击面

工作流能跑任意命令，权限给大了就是后门。几条硬规则：

1. **默认只读**。在工作流顶部写：

   ```yaml
   permissions:
     contents: read
   ```

   需要写 Issue/PR/Release 再单独加：

   ```yaml
   permissions:
     contents: read
     contents: write   # 仅 release 工作流需要
   ```

   注意重复写 `contents` 会覆盖；正确是按 job 分配：

   ```yaml
   jobs:
     release:
       permissions:
         contents: write
   ```

2. **Secrets 分级**：仓库 Secrets 所有工作流可用；敏感部署放 **Environment** 的 Secrets，并给环境加审批人，只有受保护分支能部署。
3. **固定 action 版本**：`@v7` 不够放心就固定到 commit SHA；不要用 `@main`。
4. **不要滥用 `pull_request_target`**：该事件有仓库写权限，如果又 checkout 了 PR 分支的代码，攻击者可以在 PR 里改脚本偷 Secrets。需要评论 PR 的机器人要非常小心。
5. **不用长期云密钥**：能用 OIDC（OpenID Connect）就让 Actions 临时换取云角色，别把 AWS/Azure 的长期 key 放 Secrets。
6. **日志脱敏**：不要把 `${{ secrets.X }}` 直接 echo；需要调试时用 `::add-mask::` 但最好根本不打印。

## 分支与发布权限

第 23 章的规则再强调一次：

- `main` 保护：必须 PR、必须 CI、禁止强推、禁止删除。
- 至少 1 个审查（GitHub 不允许批准自己的 PR）。
- CODEOWNERS 覆盖关键路径（`.github/workflows/`、发布脚本）。
- 生产部署用 Environment 审批，权限只给维护者。
- 贡献者按最小权限给；离组及时移除。

## 依赖和供应链

- 锁文件（`package-lock.json`、`pnpm-lock.yaml`）必须提交，`npm ci` 按锁文件安装。
- Dependabot 可以自动提 PR 升级依赖，但要配合 CI 和 review，不要自动合并所有大版本。

`.github/dependabot.yml` 示例：

```yaml
version: 2
updates:
  - package-ecosystem: "npm"
    directory: "/"
    schedule:
      interval: "weekly"
  - package-ecosystem: "github-actions"
    directory: "/"
    schedule:
      interval: "weekly"
```

第二段会定期检查 Actions 的版本，避免一直用旧 action。

## 真的泄露了怎么办

按顺序做，不要先删文件：

1. **吊销/轮换凭证**：GitHub token 去 Settings 撤销；云 key 去控制台禁用；数据库密码改掉。
2. **排查使用记录**：Audit log、Actions 运行记录、云服务访问日志，看有没有被利用。
3. **清理仓库历史**：用 `git filter-repo --path 泄露文件 --invert-paths` 重写，强推，并通知协作者重新克隆。注意：这只能减少扩散，不能收回已被克隆的副本。
4. **开启 push protection**，补 `.gitignore`，加 pre-commit 检查（如 gitleaks）。
5. **复盘**：为什么会被提交？是流程问题还是工具缺失？补上。

如果泄露的是开源项目里的密钥，还要考虑发安全公告、通知下游使用者。

## 新手最容易翻车的地方

- **删了文件但没吊销密钥**：仓库历史里还在，攻击者可能已经拿到。先吊销。
- **把 `.env` 提交后 `git rm` 再提交**：历史仍保留。用 `git filter-repo` 或至少当它已经泄露。
- **给 Actions 全部 `write` 权限**：一个被攻破的依赖就能改代码、发 Release。按 job 最小权限。
- **用 classic PAT 且永不过期**：一旦泄露长期有效。换成 fine-grained + 过期。
- **在 fork PR 上跑需要 Secrets 的部署**：Secrets 拿不到，硬要开 `pull_request_target` 又引入注入风险。
- **公开仓库里放真实用户数据/日志**：就算是“测试数据”也可能违反隐私要求。

## 两个常见问题

**Secret Scanning 报警说历史里有 token，但文件已经删了？** 报警看的是历史，不是当前工作区。先吊销 token，再决定是否重写历史（`git filter-repo`）；如果仓库公开且 token 曾有效，按已泄露处理并检查使用日志。

**Actions 里为什么不能用仓库 Secrets？** 如果是 fork PR，GitHub 默认不注入 Secrets；如果是普通 PR 却拿不到，检查 Secret 名称拼写、环境是否匹配，以及 workflow 是否在正确的 environment 下运行。

## 最后一条建议

安全不是一次配置，而是习惯：新仓库先开 2FA、Secret Scanning、分支保护；新工作流先写最小权限；新依赖先看 Dependabot；离开项目的人及时移除权限。发现泄露时先吊销、再排查、最后清历史，顺序错了会让损失扩大。把这些写进团队的安全清单，比出事后再复盘有用。

## 记住这两件事

1. 密钥泄露先吊销再清历史；`.gitignore` 防不住已经提交的东西，push protection 和 secret scanning 是第二道门。
2. Actions 默认只读、按 job 授权；敏感部署放受保护 Environment，不用长期云密钥。

## 下一章

[第 29 章：用 API 和 Webhook 把 `my-site` 接到外部世界 →](29-api-webhooks.md)

**配套练习**：[练习 14：安全扫描实战](../exercises/exercise-14-security-scan.md)（本章学完即可做；练习 34 会做更完整的安全基线。）

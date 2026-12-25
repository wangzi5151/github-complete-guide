# 常见问题解答

> **层次**：工具参考（查阅） · 不属于 00–29 主线，按需查阅
>
> **怎么读**：这一篇是查阅型内容，遇到问题按标题定位，不必从头读到尾。

> 收录 Git / GitHub 使用中最常被问到的问题。没找到答案？去 [常见错误排查指南](M-troubleshooting.md) 或提交 [Issue](https://github.com/wangzi5151/github-complete-guide/issues)。

## 基础问题

### Q: Git 和 GitHub 有什么区别？
**A:** Git 是版本控制软件（本地使用），GitHub 是基于 Git 的代码托管平台（在线服务）。类似的平台还有 Gitee、GitLab 等。

### Q: 如何修改 Git 提交的用户名和邮箱？
**A:**
```bash
git config --global user.name "新名字"
git config --global user.email "新邮箱"
# 注意：这不会修改历史提交，只对新提交生效
```

### Q: 如何撤销最后一次提交？
**A:**
```bash
# 保留修改（推荐）
git reset --soft HEAD~1

# 丢弃修改（危险）
git reset --hard HEAD~1
```

### Q: 如何查看某个文件的修改历史？
**A:**
```bash
git log --follow -p filename
```

### Q: `.gitignore` 不生效怎么办？
**A:** 文件已被 Git 跟踪时，`.gitignore` 对它无效。先取消跟踪再忽略：
```bash
git rm -r --cached 文件或目录
git commit -m "chore: 停止跟踪 xxx"
```

### Q: 如何忽略全局（所有仓库）的文件？
**A:** 创建全局忽略文件并配置：
```bash
git config --global core.excludesfile ~/.gitignore_global
echo ".DS_Store" >> ~/.gitignore_global
```

## 分支问题

### Q: 如何删除远程分支？
**A:**
```bash
git push origin --delete branch-name
```

### Q: 如何将一个分支的修改合并到另一个分支？
**A:**
```bash
git switch target-branch
git merge source-branch
```

### Q: 如何在不提交的情况下切换分支？
**A:**
```bash
git stash            # 暂存修改
git switch other-branch
git stash pop        # 恢复修改
```

### Q: 如何重命名分支？
**A:**
```bash
git branch -m old-name new-name
git push origin -u new-name
git push origin --delete old-name
```

### Q: 如何把某个提交单独应用到另一个分支？
**A:** 用 cherry-pick：
```bash
git switch target-branch
git cherry-pick <commit-hash>
```

## 远程问题

### Q: 如何修改远程仓库地址？
**A:**
```bash
git remote set-url origin new-url
```

### Q: 如何同步 Fork？
**A:**
```bash
git remote add upstream original-url
git fetch upstream
git switch main
git merge upstream/main
git push origin main
```

### Q: 如何强制推送？
**A:**
```bash
# 更安全的方式（先检查远程是否被别人改过）
git push --force-with-lease origin branch
```

### Q: 如何删除本地对远程已删分支的引用？
**A:**
```bash
git fetch --prune
```

## 冲突问题

### Q: 如何解决合并冲突？
**A:**
1. 打开冲突文件
2. 找到冲突标记 `<<<<<<<` 和 `>>>>>>>`
3. 手动选择保留的内容
4. 删除冲突标记
5. `git add` 标记为已解决
6. `git commit` 完成合并（变基则 `git rebase --continue`）

### Q: 如何取消正在进行的合并 / 变基？
**A:**
```bash
git merge --abort      # 取消合并
git rebase --abort     # 取消变基
```

### Q: 冲突太多想全用某一方的版本？
**A:**
```bash
git merge feature -X ours      # 全用当前分支
git merge feature -X theirs    # 全用对方分支
```

## 恢复问题

### Q: 如何恢复已删除的分支？
**A:**
```bash
git reflog                              # 找到分支最后的提交 hash
git checkout -b recovered-branch <hash>
```

### Q: 如何恢复误删的文件？
**A:**
```bash
git restore filename           # Git 2.23+
# 或
git checkout HEAD -- filename
```

### Q: 如何撤销已推送的提交？
**A:** 用 revert（不改写历史）：
```bash
git revert <commit-hash>
git push
```

### Q: 误提交了敏感信息（密码/密钥）怎么办？
**A:** 立即轮换该密钥（泄露即失效），然后用 [BFG](https://rtyley.github.io/bfg-repo-cleaner/) 或 `git filter-repo` 清除历史。仅删除并提交新版本**不够**，历史里还在。

## 认证问题

### Q: 如何避免每次输入密码？
**A:** 推荐 SSH 或 Git Credential Manager：
```bash
# 使用 SSH
git clone git@github.com:user/repo.git
# Windows/macOS 用 Git Credential Manager（一般随 Git 安装）
git config --global credential.helper manager
```

### Q: 如何使用 Token 认证？
**A:**
```bash
git clone https://<token>@github.com/user/repo.git
# 更推荐：把 token 交给 credential helper 保存
```

### Q: SSH 连接报 `Permission denied (publickey)`？
**A:** 常见原因：公钥没加到 GitHub、私钥路径不对、代理干扰。排查：
```bash
ssh -T git@github.com -v    # 看详细输出
ssh-add -l                  # 确认密钥已加载
```

## GitHub Actions 常见问题

### Q: 工作流为什么没触发？
**A:** 常见原因：`on:` 事件写错；push 的分支不在 `branches` 列表；文件在 `.github/workflows/` 之外；PR 来自 fork 且事件是 `pull_request`（部分事件不触发）。

### Q: 为什么日志里 secrets 显示为空？
**A:** `pull_request`（来自 fork）事件默认拿不到 secrets。敏感任务改用 `workflow_run` 或 `pull_request_target`（后者有安全风险，谨慎使用）。

### Q: Actions 跑太慢怎么优化？
**A:** 加依赖缓存（`actions/cache@v6` 或官方 setup 的 `cache` 参数）、用 matrix 并行、拆分 job、避免不必要的 checkout。

### Q: 免费额度是多少？
**A:** 公共仓库完全免费；私有仓库每月有免费分钟数（`ubuntu-latest` 相对最划算）。额度随账号类型变化，以官方文档为准。

## GitHub Copilot 常见问题

### Q: 学生 / 开源维护者能免费吗？
**A:** 能。学生认证后免费使用 Copilot Pro；活跃的开源维护者也有免费资格，见 [GitHub Education](https://education.github.com/)。

### Q: Copilot 生成的代码安全吗？
**A:** 不一定，可能有漏洞或依赖过时。务必人工审查 + 开启 CodeQL / Dependabot 等安全扫描兜底。

### Q: 我的代码会被拿去训练吗？
**A:** 付费版（Pro/Business/Enterprise）默认不会。Free 版可能用于训练（以官方说明为准）。

## 国内访问问题

### Q: GitHub 很慢 / 打不开怎么办？
**A:** 见 [GitHub 国内加速指南](Q-china-acceleration.md) 和 [国内直连完全指南](Q2-china-direct-access.md)：换 hosts、用镜像、配置代理等。

### Q: 国内有哪些 Git 托管平台？
**A:** Gitee、Coding、极狐 GitLab（GitLab 中国版）等，对比见 [国内 Git 托管平台](R-china-platforms.md)。

## 性能问题

### Q: 如何加速大仓库克隆？
**A:**
```bash
git clone --depth 1 url                       # 浅克隆
git clone --single-branch --branch main url   # 只克隆 main
```

### Q: 仓库越来越大怎么办？
**A:** 大文件用 Git LFS 管理（见 [Git LFS 大文件管理](27-git-lfs.md)）；历史大对象用 `git gc` 压缩。

### Q: 如何清理本地仓库？
**A:**
```bash
git gc             # 垃圾回收
git clean -fd      # 清理未跟踪文件（先 git clean -n 预览！）
```

## 下一步

- [推荐学习资源 →](D-resources.md)
- [常见错误排查指南 →](M-troubleshooting.md)
- [Git 与 GitHub 术语表 →](E-glossary.md)

---

<!-- side-nav -->
**上一篇**：[Git 别名配置](B-git-aliases.md) · **下一篇**：[推荐学习资源](D-resources.md) · [返回主线目录](../README.md)

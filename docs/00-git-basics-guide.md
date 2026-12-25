# 阶段导读：Git 基础命令地图

> **层次**：工具参考（查阅） · 阶段导读，不按主线顺序读
>
> **怎么读**：这一页是一张命令地图，用来查漏；每个命令的场景、报错和坑在 [第 06–13 章](06-how-git-works.md)，速查表另见 [A-common-commands.md](A-common-commands.md)。

Git 命令看起来多，日常其实围着四个问题转：**东西现在在哪、怎么存一版、怎么开分叉、怎么退回去**。对应到主线：

| 问题 | 核心命令 | 主线章节 |
|---|---|---|
| 东西现在在哪 | `git status`、`git diff`、`git log` | [第 06](06-how-git-works.md)、[第 09](09-log-diff.md) 章 |
| 怎么存一版 | `git init`、`git add`、`git commit` | [第 07](07-init-clone.md)、[第 08](08-add-commit.md) 章 |
| 怎么开分叉并合回来 | `git switch -c`、`git merge`、`git rebase` | [第 10](10-branching.md)、[第 11](11-merge-rebase.md)、[第 12](12-resolve-conflicts.md) 章 |
| 怎么退回去 | `git restore`、`git reset`、`git revert`、`git reflog` | [第 13 章](13-undo.md) |

## 最少要会的 12 条

```bash
git status --short          # 当前状态
git add <file>              # 放进暂存区
git commit -m "type: msg"   # 存档
git log --oneline --graph   # 看历史
git diff --staged           # 看将要提交的内容
git switch -c feat/x        # 开分支
git switch main             # 切分支
git merge feat/x            # 合并
git restore <file>          # 丢弃工作区改动
git restore --staged <file> # 撤出暂存区
git push -u origin main     # 推送到远端
git pull --ff-only          # 拉取且不自动合并
```

## 不要背，先弄清区别

- `restore` 管文件，`switch` 管分支，`reset` 管提交历史。
- `git diff` 看工作区，`git diff --staged` 看暂存区。
- 没推送用 `reset`/`amend`，已推送用 `revert`。
- `--hard` 会丢工作区改动，执行前先 `git status`。

---

<!-- stage-nav -->
**上一篇**：[阶段导读：注册账号与账号安全](00-github-signup-guide.md) · **下一篇**：[阶段导读：GitHub 功能地图](00-github-features-guide.md) · [返回主线目录](../README.md)

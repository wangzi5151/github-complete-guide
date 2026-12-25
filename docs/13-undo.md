# 后悔药：改错文件、提交过头、误删分支怎么办

> **层次**：核心主线（必读） · 第 13 章 / 30 · 项目：`my-site`
>
> **这一章解决**：分清 `restore`、`reset`、`revert` 和 `reflog`，知道每种场景该用哪一个。
>
> **接着上一章**：冲突解决完了。现在补上另一块安全感：做错了怎么退回去，而且不把别人的东西弄丢。
>
> **上一篇**：[冲突不是灾难：两个人改了同一行，怎么收场](12-resolve-conflicts.md)

Git 几乎什么都不丢，前提是你别一上来就 `reset --hard`。按场景记，比背命令有用。

## 场景一：改坏了文件，还没提交

直接丢弃工作区改动，回到最近一次提交（或暂存区）的样子：

```bash
git restore index.html
```

如果只想丢弃某个文件的改动，指定文件；想丢掉全部未提交改动（包括已暂存的），先确认没有想留的东西，再 `git restore .`。注意这只影响工作区，不影响历史。

已经 `git add` 了，想撤回暂存但保留文件内容：

```bash
git restore --staged index.html
git status --short
#  M index.html
```

旧写法 `git reset HEAD index.html` 效果一样。`restore` / `switch` 是 Git 2.23 起明确分开的命令，新手更容易记：**restore 管文件，switch 管分支，reset 管提交历史**。

想暂时收起手头改动去切分支：

```bash
git stash push -m "做到一半的深色模式"
git switch main
# 处理别的事
git switch feature/dark-mode
git stash pop
```

`git stash list` 能看到所有 stash，`git stash drop` 删除某条，`git stash apply` 应用但保留。stash 只适合临时放一下，别把它当长期存储；练习 9 会专门练。

## 场景二：提交信息写错了，或者漏了一个文件

提交刚做完、还没推送：

```bash
# 漏文件：补进暂存区后再 amend
git add style.css
git commit --amend --no-edit

# 只改提交说明
git commit --amend -m "fix: 修正页脚文案"
```

`--amend` 不是修改原提交，而是新建一个提交替换掉当前分支的最新提交，旧提交会留在 reflog 里。**已经推送到公开分支的提交不要 amend**，否则别人拉取时历史分叉，只能 force push，很麻烦。第 14 章 push 之后，这条尤其要注意。

## 场景三：提交了，但想撤掉这个提交

分两种：还没推送，和已经推送。

**还没推送**，可以用 `reset` 移动当前分支指针：

```bash
git reset --soft HEAD~1    # 撤销提交，改动留在暂存区
git reset HEAD~1           # 撤销提交，改动留在工作区（默认 mixed）
git reset --hard HEAD~1    # 撤销提交，改动直接丢掉
```

| 模式 | 提交历史 | 暂存区 | 工作区 | 什么时候用 |
|---|---|---|---|---|
| `--soft` | 回退 | 保留改动 | 保留改动 | 想重新提交，把几个提交合成一个 |
| `--mixed`（默认） | 回退 | 清空 | 保留改动 | 想重新挑文件提交 |
| `--hard` | 回退 | 清空 | **丢弃改动** | 确定这个提交和改动都不要了 |

`--hard` 是唯一会丢东西的模式。执行前 `git status` 确认没有未提交的活，执行后想反悔只能靠 reflog。

**已经推送**，不要改历史，用 `revert` 生成一个反向提交：

```bash
git revert <提交哈希>
```

输出类似：

```
[main 9a8b7c6] Revert "feat: 添加深色模式开关"
 1 file changed, 22 deletions(-)
```

它不会删除旧提交，而是在历史尾部加一个“把那次改动撤销掉”的新提交，适合已经共享的分支。撤销合并提交要指定父提交：`git revert -m 1 <合并提交哈希>`。

## 场景四：误删了分支或提交，以为没了

先深呼吸，然后：

```bash
git reflog
```

输出里会有一串 `HEAD@{0}`、`HEAD@{1}`，记录你最近切分支、提交、合并的动作。找到丢失提交的哈希，然后：

```bash
git switch -c rescue <丢失的哈希>
# 或把某个分支直接指回去
git branch -f main <目标哈希>
```

reflog 默认保留 90 天（不可达对象也可能留一阵），所以只要提交过，通常都能捞回来。真正找不回来的情况只有：从来没提交过、或者执行了清理并过了保留期、或者删除整个 `.git` 目录。

## 场景五：撤销当前的合并或变基

```bash
git merge --abort
git rebase --abort
```

如果合并已经提交了，用 `git revert -m 1 <合并提交>`。如果 rebase 已经改了一串提交，`git reflog` 找到 rebase 前的起点，`git reset --hard HEAD@{n}`（确认工作区干净再执行）。

## 新手最容易翻车的地方

- **用 `reset --hard` 解决问题**：未提交的改动直接没，且没有确认点。先 `git status`、先 commit 或 stash。
- **在已推送的 main 上 `reset` 后强推**：团队其他人的历史全乱。公共分支用 `revert`。
- **`git restore --staged` 以后以为文件也回到旧版**：它只撤暂存，工作区内容还在；要连内容一起丢用 `git restore`（不带 --staged）。
- **`git checkout -- file` 时手滑**：老命令会永久丢弃工作区改动，现在优先用 `git restore file`。
- **reflog 是救命草但不是长期备份**：重要分支还是推到远端。

## 恢复误删的文件和清理未跟踪文件

文件被删了但还没提交：

```bash
git restore style.css
```

已经提交的删除想找回旧版本：

```bash
git restore --source=HEAD~1 style.css
```

如果文件从来没被跟踪过，Git 帮不了你，只能看编辑器本地历史或系统备份。清理未跟踪文件要格外小心：

```bash
git clean -n    # 先看会删什么
git clean -f    # 确认后再删
git clean -fd   # 连目录一起删
```

`git clean` 删除的文件不进回收站，也没有 reflog 可救。执行前用 `-n` 预览，确认里面没有你还没 `git add` 的新代码。

最后，`git stash` 不是永久存储：`git stash drop` 之后也能通过 `git fsck --unreachable` 找到悬空对象，但很麻烦。重要的临时改动还是提交到一个 WIP 分支更稳。

## 三分钟自测

- 没 add 的改动用 `git restore 文件` 丢弃；已 add 用 `git restore --staged`。
- 没推送的提交用 `reset --soft/--mixed`，`--hard` 会丢工作区改动。
- 已推送的提交用 `git revert` 生成反向提交，不改写公共历史。
- 误删分支或提交先看 `git reflog`，找到哈希就能救回来。
- `git stash` 只适合临时存放，长期未完成代码放 WIP 分支更稳。

## 两个常见问题

**`git reset --hard` 之后还能恢复吗？** 提交过就能：`git reflog` 找到 reset 前的哈希，`git reset --hard <哈希>` 回去。但从未提交过的工作区改动没有对象可恢复，这就是为什么要先 commit 或 stash。

**`git revert` 和 `git reset` 怎么选？** 改动已在共享分支（如远程 main）用 revert，不动历史；只在本地、还没推送，用 reset 更干净。拿不准时优先 revert，至少不会破坏别人的克隆。

## 记住这两件事

1. 没推送用 `reset` / `amend`，已推送用 `revert`；`--hard` 会丢工作区改动，执行前确认。
2. `git reflog` 能找回大多数“消失”的提交和分支。

## 下一章

[第 14 章：在 GitHub 上建仓库，把 `my-site` 推上去 →](14-create-repo.md)

**配套练习**：[练习 9：Git Stash 实战](../exercises/exercise-9-stash.md)（学完本章做最合适，覆盖 stash 的保存、查看、恢复和清理。）

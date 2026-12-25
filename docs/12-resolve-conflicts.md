# 冲突不是灾难：两个人改了同一行，怎么收场

> **层次**：核心主线（必读） · 第 12 章 / 30 · 项目：`my-site`
>
> **这一章解决**：读懂冲突标记，保留双方真正想要的改动，安全完成合并。
>
> **接着上一章**：上一章的合并都很顺，因为改的是不同文件。这一章故意让两条分支改同一行，看看会发生什么。
>
> **上一篇**：[合并与变基：把深色模式接回 `my-site` 主线](11-merge-rebase.md)

先制造一次真实的冲突。从当前 `main` 开一个分支：

```bash
git switch -c docs/footer-copy
```

在 `index.html` 的页脚位置加一行：

```html
<footer>
  <p>© 2026 my-site · 保持简单</p>
</footer>
```

提交：

```bash
git add index.html
git commit -m "docs: 添加页脚版权信息"
```

切回 `main`，在同一个位置写另一个版本：

```bash
git switch main
```

```html
<footer>
  <p>© 2026 my-site · 用 GitHub 搭建</p>
</footer>
```

提交：

```bash
git add index.html
git commit -m "docs: 添加页脚并注明搭建方式"
```

现在合并：

```bash
git merge docs/footer-copy
```

输出：

```
Auto-merging index.html
CONFLICT (content): Merge conflict in index.html
Automatic merge failed; fix conflicts and then commit the result.
```

Git 不会替你猜哪句文案更好。它把冲突交给你，并停在「合并中」状态。

## 先看状态，别急着改

```bash
git status
```

```
On branch main
You have unmerged paths.
  (fix conflicts and run "git commit")
  (use "git merge --abort" to abort the merge)

Unmerged paths:
  (use "git add <file>..." to mark resolution)
        both modified:   index.html
```

`both modified` 表示两边都改了同一处。打开 `index.html`，会看到：

```
<<<<<<< HEAD
  <p>© 2026 my-site · 用 GitHub 搭建</p>
=======
  <p>© 2026 my-site · 保持简单</p>
>>>>>>> docs/footer-copy
```

含义：

- `<<<<<<< HEAD` 到 `=======`：**当前分支**（你正在合并进去的那一方）的内容，这里是 main 的版本。
- `=======` 到 `>>>>>>> docs/footer-copy`：**被合并分支**的内容。
- 这三行标记是 Git 插进去的，不是文件原本的内容。

先别删，`git log --merge` 看看两边各自是哪次提交改的，`git show` 读一下原因，再决定。多数时候不是二选一，而是把两边的意图合起来。这次可以改成：

```html
<footer>
  <p>© 2026 my-site · 用 GitHub 搭建，保持简单</p>
</footer>
```

把三行标记删干净，只留最终内容。保存后：

```bash
git add index.html
git status
# All conflicts fixed but you are still merging.
#   (use "git commit" to conclude merge)

git commit
```

直接 `git commit` 会弹出编辑器，里面预填了 `Merge branch 'docs/footer-copy'`。保存退出即可；不想改就 `git commit --no-edit`。

## 合并中的 ours 和 theirs

冲突时可以用：

```bash
git checkout --ours index.html     # 保留当前分支的版本
git checkout --theirs index.html   # 保留被合并分支的版本
```

但这等于放弃另一边，除非你确定，否则不要用。更常见的是在编辑器里手改，或者用 `git mergetool` 启动图形化对比工具（VS Code 自带三方合并界面，设置 `git config --global merge.tool vscode` 后可用）。

要特别注意：**rebase 时 ours/theirs 的含义会反过来**。rebase 是把你的提交放到目标分支后面，此时 `ours` 是目标分支，`theirs` 是你的提交。记不清就别用 `--ours/--theirs`，直接看标记里的分支名。

## 冲突的类型

`git status` 会列出不同状态：

| 状态 | 场景 | 怎么做 |
|---|---|---|
| `both modified` | 两边都改了同一文件同一处 | 手改合并 |
| `both added` | 两边都新建了同名文件 | 决定保留哪个或合并内容 |
| `deleted by us` / `deleted by them` | 一边删一边改 | 确认是要删还是要留 |
| `renamed` | 改名和修改撞在一起 | 看 diff，必要时保留新文件名 |

如果实在乱了，随时可以退出：

```bash
git merge --abort
```

回到合并前，工作区恢复到合并前状态。rebase 过程中则是：

```bash
git rebase --abort
```

或者解决当前冲突后：

```bash
git add <已解决的文件>
git rebase --continue
```

## 检查有没有漏掉的冲突标记

```bash
git diff --check
```

它会报告 leftover conflict markers 和行尾空白。提交前也可以搜一下：

```bash
grep -rn '<<<<<<<\|=======\|>>>>>>>' --include='*.html' .
```

确认没有标记残留，再 `git add` 和提交。别把 `<<<<<<<` 提交进仓库——这是最常见的“冲突解完了但页面显示一堆尖括号”的原因。

## 怎样少遇到冲突

冲突本身不是错，它是 Git 在说「这里有两份意图，需要人判断」。但可以少制造：

- **分支短命**：小而频繁的合并，冲突范围小。
- **开始前先同步**：从最新 `main` 开分支；分支放久了先 `git rebase main` 或合并 main。
- **一个文件一件事**：两个人同时重构同一个文件的同一段，最容易撞。
- **提交前看 diff**：`git diff --staged` 确认自己改了什么，别把格式化和逻辑改动混在一起。
- **团队约定格式**：缩进、换行符、自动格式化工具统一，能消掉大量“假冲突”。
- **合并前先拉**：在本地 `git fetch origin` 后看 `git log --graph --all`，知道别人改了什么。

## 新手最容易翻车的地方

- **直接删掉一边的内容**：看着干净了，其实丢了别人的功能。先读两边的提交说明。
- **删了标记但没 `git add`**：Git 仍认为未解决，提交会被拒绝。
- **提交里带 `<<<<<<<`**：页面或代码直接报错。提交前 `git diff --check`。
- **合并中途切分支**：会被 Git 拦住（“you need to resolve your current index first”），先解决或 abort。
- **冲突时慌张 `reset --hard`**：未提交的解决成果全没，而且可能丢别人提交。用 `merge --abort` 才是安全退出。

## 让 Git 记住你的解决方式

同样的冲突反复出现时，开启 rerere（reuse recorded resolution）：

```bash
git config --global rerere.enabled true
```

下次遇到相同冲突，Git 会自动套用上次的解决结果，并标记 `Resolved 'index.html' using previous resolution.`，你仍然要检查是否正确。多人长期维护同一分支时很省事。

冲突严重时用图形化三方对比：

```bash
git mergetool
```

VS Code 可以设成 `git config --global merge.tool vscode`，它会显示 Current / Incoming / Result 三栏。无论用什么工具，解决后都要：

1. `git diff --check` 确认没有残留标记；
2. 打开页面或跑测试，确认两份改动都还在；
3. `git add` 已解决文件，再 `git commit` 或 `git rebase --continue`。

rebase 过程中冲突和 merge 类似，但每解决一个提交要 `git rebase --continue`，中途想放弃就 `git rebase --abort`。不要在 rebase 冲突时用 `git commit` 代替 `--continue`，会产生重复提交。

## 三分钟自测

- `<<<<<<< HEAD` 是当前分支，`>>>>>>> 分支名` 是传入分支。
- 解决冲突 = 删标记、保留/融合双方意图、`git add`、提交。
- `git diff --check` 能发现漏删的冲突标记。
- 合并中 `--ours` 是当前分支；rebase 中含义反过来，别死记。
- 卡住就 `git merge --abort` 或 `git rebase --abort`，不要 `reset --hard` 赌。

## 两个常见问题

**冲突文件里两边都想要，怎么保留？** 手动删掉标记，把两边内容按需要排列组合；或者用 `git checkout --ours/--theirs` 先取一边，再把另一边的内容手工补回。关键是理解两边各自改了什么，读一下 `git log --merge`。

**解决完冲突但 `git commit` 报错？** 检查是不是漏了 `git add` 已解决的文件。`git status` 会列出仍然 `unmerged` 的路径；全部 `git add` 后才能提交。

## 最后一条建议

解决冲突后不要只看文件「没有尖括号」就提交，至少打开页面或跑一次测试。冲突的本质是两段历史对同一处做了不同假设，合并成功不代表行为正确；尤其是配置、依赖版本、数据库迁移，冲突解决后往往还要验证兼容性。把验证结果写进合并提交说明，后来的人会感谢你。

## 记住这两件事

1. 冲突标记左边是当前分支，右边是传入分支；解决 = 删标记 + 保留/融合双方意图 + `git add` + 提交。
2. 卡住就 `git merge --abort` / `git rebase --abort`，不要用 `reset --hard` 赌。

## 下一章

[第 13 章：提交错了、文件删了，Git 的后悔药怎么吃 →](13-undo.md)

**配套练习**：[练习 4：修复 Merge Conflict](../exercises/exercise-4-fix-conflict.md)（这一章学完就能做，题目会再走一遍完整冲突流程。）

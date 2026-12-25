# 合并与变基：把深色模式接回 `my-site` 主线

> **层次**：核心主线（必读） · 第 11 章 / 30 · 项目：`my-site`
>
> **这一章解决**：把功能分支合进 `main`，并弄清 `merge` 和 `rebase` 各自把历史变成什么样。
>
> **接着上一章**：`feature/dark-mode` 上有一个提交，`main` 还停在原地。这一章把两条线合到一起。
>
> **上一篇**：[开分支：给 `my-site` 加深色模式，又不动主线](10-branching.md)

## 最普通的合并：快进

先切回要接收改动的那条分支，再合并：

```bash
git switch main
git merge feature/dark-mode
```

如果主线在分叉后没有新提交，输出会是这样：

```
Updating 9c1d2e3..4f5e6d7
Fast-forward
 index.html | 12 ++++++++++++
 style.css  | 10 ++++++++++
 2 files changed, 22 insertions(+)
```

`Fast-forward` 的意思是：`main` 直接向前走到功能分支的提交，没有产生新的合并提交。历史还是一条直线，最省事。合并完可以删分支：

```bash
git branch -d feature/dark-mode
# Deleted branch feature/dark-mode (was 4f5e6d7).
```

## 两条线都往前走：三方合并

现在再开一个分支做「关于我」页面：

```bash
git switch -c feature/about
```

在 `index.html` 的 `</body>` 前加一段：

```html
<section id="about">
  <h2>关于</h2>
  <p>这是我在学 GitHub 时做的第一个站点。</p>
</section>
```

提交：

```bash
git add index.html
git commit -m "feat: 添加关于我区块"
```

切回 `main`，同时改一点别的，制造分叉：

```bash
git switch main
```

在 `style.css` 加：

```css
footer {
  margin-top: 3rem;
  color: #6e7781;
  font-size: 0.9rem;
}
```

提交：

```bash
git add style.css
git commit -m "style: 添加页脚样式"
```

现在两条分支各有一个新提交。合并：

```bash
git merge feature/about
```

输出：

```
Merge made by the 'ort' strategy.
 index.html | 6 ++++++
 1 file changed, 6 insertions(+)
```

这次没有 `Fast-forward`，Git 新建了一个合并提交，把两条父提交连在一起。用图看：

```bash
git log --oneline --graph --decorate --all
```

```
*   a1b2c3d (HEAD -> main) Merge branch 'feature/about'
|\
| * 8f9e0d1 (feature/about) feat: 添加关于我区块
* | 5c6d7e8 style: 添加页脚样式
|/
* 4f5e6d7 feat: 添加深色模式开关
...
```

三方合并的「三方」是：`main` 的最新提交、`feature/about` 的最新提交、两者的共同祖先。Git 比较这三者，把两侧的修改合到一起。两边改的是不同文件，自动合并成功。

如果不想快进、希望每次合并都留一个明确的合并节点，可以加 `--no-ff`：

```bash
git merge --no-ff feature/about -m "Merge branch 'feature/about'"
```

团队里是否要求 `--no-ff` 看规范；小项目用默认行为就很好。

## rebase：把分支「挪」到最新主线后面

假设场景换成这样：你从 `main` 开了 `feature/about`，写了一半，同事往 `main` 推了两个提交。这时你有两个选择：合并（merge）或者变基（rebase）。

merge 会生成一个合并提交，历史保留分叉形状；rebase 会把你这一个提交「摘下来」，重新接在 `main` 最新提交后面，历史变成一条直线：

```bash
git switch feature/about
git rebase main
```

输出类似：

```
Successfully rebased and updated refs/heads/feature/about.
```

再切回 `main`，这时合并就是快进：

```bash
git switch main
git merge feature/about
# Fast-forward
```

两者怎么选：

| | merge | rebase |
|---|---|---|
| 历史形状 | 保留分叉和合并提交 | 一条直线 |
| 是否改写提交 | 不改已有提交，只新增合并提交 | 重写分支上的提交（哈希会变） |
| 冲突处理 | 一次性在合并时解决 | 逐个提交解决，可能多次 |
| 适合 | 合入 `main`、公共分支 | 本地整理、让功能分支跟上主线 |
| 不适合 | 想保持线性历史时 | **已经推送并被别人使用的分支** |

最后一行是铁律：**不要 rebase 别人已经基于它工作的分支**。rebase 改了提交哈希，别人下次 pull 会得到两套历史，合并冲突莫名其妙。自己的工作分支、还没推或只有自己在用，随便 rebase；`main`、`develop`、别人的 PR 分支，别动。

## 合并/变基失败了怎么办

冲突会留到下一章详细讲。这里先记住两条安全出口：

```bash
git merge --abort    # 放弃这次合并，回到合并前
git rebase --abort   # 放弃这次变基，回到变基前
```

任何一步搞不清状态，先 `git status` 看提示，它通常会告诉你现在在 merge 中还是 rebase 中，以及下一步可以做什么。实在乱了，`git merge --abort` / `git rebase --abort` 回到干净状态，比硬着头皮操作安全。

## 常见报错

**`merge: feature/about - not something we can merge`**：分支名拼错，或者这个分支只存在于远程还没 fetch。`git branch -a` 看看。

**`fatal: Not possible to fast-forward, aborting.`**：你配了 `pull.ff only` 或用了 `--ff-only`，但历史已经分叉。先 `git log --graph --all` 看清，再决定 merge 还是 rebase。

**`error: Your local changes to the following files would be overwritten by merge`**：工作区有未提交改动，先提交或 stash。

**`CONFLICT (content): Merge conflict in ...`**：进入冲突状态，下一章专门处理；现在可以 `git merge --abort`。

## 新手最容易翻车的地方

- **在功能分支上把 main 合进来**：也能工作，但历史会很乱。通常是在 `main` 上合并功能分支，或者在功能分支上 rebase `main`。
- **rebase 已经推送的共享分支**：别人拉取后历史分叉。真要改，先和团队打招呼。
- **合并前不看 diff**：`git diff main feature/about` 先看清要合什么，尤其是别人提的 PR。
- **冲突时直接删掉冲突标记**：会丢掉一方的修改，第 12 章会教怎么保留双方意图。
- **合并后忘记删分支**：本地分支越堆越多，`git branch --merged` 能列出已合并的，批量清理。

## 合并前的预演与压缩合并

不想一上来就生成合并提交，可以先看结果：

```bash
git merge --no-commit --no-ff feature/about
git status
git diff --staged
```

确认没问题再 `git commit`，有问题 `git merge --abort`。这个技巧在合并别人 PR 或大分支时很有用。

如果功能分支上有一堆“再试一次”的提交，想在合并时压成一个，可以在 `main` 上做：

```bash
git merge --squash feature/about
git commit -m "feat: add about section"
```

`--squash` 不会产生两条父提交，而是把差异放进暂存区，由你写一个提交。注意它不会自动记录“来自哪个分支”的合并关系，后续 `git branch -d` 可能提示未合并，需要用 `-D` 或保留分支记录。

另一个容易忽略的点：合并前先 `git fetch origin`，确保自己看到的是最新主线；如果直接 `git merge` 一个本地过期分支，可能合并完才发现和远程冲突。

## 三分钟自测

- 合并前先切到接收方（通常是 main），再 `git merge 分支名`。
- 没有分叉时是 Fast-forward，有分叉时生成合并提交。
- rebase 会重写提交哈希，只用于自己未共享的分支。
- 不确定状态就 `git merge --abort` 或 `git rebase --abort`，回到操作前。
- 合并后记得 `git branch -d` 清理，`git branch --merged` 可以列出可删的分支。

## 两个常见问题

**合并后想反悔怎么办？** 合并还没提交时 `git merge --abort`；已经提交了，`git revert -m 1 <合并提交>` 生成反向提交。不要对已推送的 main 做 reset。

**为什么 rebase 后同一个提交的哈希变了？** rebase 会重新生成提交对象（新父提交、新时间戳等），哈希自然变化。因此它只适合还没有被别人使用的分支。

## 记住这两件事

1. 合并前先切到接收方（通常是 `main`）；没有分叉时 merge 是快进，有分叉时生成合并提交。
2. rebase 让历史变直，但会改写提交哈希；只在自己的分支上用，别碰共享分支。

## 下一章

[第 12 章：两个人改了同一行，冲突到底怎么解 →](12-resolve-conflicts.md)

**配套练习**：[练习 2：分支与合并练习](../exercises/exercise-2-branch-merge.md)（现在可以完整做；下一章练冲突时做练习 4。）

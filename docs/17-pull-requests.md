# Pull Request：把 #1 修好，并让改动安全进主线

> **层次**：核心主线（必读） · 第 17 章 / 30 · 项目：`my-site`
>
> **这一章解决**：从开分支到合并的完整 PR 流程，包括描述、审查、检查和合并方式。
>
> **接着上一章**：Issue #1 记录了「刷新后深色模式丢失」。现在动手修，并通过 PR 合进 `main`。
>
> **上一篇**：[Issue：把「页面有问题」写成一条能干活的任务](16-issues.md)

先回到本地，确认工作区干净、在 `main` 上：

```bash
cd ~/code/my-site
git status
# On branch main
# nothing to commit, working tree clean
git pull --ff-only
```

从最新主线开修复分支。分支名直接对应 Issue，别人一看就知道在干嘛：

```bash
git switch -c fix/remember-theme
# Switched to a new branch 'fix/remember-theme'
```

## 先写代码，再提交

第 10 章的脚本只切换 class，没有保存选择。改成读 `localStorage`，同时让按钮文字反映当前状态：

```html
<button id="theme-toggle" type="button">切换深色</button>
<script>
  const toggle = document.getElementById("theme-toggle");
  const saved = localStorage.getItem("theme");

  if (saved === "dark") {
    document.body.classList.add("dark");
    toggle.textContent = "切换浅色";
  }

  toggle.addEventListener("click", () => {
    const isDark = document.body.classList.toggle("dark");
    localStorage.setItem("theme", isDark ? "dark" : "light");
    toggle.textContent = isDark ? "切换浅色" : "切换深色";
  });
</script>
```

在浏览器里点一下、刷新一下，确认深色状态还在。再看 diff：

```bash
git diff
```

确认只改了该改的地方，没有顺手格式化整个文件。提交：

```bash
git add index.html
git commit -m "fix: remember theme choice across refreshes"
```

## 推送分支，创建 PR

```bash
git push -u origin fix/remember-theme
```

输出里 GitHub 会贴心地给出创建 PR 的链接：

```
remote:
remote: Create a pull request for 'fix/remember-theme' on GitHub by visiting:
remote:      https://github.com/你的用户名/my-site/pull/new/fix/remember-theme
remote:
To github.com:你的用户名/my-site.git
 * [new branch]      fix/remember-theme -> fix/remember-theme
```

打开链接，或者在仓库页面点 **Pull requests → New pull request**，确认：

- **base** 是要合入的分支，通常是 `main`；
- **compare** 是你的修复分支 `fix/remember-theme`；
- 页面下方能看到 Files changed，确认改动范围。

点 **Create pull request**。标题写清动作，正文要回答四件事：

```markdown
## 改了什么

- 用 localStorage 保存深色/浅色选择，刷新后恢复
- 按钮文字随当前主题变化

Closes #1

## 为什么

Issue #1：刷新页面后深色模式丢失，用户每次都要重新点。

## 怎么验证

1. 点击「切换深色」，页面变深
2. 刷新页面，仍是深色
3. 再点一次切回浅色，刷新后仍是浅色
4. 在 375px 宽度下重复一次

## 风险

只影响首页主题切换，不涉及其他页面。旧用户没有保存值时默认浅色。
```

正文里的 `Closes #1` 是关键：PR 合并后，Issue #1 会自动关闭，并在 Issue 时间线上留下引用。如果只想关联不想关闭，写 `Refs #1`。

右侧栏可以设置 Reviewers（审查者）、Assignees（负责人）、Labels（`bug`）、Projects、Milestone。个人项目可以先不填，但至少把 `Closes #1` 写进正文。

## PR 页面怎么看

创建后会进入 PR 详情页，顶部有几个标签：

- **Conversation**：描述、评论、审查记录、CI 状态时间线。
- **Commits**：这个 PR 包含的所有提交。
- **Checks**：Actions 等自动化检查结果，第 19 章会有内容。
- **Files changed**：逐行 diff。

看 diff 时，绿色是新增，红色是删除。点击行号旁边的 `+` 可以直接评论；在评论里用 **Start a review** 可以攒几条意见一起提交。审查结论有三种：

- **Comment**：只评论，不阻止合并。
- **Approve**：批准。
- **Request changes**：要求修改，通常会阻止合并。

如果只是小问题，可以点 **Add a suggestion**，代码片段会变成可直接 Apply 的建议，作者一键接受，省去来回复制。

## 修改 PR：直接往分支上追加提交

审查者说“按钮文案最好改成「深色模式」”。你不需要关掉 PR 重开，只要在同一个分支上继续提交：

```bash
git switch fix/remember-theme
# 改代码
git add index.html
git commit -m "fix: clarify theme toggle label"
git push
```

PR 会自动更新，新提交出现在 Commits 里。不要用 `git commit --amend` 改已经推送并被审查的提交，除非你确定要 force push 且和审查者沟通过了；force push 后旧评论可能对不上行。

## 合并前的检查

点 Merge 之前，确认三件事：

1. **审查通过**：有人 Approve；个人项目至少自己看一遍 Files changed。
2. **检查通过**：CI 绿灯。第 19 章会把检查接上，现在没有检查就是空。
3. **没有冲突**：如果显示 `This branch has conflicts that must be resolved`，按第 12 章在本地合并或 rebase `main`，解决后再 push。

如果分支落后于 `main`，页面会显示 `This branch is out-of-date with the base branch`。可以点 **Update branch** 让 GitHub 帮你合并 main 进来，也可以在本地 `git rebase main` 后 force push。团队规范不同，跟着仓库的 CONTRIBUTING 走。

## 合并方式：三种按钮，三种历史

PR 页面底部有三个选项：

| 方式 | 历史形状 | 适合 |
|---|---|---|
| **Create a merge commit** | 保留分支和合并提交 | 想保留完整开发过程 |
| **Squash and merge** | 把 PR 所有提交压成一个 | 分支里有很多“修错字”“再试一次”的提交 |
| **Rebase and merge** | 把每个提交接到 main 后面，线性历史 | 提交本身干净、想保持线性 |

个人项目常用 **Squash and merge**：PR 在页面上是一个清晰的功能单位，`git log` 也干净。如果 PR 里每个提交都有意义，用 Rebase and merge。合并提交适合需要保留分支上下文的团队。

选好后点 **Confirm merge**。合并成功页面会提示 **Delete branch**，点它删掉远程分支，保持仓库整洁。然后在本地同步：

```bash
git switch main
git pull --ff-only
git branch -d fix/remember-theme
```

现在 Issue #1 应该已经自动变成 Closed，PR 状态是紫色的 Merged。刷新 `main` 页面，深色模式的选择已经生效。

## Draft PR 和 Fork 来的 PR

代码还没写完，但想先让人看方向？创建 PR 时选 **Create draft pull request**。草稿 PR 不能合并，适合提前收集意见；准备好后点 **Ready for review**。

如果是没有写权限的外部贡献者，流程多一步 Fork：先把项目 Fork 到自己账号下，改完推到自己仓库，再向上游开 PR（第 22 章详讲）。PR 页面会显示来自哪个 fork、哪个分支。

## 常见报错

**`There isn't anything to compare`**：compare 分支和 base 分支没有差异，或者选成了同一个分支。检查是不是忘了提交、推错分支。

**`Can't automatically merge` / 冲突提示**：PR 和 main 改了同一处。本地 `git switch fix/remember-theme && git merge main`，解决冲突后 push。

**`You're not authorized to merge`**：没有写权限，或者分支保护要求审查/检查。等维护者操作，别去要 admin 权限。

**`This branch has no commits` / `No commits between main and ...`**：分支刚建，还没提交就推了。先 commit。

**PR 里出现了一堆无关文件**：分支开错了基，或者把不该提交的 `.env`、构建产物带进来了。先 `git diff main...fix/remember-theme --stat` 看清，再处理。

## 新手最容易翻车的地方

- **PR 太大**：一次改三十个文件，审查者看不完。一个 PR 解决一个 Issue，小步提交。
- **描述只有一句 “fix”**：审查者不知道背景和验证方式。按上面的四段写。
- **不关联 Issue**：半年后不知道这个 PR 为什么存在。至少写 `Closes #N`。
- **审查意见没回应就合并**：点完 Resolve 也要实际改或解释。礼貌但别装没看见。
- **合并后不删分支、不同步本地**：本地继续在旧分支上开发，后面推送一堆历史。
- **直接在 main 上改，再补 PR**：PR 会比较不出东西，或者历史已经乱了。先开分支。
- **审查时只点 Approve 不看 diff**：等于没审查。至少看 Files changed，必要时本地 checkout 跑一遍（`gh pr checkout 编号`，第 26 章）。

## 多人协作时 PR 还会遇到什么

**审查者要求改设计，不只是改一行**：别在评论里争半天，先在 PR 里把方案说清楚（可以补一段说明或一张图），达成一致后再改。改得多就拆成几个提交，审查者按 Commits 看更清楚；如果 PR 已经变得太大，关掉重开一个更聚焦的 PR 也是合理选择。

**PR 合并后 CI 才红**：说明 main 上的检查和 PR 上的检查不完全一致（比如只在 main 上跑的部署检查，或者两个 PR 单独绿、合并后互相影响）。先看 main 最近一次运行，必要时 `git revert` 合并提交或发一个 `fix` PR。分支保护要求 “Require branches to be up to date before merging” 能减少这种情况。

**同一个 PR 被 force push 后评论消失**：GitHub 会保留评论但可能标成 outdated。改历史前在 PR 里说一声；如果不是必须，优先追加提交而不是 amend/rebase 已推送的分支。别人正在基于你的分支工作时，force push 更要不打招呼不行。

**合并后本地没更新**：合并按钮是在 GitHub 上操作，本地 main 还停在旧提交。记得 `git switch main && git pull --ff-only`，再删本地分支；否则你下一次开分支会从旧提交开始，PR 里会莫名多出旧文件。

**想撤销已经合并的 PR**：不要删分支了事，用 `git revert -m 1 <合并提交哈希>` 生成反向提交，再开一个 PR 走一遍检查。这样历史里保留“曾经合过、后来撤了”的记录，比强推干净得多。

## 记住这两件事

1. PR = 一个分支请求合入另一个分支；描述写清改了什么、为什么、怎么验证，并用 `Closes #N` 关联 Issue。
2. 合并方式决定历史形状：merge 保留分叉，squash 压成一个，rebase 保持线性；合并后删分支并同步本地 main。

## 下一章

[第 18 章：审查别人的 PR，别只会说「LGTM」 →](18-code-review.md)

**配套练习**：[练习 3：Pull Request 工作流](../exercises/exercise-3-pull-request.md)（现在可以完整做：开分支、提交、推送、创建 PR、审查、合并、清理。）

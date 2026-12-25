# 开分支：给 `my-site` 加深色模式，又不动主线

> **层次**：核心主线（必读） · 第 10 章 / 30 · 项目：`my-site`
>
> **这一章解决**：创建、切换、查看和删除分支，理解分支只是一根指向提交的指针。
>
> **接着上一章**：`my-site` 的主线已经有了三个提交。想试一个可能改坏的样式，先开一条支线最稳。
>
> **上一篇**：[翻历史：别再说「我不知道这行是谁改的」](09-log-diff.md)

假设产品经理说“加个深色模式吧”。你不想直接在 `main` 上改：万一写到一半要修线上问题，工作区一团乱。更稳的做法是开一条功能分支，在支线上提交，做完再合并。

## 创建并切换分支

```bash
git switch -c feature/dark-mode
# Switched to a new branch 'feature/dark-mode'
```

`-c` 表示 create，创建后立刻切过去。旧写法是 `git checkout -b feature/dark-mode`，效果一样；`switch` 专门管分支切换，语义更清楚，第 02 章装的新版 Git 都能用。确认一下：

```bash
git branch
#   main
# * feature/dark-mode
```

星号表示当前分支。看分支指向哪个提交：

```bash
git branch -vv
# * feature/dark-mode 9c1d2e3 chore: ignore system and local environment files
#   main              9c1d2e3 chore: ignore system and local environment files
```

两条分支现在指向同一个提交。`git branch` 不是复制文件夹，只是新建一个 40 字节的引用文件。所以创建分支几乎是瞬间的，哪怕仓库里有十万个文件。

## 在支线上做深色模式

先给 `index.html` 加一个按钮和一段脚本：

```html
<button id="theme-toggle" type="button">切换深色</button>
<script>
  const toggle = document.getElementById("theme-toggle");
  toggle.addEventListener("click", () => {
    document.body.classList.toggle("dark");
  });
</script>
```

再在 `style.css` 末尾加：

```css
body.dark {
  background: #0d1117;
  color: #e6edf3;
}

body.dark a {
  color: #58a6ff;
}
```

提交：

```bash
git add index.html style.css
git commit -m "feat: 添加深色模式开关"
```

现在切回 `main` 看看：

```bash
git switch main
git status
# On branch main
# nothing to commit, working tree clean

git log --oneline
# 9c1d2e3 chore: ignore system and local environment files
# ...
```

打开浏览器，深色按钮消失了，`style.css` 也没有 `.dark`。因为 `main` 还停在原来的提交，那条支线的提交不在 `main` 的历史上。再看全部分支：

```bash
git log --oneline --graph --all
```

```
* 4f5e6d7 (feature/dark-mode) feat: 添加深色模式开关
* 9c1d2e3 (HEAD -> main) chore: ignore system and local environment files
* 7b2c4d5 style: add base typography
* 3f2a1bc chore: initialize personal homepage
```

这就是分支的形状：一条线从 `9c1d2e3` 分出去，各走各的。

## 分支命名和生命周期

分支名建议带上类型和意图：

- `feature/dark-mode`：新功能
- `fix/mobile-nav-overlap`：修 Bug
- `docs/readme-quickstart`：文档
- `refactor/link-checker`：重构

第 24 章会讲团队工作流；现在记住两个原则：**名称能看出在干什么**，**分支活得越短越好**。一个分支放三天还能接受，放三周就会和主分支差出几百个提交，合并时冲突一片。

如果忘了当前在哪个分支，`git status` 第一行会写 `On branch ...`；`git branch --show-current` 只输出名字，适合放进 shell 提示符。切换分支时，工作区里未提交的改动会跟着你走；如果目标分支上同一个文件有不同内容，Git 会拦下来：

```
error: Your local changes to the following files would be overwritten by checkout:
        index.html
Please commit your changes or stash them before you switch branches.
```

这时候要么先提交，要么 `git stash` 暂存起来，第 13 章和练习 9 会讲 stash。不要用 `--force` 硬切，除非你确定那些改动可以丢。

## 删除分支

合并之前 `git branch -d` 会拒绝删除，防止误删还没合并的工作：

```bash
git branch -d feature/dark-mode
# error: The branch 'feature/dark-mode' is not fully merged.
```

等第 11 章把它合并进 `main` 后，再执行 `-d` 就能删掉。确实不要了才用 `-D` 强删。删除分支只删除指针，提交对象还会留在 reflog 里一阵子，但别指望它当回收站。

## 常见报错

**`fatal: A branch named 'feature/dark-mode' already exists`**：同名分支已存在。`git branch` 看清楚，是要切过去（`git switch feature/dark-mode`）还是换个名字。

**`fatal: invalid reference: main`**：仓库里还没有 `main`，或者你拼错了。`git branch -a` 看现有分支；第一次 init 的默认分支名可能是 `master`。

**`error: Your local changes to the following files would be overwritten by checkout`**：见上面，先提交或 stash。

**`fatal: not a valid object name: 'feature/dark-mode'`**：切之前分支没创建成功，或者你在别的目录/别的仓库里。

## 新手最容易翻车的地方

- **以为切换分支会丢文件**：未提交的改动会跟着你走（除非冲突），已提交的改动在各自分支上，不会混。
- **在 main 上改完才想起开分支**：也不晚，先 `git switch -c feature/x` 把当前改动带过去，再提交；但别带着已提交的脏历史去切。
- **分支名重复或含义模糊**：`test1`、`new` 这种过两天自己都不认得。
- **长期不合并**：分支越拖越难合，最后只能整段重写。
- **在远程已存在的分支上强推**：第 17 章讲 PR 时会说为什么不要随便 force push。

## 重命名、远程跟踪和比较

分支名写错了可以改：

```bash
git branch -m feature/darkmode feature/dark-mode
# 当前分支改名可省略旧名
```

如果分支已经推送到远程，改名后要删旧远程分支并推送新分支：

```bash
git push origin --delete feature/darkmode
git push -u origin feature/dark-mode
```

看本地分支和远程的对应关系：

```bash
git branch -vv
git branch -r
git branch --merged main    # 已合并进 main 的分支，可安全删除
git branch --no-merged main # 还没合并的
```

比较两个分支的差异：

```bash
git log --oneline main..feature/dark-mode   # 分支独有的提交
git diff main...feature/dark-mode           # 从共同祖先到分支的差异
```

注意 `..` 和 `...` 在 log 和 diff 里的含义不完全一样：`git diff main...feature` 比较的是共同祖先到 feature，适合看 PR 的净变化；`main..feature` 在 log 里表示“在 feature 不在 main 的提交”。

## 三分钟自测

- 创建并切换分支用 `git switch -c`，切换已有分支用 `git switch`。
- `git branch -vv` 能看到每个分支指向的提交和跟踪的远程分支。
- 未提交改动会跟着切分支走；如果目标分支改了同一文件，Git 会拦下并提示你先提交或 stash。
- 删除未合并分支用 `-d` 会报错，`-D` 是强制删除，确认不要了再用。
- 分支要短命，一条分支只做一件事。

## 两个常见问题

**为什么切分支时文件变了，提交却还在？** 切换分支就是切换工作区到那个分支的快照。未提交改动会尝试带过去；带不过去（目标分支同文件有不同内容）Git 会阻止。

**可以同时在多个分支上工作吗？** 可以，用多个终端或 `git worktree add ../my-site-fix fix/xxx` 给同一仓库开多个工作目录，各自独立，不必来回切。

## 最后一条建议

远程分支和本地分支是两套名字：本地 `main` 跟踪 `origin/main`，删除本地分支不会删远程。推新分支用 `git push -u origin 分支名`，之后直接 `git push`；删除远程分支用 `git push origin --delete 分支名`。搞不清时 `git branch -vv` 和 `git remote -v` 一起看。

分支管理的目标不是“分支越多越专业”，而是让每条分支都能一句话说清目的、几天内合并。开分支前先想好它什么时候结束，比事后清理一堆 `test2`、`backup` 有效得多。

## 记住这两件事

1. 分支是指向提交的指针；`git switch -c` 创建并切换，`git branch -vv` 看它们指向哪。
2. 一条分支只做一件事，做完尽快合并，别让它长期漂在外面。

## 下一章

[第 11 章：把深色模式合回主线，顺便弄清 merge 和 rebase →](11-merge-rebase.md)

**配套练习**：[练习 2：分支与合并练习](../exercises/exercise-2-branch-merge.md)（学完第 11 章一起做，正好覆盖本章和下一章。）

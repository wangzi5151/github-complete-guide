# 建仓库：从空文件夹到 `my-site` 的第一天

> **层次**：核心主线（必读） · 第 07 章 / 30 · 项目：`my-site`
>
> **这一章解决**：用 `git init` 把空文件夹变成仓库，用 `git clone` 把已有的仓库搬下来。
>
> **接着上一章**：知道了 Git 存什么。现在动手创建主线项目 `my-site`，并认清「新建」和「克隆」两条路的区别。
>
> **上一篇**：[Git 到底存了什么：三棵树、四个对象和一堆指针](06-how-git-works.md)

先在终端里找一个你放代码的目录，没有就建一个：

```bash
mkdir -p ~/code && cd ~/code
mkdir my-site && cd my-site
git init
```

输出类似：

```
Initialized empty Git repository in /Users/you/code/my-site/.git/
```

看到 `.git` 目录就成功了。注意它现在只建了仓库管理文件，还没有任何提交，`git log` 会报：

```bash
git log
# fatal: your current branch 'main' does not have any commits yet
```

这是正常的，不是仓库坏了。`git status` 会告诉你当前在哪个分支、有没有文件：

```bash
git status
# On branch main
# No commits yet
# nothing to commit (create/copy files and use "git add" to track)
```

如果你的默认分支显示 `master`，回到第 05 章检查 `init.defaultBranch`，或者这次用 `git init -b main` 指定分支名。

## 创建 `my-site` 的第一批文件

先放一个最简单的首页：

```bash
cat > index.html <<'EOF'
<!doctype html>
<html lang="zh-CN">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>我的主页</title>
</head>
<body>
  <h1>你好，这里是 my-site</h1>
  <p>这个站点会随着教程一章一章长大。</p>
</body>
</html>
EOF
```

再看状态：

```bash
git status
```

```
On branch main

No commits yet

Untracked files:
  (use "git add <file>..." to include in what will be committed)
        index.html

nothing added to commit but untracked files present (use "git add" to track)
```

`Untracked files` 表示 Git 看见了这个文件，但还没开始跟踪它。下一章会用 `git add` 把它放进暂存区，然后做第一次提交。

可以顺手看看 Git 在文件夹里藏了什么：

```bash
ls -la
ls -la .git
```

`.git` 里至少有 `HEAD`、`config`、`description`、`hooks/`、`info/`、`objects/`、`refs/`。你不需要天天进去，但知道历史都在这，就能理解为什么备份仓库要连 `.git` 一起。

## `git init` 和 `git clone` 的区别

| | `git init` | `git clone <url>` |
|---|---|---|
| 用途 | 把当前空目录变成新仓库 | 把已有仓库完整复制下来 |
| 历史 | 从零开始 | 连所有提交、分支、标签一起复制 |
| 远程 | 没有 origin，需要手动加 | 自动设置 `origin` 指向来源 |
| 典型场景 | 自己从头开始一个项目 | 参与别人的项目，或换电脑继续写 |

`my-site` 是从零开始，所以用 `init`。从第 14 章起，我们会在 GitHub 上建远程仓库并把它连起来。现在先体会一下 `clone`。找一个公开仓库，克隆到临时目录：

```bash
cd ~/code
git clone https://github.com/octocat/Hello-World.git hello-world-demo
```

输出类似：

```
Cloning into 'hello-world-demo'...
remote: Enumerating objects: 13, done.
remote: Total 13 (delta 2), reused 13 (delta 2), pack-reused 0
Receiving objects: 100% (13/13), done.
Resolving deltas: 100% (2/2), done.
```

进去看看：

```bash
cd hello-world-demo
git log --oneline
git remote -v
git branch -a
```

你会看到完整历史，`origin` 指向 `https://github.com/octocat/Hello-World.git`，分支里有 `main` 和 `origin/main`。这些概念第 14 章再展开。练习完可以删掉这个临时目录，不要在里面乱改。

克隆时如果选了 SSH 地址（`git@github.com:...`），前提是第 04 章的 SSH 已配好；如果是公开仓库又没配 SSH，用 HTTPS 更省事。

## 常见报错

**`fatal: not a git repository (or any of the parent directories): .git`**：你不在仓库里。`pwd` 看一下路径，或者 `cd` 到有 `.git` 的目录。

**`fatal: destination path 'my-site' already exists and is not an empty directory`**：克隆目标文件已存在。换个目录名，或者先确认里面有没有你要保留的东西，别直接删。

**`warning: initializing an empty Git repository in the wrong directory`**：不小心在已有仓库的子目录里又 `git init` 了。检查 `git rev-parse --show-toplevel`，一个项目只保留最外层一个 `.git`。

**`hint: Using 'master' as the name for the initial branch`**：老版本 Git 的默认分支名。按第 05 章配置 `init.defaultBranch main`，或者 `git branch -m main` 重命名。

**在桌面或整个用户目录 `git init`**：会把所有文件都纳入 Git，`git status` 卡半天。永远先建一个专门的项目目录。

## 新手最容易翻车的地方

- **在桌面上直接 `git init`**：然后 `git status` 显示几千个文件，还不知怎么撤。删掉桌面上的 `.git` 即可，但删之前一定确认路径。
- **以为 `git init` 会提交文件**：不会，它只创建 `.git`。第一次提交在下一章。
- **把 `.git` 文件夹发给别人**：对方拿到的是完整历史，但里面可能有你不想要的旧密码或大文件；共享用 push/clone。
- **在已有仓库里套娃**：外层仓库会把内层当成普通嵌套目录，操作起来互相干扰；子模块有专门做法，第 W4 章再讲。

## 删除仓库、裸仓库和浅克隆

**把文件夹变回普通目录**：删掉里面的 `.git` 即可，工作区文件保留，但所有历史、分支、标签都没了。执行前确认 `pwd`，别在桌面或用户目录删错。

**裸仓库（bare repo）**：`git init --bare project.git` 没有工作区，只存历史，常用来做服务器端仓库或备份。普通项目不需要自己建裸仓库，GitHub 帮你做了这件事。

**浅克隆**：`git clone --depth 1 <url>` 只取最近一次提交，下载快、占空间小，适合只看代码或 CI 临时构建；代价是看不到完整历史，也不能直接 rebase 到很早的提交。需要完整历史时用 `git fetch --unshallow` 补齐。

**克隆到已存在的目录**：`git clone` 要求目标为空；如果目录里已有文件，先确认没有冲突，或者克隆到新目录再把需要的东西移过去。不要在已有文件上强行覆盖。

## 三分钟自测

- `git init` 只创建 `.git`，不会自动提交任何文件。
- `git clone` 会复制完整历史，并自动把来源设为 `origin`。
- 克隆目标目录必须为空，否则报 “already exists and is not an empty directory”。
- 一个项目只保留一个 `.git`，不要在仓库子目录里再 `init`。
- 不要在桌面或用户目录随手 `init`，否则 `git status` 会扫描成千上万个文件。

## 两个常见问题

**`git init` 之后没有 `main` 分支，正常吗？** 还没有第一次提交时，分支只是 unborn HEAD；`git status` 会显示 `On branch main`，`git log` 会提示没有提交。第 08 章提交后分支就出现了。

**克隆时用 SSH 还是 HTTPS？** 配好第 04 章 SSH 就用 SSH；没有 SSH 或网络只放行 HTTPS，就用 HTTPS + token。公开仓库用 HTTPS 克隆不需要登录，但推送仍需要凭证。

## 最后一条建议

克隆别人的仓库后，先看 `git remote -v` 和 `git branch -a`，确认默认分支叫 `main` 还是 `master`、远程是不是你想要的地址。不要在克隆下来的仓库里再 `git init`，也不要随手删掉 `.git` 里的文件“清理空间”。仓库体积大时先 `git count-objects -v` 看是历史大还是工作区大，再决定浅克隆还是稀疏检出。

如果你只是想看某个开源项目的代码，浅克隆加 `--filter=blob:none` 更省空间；但参与贡献、需要提交历史时，还是完整克隆最稳。不要在“练习仓库”上省这一步，很多报错都来自不完整的仓库。

## 记住这两件事

1. `git init` 创建空仓库，`git clone` 复制已有仓库并自动配好 `origin`。
2. 一个项目只保留一个 `.git`，而且别在桌面或用户目录随手 `init`。

## 下一章

[第 08 章：暂存和提交，做出 `my-site` 的第一个提交 →](08-add-commit.md)

**配套练习**：[练习 1：创建你的第一个仓库](../exercises/exercise-1-create-repo.md)（现在还不够，等第 14 章推送成功后再完整做。）

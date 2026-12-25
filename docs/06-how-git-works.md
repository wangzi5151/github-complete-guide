# Git 到底存了什么：三棵树、四个对象和一堆指针

> **层次**：核心主线（必读） · 第 06 章 / 30 · 项目：`my-site`
>
> **这一章解决**：理解工作区、暂存区、仓库的关系，知道提交里到底装了些什么。
>
> **接着上一章**：配置好了。现在先拆开 Git 的发动机看一眼，后面遇到冲突、reset、rebase 才不会靠背命令。
>
> **上一篇**：[Git 配置：先告诉 Git 你是谁，再顺手把坑填上](05-git-config.md)

很多教程把 Git 讲成「文件的神奇备份」。其实拆开 `.git` 目录，里面的东西少得意外：对象（object）、引用（ref）、一个索引文件，加上配置。弄懂这几样，`git status` 的三段输出、`git reset` 的三种模式、为什么分支创建那么快，就都能解释。

## 工作区、暂存区、仓库

先记住三个位置：

```
工作区 (working tree)   你编辑器里看到的文件
    │  git add
    ▼
暂存区 (index)          .git/index，下一次提交的清单
    │  git commit
    ▼
仓库 (repository)       .git/objects 里的提交历史
```

工作区就是你正在改的目录。暂存区（也叫 index）是一份“下次提交要包含什么”的快照清单，它让一次提交可以只挑部分改动。仓库则是所有提交、所有历史版本存放的地方。`git status` 就是比较这三者：

```
Changes not staged for commit:   工作区 vs 暂存区，有差异
Changes to be committed:         暂存区 vs 仓库，有新东西
Untracked files:                 工作区里有，暂存区和仓库都没有
```

## 四个对象：blob、tree、commit、tag

Git 把内容切成四类对象，全部放在 `.git/objects` 里，用内容的 SHA-1（新仓库也可以选 SHA-256）命名：

- **blob**：一个文件的内容。注意它只存内容，不存文件名。
- **tree**：一个目录。记录文件名、权限和对应的 blob 或子 tree。
- **commit**：一次提交。记录一个根 tree、作者、时间、提交说明和父提交。
- **tag**：附注标签，给某个提交起个名字，第 25 章会用。

初始化一个练习仓库亲眼看看：

```bash
mkdir git-internals && cd git-internals
git init
echo "hello" > a.txt
git add a.txt
git commit -m "first"
```

然后拆开最近一次提交：

```bash
git cat-file -p HEAD
```

输出大概是这样：

```
tree 4b825dc642cb6eb9a060e54bf8d69288fbee4904
author wangzi5151 <12345678+wangzi5151@users.noreply.github.com> 1766540000 +0800
committer wangzi5151 <12345678+wangzi5151@users.noreply.github.com> 1766540000 +0800

first
```

再顺着 tree 往下看：

```bash
git cat-file -p HEAD^{tree}
# 100644 blob ce013625030ba8dba906f756967f9e9ca394464a    a.txt

git cat-file -p HEAD^{tree} | awk '{print $3}' | xargs git cat-file -p
# hello
```

你看到的是：commit 指向 tree，tree 指向 blob。没有“差异文件”，每次提交都是一棵完整的目录树；没变的文件直接复用同一个 blob。这就是为什么 Git 创建分支、切换分支很快——分支只是一行指向 commit 的引用，不是把整个目录复制一遍。

## 引用和 HEAD

`.git/refs/heads/main` 文件里只有一个 40 位哈希，指向当前分支最新的提交：

```bash
cat .git/refs/heads/main
git rev-parse HEAD
git symbolic-ref HEAD
```

`HEAD` 通常是一句 `ref: refs/heads/main`，意思是“我现在在 main 分支上”。如果 HEAD 里直接是哈希，就是“分离头指针”（detached HEAD），常见于 checkout 到某个旧提交或标签。此时提交不会落到任何分支上，记得先建分支再改。

分支、标签、远程跟踪分支都是引用。它们很便宜，所以 Git 鼓励你多开短分支。

## 为什么 Git 操作大多是瞬时的

因为：

1. **本地**：提交、看历史、切分支都不联网。
2. **内容寻址**：同样的内容只存一份，重命名文件不会复制内容。
3. **快照复用**：tree 里没变的 blob 直接复用。
4. **打包压缩**：时间久了 Git 会把松散对象打成 packfile。`git count-objects -v` 能看到 `count`、`size-pack` 等数字。

`git gc` 会整理松散对象，通常自动触发，不用天天手动跑。

## 新手最容易翻车的地方

- **把 `.git` 当普通文件夹删掉或改里面的文件**：删了 `.git`，工作区还在，但所有历史都没了，仓库变回普通文件夹。
- **以为分支是文件夹副本**：不是，分支是提交的指针。删除分支只删指针，提交还在，直到被 gc 回收。
- **以为提交能随便改**：提交对象是只读的。`--amend` 是新建一个提交替换旧引用，旧提交仍在 reflog 里，过一阵才会被清理。
- **改了文件但没 `git add` 就 commit**：提交的是暂存区，不是工作区。`git commit -a` 只是帮你自动 add 已跟踪文件，新文件不会进去。
- **在 detached HEAD 上提交**：切回 main 后就“找不到”了，用 `git reflog` 能捞回来，第 13 章讲。

## 校验和与对象损坏

Git 用哈希校验内容。文件内容变一个字节，哈希就完全不同，所以历史里的对象无法被悄悄篡改而不被发现。可以手动检查仓库完整性：

```bash
git fsck --full
git cat-file -t HEAD          # commit
git cat-file -t HEAD^{tree}   # tree
git cat-file -t HEAD:index.html  # blob
```

`git fsck` 输出 dangling commit 不一定是坏事，可能是 reset 或 rebase 留下的旧对象，reflog 还能指到它；输出 missing blob 才是真的缺数据。另一个常被忽略的点：`.git/objects` 里有大量小文件时，`ls` 会慢，Git 会自动打包，也可以手动 `git gc`。打包后 `git count-objects -v` 里的 `in-pack` 会增加、`count` 会减少，这是正常现象。

## 三分钟自测

- `git add` 把内容写进暂存区（index），`git commit` 把暂存区固化成 commit。
- 一个 commit 指向一棵 tree，tree 指向 blob，文件名存在 tree 里，不在 blob 里。
- 分支只是指向 commit 的引用，所以创建和切换很快。
- HEAD 指向当前分支；直接指向哈希时是 detached HEAD。
- 删除 `.git` 等于清空全部历史，工作区文件会留下，但不是“恢复了仓库”。

## 两个常见问题

**为什么 `git commit` 没有包含我刚改的文件？** 提交的是暂存区。你改了工作区但没 `git add`，新内容不会进去；`git status` 会把它标在 `Changes not staged` 或 `Untracked`。

**`.git` 可以删掉重来吗？** 可以，但历史会全部消失，工作区文件留下。这适合“练习仓库搞乱了”，不适合真实项目。要保留历史，先 `git clone` 或把 `.git` 目录备份出来。

## 最后一条建议

理解对象模型最大的好处是排错时不慌：`fatal: bad object` 通常是对象损坏或仓库不完整，`dangling commit` 多半是 reset/rebase 留下的可恢复提交。先 `git fsck`，再用 `git cat-file` 和 `reflog` 判断，别急着重克隆。重克隆能解决同步问题，但会丢掉本地未推送的提交，所以动作之前先备份。

最后记住：Git 的“快”来自本地操作和内容复用，不是魔法。理解这一点，你就不会奇怪为什么切分支几乎瞬间完成，也不会在 `.git` 变大时慌张——先看 `git count-objects -v`，再决定 `gc` 还是清理大文件历史。

## 记住这两件事

1. 提交 = 根 tree + 父提交 + 作者信息 + 说明；分支只是指向提交的指针。
2. `git add` 把工作区内容放进暂存区，`git commit` 把暂存区固化成提交；没 add 的改动不会进去。

## 下一章

[第 07 章：创建 `my-site` 仓库，并把远程仓库克隆下来 →](07-init-clone.md)

**配套练习**：[练习 10：Interactive Rebase 实战](../exercises/exercise-10-interactive-rebase.md)（理解对象后再练历史整理会更清楚；第 11 章之后做。）

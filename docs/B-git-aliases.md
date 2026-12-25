# Git 别名配置

> **层次**：工具参考（查阅） · 不属于 00–29 主线，按需查阅
>
> **怎么读**：这一篇是查阅型内容，遇到问题按标题定位，不必从头读到尾。

> 别名（alias）把常用命令缩写，大幅提升输入效率。配置一次，终身受益。

## 常用别名

```bash
# 基本操作
git config --global alias.st status
git config --global alias.co checkout
git config --global alias.sw switch
git config --global alias.br branch
git config --global alias.ci commit
git config --global alias.cm "commit -m"

# 日志（lg 是最有用的别名，图形化历史）
git config --global alias.lg "log --oneline --graph --all"
git config --global alias.last "log -1 HEAD --stat"
git config --global alias.today "log --since='1 day ago' --oneline"
git config --global alias.hist "log --pretty=format:'%h %ad | %s%d [%an]' --date=short"

# 差异
git config --global alias.df "diff"
git config --global alias.dfs "diff --staged"

# 暂存 / 撤销
git config --global alias.unstage "restore --staged --"
git config --global alias.undo "reset --soft HEAD~1"
git config --global alias.uncommit "reset --soft HEAD~1"
git config --global alias.amend "commit --amend"

# 清理
git config --global alias.cleanup "!git branch --merged | grep -v '\\*\\|main\\|master' | xargs -n 1 git branch -d"
```

## 有用的组合别名

```bash
# 简洁状态
git config --global alias.s "status -sb"

# 添加所有修改并显示状态
git config --global alias.aa "!git add -A && git status"

# 提交所有修改
git config --global alias.ac "!git add -A && git commit"

# 推送到当前分支（自动关联上游）
git config --global alias.ps "push -u origin HEAD"

# 拉取并变基
git config --global alias.pl "pull --rebase"

# 显示所有分支的跟踪情况（修正：用 -vv）
git config --global alias.branches "branch -avv"

# 列出所有别名
git config --global alias.aliases "config --get-regexp '^alias\.'"

# 撤销上一次提交但保留改动（等于 undo）
git config --global alias.soft-undo "reset --soft HEAD~1"

# 撤销上一次提交并丢弃改动（危险）
git config --global alias.hard-undo "reset --hard HEAD~1"

# 显示每个文件的最近一次提交
git config --global alias.files "!git ls-files | xargs -I{} sh -c 'echo {}; git log -1 --format=\"  %h %s\" -- {}'"

# 找回丢失的提交（reflog 速记）
git config --global alias.rescue "reflog"
```

## 查看别名

```bash
# 列出所有别名
git config --global --list | grep alias

# 或直接查看配置文件
cat ~/.gitconfig
```

## 取消别名

```bash
git config --global --unset alias.st
```

## 配置文件

直接编辑 `~/.gitconfig`：

```ini
[alias]
    st = status
    co = checkout
    sw = switch
    br = branch
    ci = commit
    cm = commit -m
    lg = log --oneline --graph --all
    last = log -1 HEAD --stat
    unstage = restore --staged --
    undo = reset --soft HEAD~1
    s = status -sb
```

## 别名脚本（shell 命令）

以 `!` 开头的别名会交给 shell 执行，能组合多个命令。复杂逻辑用函数：

```bash
git config --global alias.cleanup "!f() { git branch --merged | grep -v '\\*\\|main\\|master' | xargs -n 1 git branch -d; }; f"
```

## 推荐一键配置

把下面整段粘贴到终端，一次配好所有常用别名：

```bash
git config --global alias.st status
git config --global alias.co checkout
git config --global alias.sw switch
git config --global alias.br branch
git config --global alias.ci commit
git config --global alias.cm "commit -m"
git config --global alias.lg "log --oneline --graph --all"
git config --global alias.last "log -1 HEAD --stat"
git config --global alias.df "diff"
git config --global alias.dfs "diff --staged"
git config --global alias.unstage "restore --staged --"
git config --global alias.undo "reset --soft HEAD~1"
git config --global alias.amend "commit --amend"
git config --global alias.s "status -sb"
git config --global alias.aa "!git add -A && git status"
git config --global alias.ac "!git add -A && git commit"
git config --global alias.ps "push -u origin HEAD"
git config --global alias.pl "pull --rebase"
git config --global alias.aliases "config --get-regexp '^alias\.'"
```

> 💡 相关：完整命令见 [常用命令速查表](A-common-commands.md)。

---

<!-- side-nav -->
**上一篇**：[常用命令速查表](A-common-commands.md) · **下一篇**：[常见问题解答](C-faq.md) · [返回主线目录](../README.md)

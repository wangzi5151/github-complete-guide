# 常用命令速查表

> **层次**：工具参考（查阅） · 不属于 00–29 主线，按需查阅
>
> **怎么读**：这一篇是查阅型内容，遇到问题按标题定位，不必从头读到尾。

> 按主题分类的 Git 常用命令。配合 [Git 别名配置](B-git-aliases.md) 使用更高效。

## 配置

```bash
git config --global user.name "名字"
git config --global user.email "邮箱"
git config --global init.defaultBranch main       # 默认主分支名
git config --global core.editor "code --wait"      # 默认编辑器
git config --list                                   # 查看所有配置
```

## 创建与克隆

```bash
git init                          # 初始化仓库
git clone <url>                   # 克隆仓库
git clone <url> <dir>             # 克隆到指定目录
git clone --depth 1 <url>         # 浅克隆（只取最近一次提交）
git clone --single-branch --branch main <url>   # 只克隆 main
```

## 基本操作

```bash
git status                        # 查看状态
git add <file>                    # 添加文件
git add .                         # 添加所有文件
git commit -m "message"           # 提交
git commit -am "message"          # 添加并提交（仅已跟踪文件）
git commit --amend                # 修改上次提交（信息或内容）
git mv <old> <new>                # 重命名（自动识别）
git rm <file>                     # 删除文件
git rm --cached <file>            # 停止跟踪但保留文件
```

## 分支

```bash
git branch                        # 查看本地分支
git branch -a                     # 查看所有分支（含远程）
git branch -vv                    # 查看分支跟踪关系
git branch <name>                 # 创建分支
git switch <branch>               # 切换分支（新语法）
git switch -c <branch>            # 创建并切换（新语法）
git checkout -b <branch>          # 创建并切换（旧语法）
git branch -m <new>               # 重命名当前分支
git branch -d <branch>            # 删除已合并分支
git branch -D <branch>            # 强制删除
git branch --merged               # 列出已合并分支
git branch --no-merged            # 列出未合并分支
```

## 合并与变基

```bash
git merge <branch>                # 合并分支
git merge --no-ff <branch>        # 禁用快进合并
git merge --abort                 # 取消合并
git rebase <branch>               # 变基
git rebase -i HEAD~3              # 交互式变基（整理最近 3 个提交）
git rebase --continue             # 解决冲突后继续
git rebase --abort                # 取消变基
git cherry-pick <commit>          # 挑选某个提交
git revert <commit>               # 反转某个提交
```

## 远程操作

```bash
git remote -v                     # 查看远程
git remote add <name> <url>       # 添加远程
git remote remove <name>          # 删除远程
git remote set-url <name> <url>   # 修改远程地址
git push -u origin <branch>       # 推送并设置上游
git push                          # 推送
git push --force-with-lease       # 安全强制推送
git pull                          # 拉取并合并
git pull --rebase                 # 拉取并变基
git fetch                         # 获取（不合并）
git fetch --prune                 # 清理已删除的远程分支引用
```

## 查看历史

```bash
git log                           # 查看日志
git log --oneline                 # 简洁日志
git log --oneline --graph --all   # 图形化日志
git log -5                        # 最近 5 次
git log --follow -p <file>        # 某文件的完整修改历史
git log --author="名字"           # 按作者过滤
git log --since="1 week ago"      # 按时间过滤
git diff                          # 工作区差异
git diff --staged                 # 暂存区差异
git show <commit>                 # 查看某次提交
git show HEAD:<file>              # 查看某文件在某提交的内容
git blame <file>                  # 每一行是谁改的
git shortlog -sn                  # 贡献者提交数排行
```

## 撤销操作

```bash
git reset --soft HEAD~1           # 软回退（保留修改和暂存）
git reset HEAD~1                  # 混合回退（保留修改，取消暂存）
git reset --hard HEAD~1           # 硬回退（丢弃修改，危险！）
git revert <commit>               # 反转提交（安全，推荐用于已推送）
git restore <file>                # 丢弃工作区修改
git restore --staged <file>       # 取消暂存
git checkout HEAD -- <file>       # 恢复文件（旧语法）
git reflog                        # 查看 HEAD 移动记录，找回丢失提交
```

## 标签

```bash
git tag                           # 查看标签
git tag <name>                    # 创建轻量标签
git tag -a <name> -m "message"    # 创建附注标签
git tag -a v1.0.0 abc1234 -m "msg"  # 给历史提交打标签
git push origin <tag>             # 推送单个标签
git push origin --tags            # 推送所有标签
git tag -d <name>                 # 删除本地标签
git push origin --delete <tag>    # 删除远程标签
```

## 暂存（Stash）

```bash
git stash                         # 暂存修改
git stash save "描述"             # 带描述的暂存
git stash list                    # 查看暂存
git stash pop                     # 恢复最近一次（并删除）
git stash apply                   # 恢复（不删除）
git stash apply stash@{1}         # 恢复指定暂存
git stash drop                    # 删除暂存
git stash clear                   # 清空所有暂存
```

## 二分查找（Bisect）

```bash
git bisect start                  # 开始二分查找
git bisect bad                    # 标记当前为坏提交
git bisect good abc1234           # 标记已知的好提交
# Git 自动切换提交，你测试后标记 good/bad
git bisect good                   # 或 git bisect bad
git bisect reset                  # 结束查找
```

## 子模块（Submodule）

```bash
git submodule add <url> <path>    # 添加子模块
git clone --recurse-submodules <url>  # 克隆时带上子模块
git submodule update --init --recursive  # 初始化子模块
git submodule update --remote     # 更新子模块到最新
```

## 清理

```bash
git clean -n                      # 预览将删除的未跟踪文件
git clean -f                      # 删除未跟踪文件
git clean -fd                     # 删除未跟踪文件和目录
git gc                            # 垃圾回收压缩仓库
```

## GitHub CLI（gh）

```bash
gh auth login                     # 登录
gh repo create <name>             # 创建仓库
gh repo clone <user>/<repo>       # 克隆仓库
gh issue create                   # 创建 Issue
gh issue list                     # 列出 Issue
gh pr create                      # 创建 PR
gh pr list                        # 列出 PR
gh pr checkout <number>           # 本地检出 PR
gh pr merge <number>              # 合并 PR
gh release create <tag>           # 创建 Release
gh run list                       # 查看 Actions 运行记录
gh run watch                      # 实时查看运行日志
```

## 下一步

- [Git 别名配置 →](B-git-aliases.md)
- [撤销操作详解 →](13-undo.md)

---

<!-- side-nav -->
**下一篇**：[Git 别名配置](B-git-aliases.md) · [返回主线目录](../README.md)

---

<!-- nav-extra -->
**上一篇**：[第 29 章：API 与 Webhooks](29-api-webhooks.md)

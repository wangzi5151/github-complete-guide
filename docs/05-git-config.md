# Git 配置：先告诉 Git 你是谁，再顺手把坑填上

> **层次**：核心主线（必读） · 第 05 章 / 30 · 项目：`my-site`
>
> **这一章解决**：配好提交身份、默认分支名、编辑器和几个能省掉日常麻烦的选项。
>
> **接着上一章**：SSH 让电脑能访问 GitHub。现在配置本地 Git，下一次提交才不会报 “Please tell me who you are”。
>
> **上一篇**：[配好 SSH：让 `git push` 不再每次问密码](04-ssh-keys.md)

第一次在一台新机器上提交，十有八九会看到这个：

```
Author identity unknown

*** Please tell me who you are.

Run

  git config --global user.email "you@example.com"
  git config --global user.name "Your Name"

to set your account's default identity.
```

Git 不关心你是不是 GitHub 用户，它只关心每次提交写谁的名字。下面这几条，装完 Git 就可以一次配好。

## 配置的三个层级

Git 配置分三层，优先级从低到高：

| 层级 | 位置 | 作用范围 | 命令 |
|---|---|---|---|
| system | `/etc/gitconfig` | 这台机器所有用户 | `git config --system` |
| global | `~/.gitconfig` | 当前用户所有仓库 | `git config --global` |
| local | 仓库内 `.git/config` | 只当前仓库 | `git config --local` |

日常用 global 就够；某个仓库要用不同身份（比如公司邮箱），就在那个仓库里用 `--local` 覆盖。查看当前值来自哪一层：

```bash
git config --list --show-origin
```

## 必配的四个值

```bash
# 提交记录里的名字。建议用 GitHub 昵称或英文名
git config --global user.name "wangzi5151"

# 用 GitHub 提供的 noreply 邮箱，避免暴露真实邮箱
git config --global user.email "12345678+wangzi5151@users.noreply.github.com"

# 新建仓库默认分支叫 main，而不是 master
git config --global init.defaultBranch main

# 默认编辑器。不要留 vim，除非你真的会用
git config --global core.editor "code --wait"
```

`user.email` 里的数字 ID 在 GitHub **Settings → Emails** 页面能看到，形如 `12345678+用户名@users.noreply.github.com`。如果你勾选了 “Keep my email addresses private”，提交时必须用这个地址；用错邮箱的提交不会被算进贡献图。

编辑器那行，`code --wait` 表示用 VS Code 打开并等窗口关闭再继续。用 Vim 的人改成 `vim`，用 nano 的改成 `nano`。Windows 上如果 `code` 不在 PATH，写完整路径或者暂时用 `"C:\\Program Files\\Microsoft VS Code\\bin\\code.cmd" --wait`。

## 强烈建议顺手配的

```bash
# 中文文件名不要显示成 \346\226\207 这种八进制转义
git config --global core.quotepath false

# pull 时默认快进；遇到分叉就停下来，不替你生成合并提交
git config --global pull.ff only

# fetch 时自动清理远端已经删除的分支
git config --global fetch.prune true

# 让 git status 带颜色、branch 更可读
git config --global color.ui auto
```

`pull.ff only` 是我最推荐的一条：它让 `git pull` 在本地和远端分叉时直接报错，而不是悄悄生成一个合并提交。新手最常见的事故就是“随手 pull 了一下，历史里多出一个奇怪的 merge”。报错后先 `git log --graph --all` 看清再决定是 `pull --rebase` 还是 `merge`，比自动合并安全。

如果你在国内需要代理，只给 GitHub 设，不要影响公司内网：

```bash
# 端口换成你本地代理的实际端口
git config --global http.https://github.com.proxy http://127.0.0.1:7890
```

取消用 `git config --global --unset http.https://github.com.proxy`。代理和 SSH 是两条线，SSH 的 443 配置在第 04 章。

## 换行符：Windows 上最容易踩的坑

Windows 用 `CRLF`，macOS/Linux 用 `LF`。Git 的默认处理方式取决于安装选项。仓库里最好放一个 `.gitattributes` 明确规则，比如：

```
* text=auto
*.md text eol=lf
*.sh text eol=lf
```

然后在各平台提交时执行 `git add --renormalize .`。如果你看到一次只改了一行，diff 却整个文件红绿一片，多半是换行符变了，不是代码变了。Windows 上常用：

```bash
git config --global core.autocrlf true
```

macOS/Linux 上用 `input`。不过有 `.gitattributes` 时，以 `.gitattributes` 为准。

## 别名：少敲几个字，但别搞到自己看不懂

```bash
git config --global alias.st status
git config --global alias.lg "log --oneline --graph --decorate --all"
git config --global alias.last "log -1 --stat"
```

之后 `git st` 等于 `git status`，`git lg` 看图形历史。别名是个人偏好，团队脚本里不要假设别人也配了你的别名。更多别名在 [B-git-aliases.md](B-git-aliases.md)。

## 验证配置

```bash
git config --global --list
```

应该能看到你刚写的 `user.name`、`user.email`、`init.defaultBranch`。再确认一下没有奇怪的旧配置把新值盖住：

```bash
git config --show-origin --get-all user.email
```

如果输出了多行，看路径判断哪个在生效；local 会覆盖 global。

## 新手最容易翻车的地方

- **邮箱写错**：GitHub 的贡献图和头像对不上，提交成了“无主提交”。改配置只影响之后的提交，历史里的旧提交要改得用 `git rebase`/filter，学习阶段一般不用管。
- **只配了 local，换目录就失效**：在仓库外执行 `git config user.name` 看不到值。用 `--global` 配默认值。
- **把 `pull.rebase` 和 `pull.ff` 设冲突**：两个都设时以更具体的行为为准，建议只设 `pull.ff only`，需要 rebase 时显式 `git pull --rebase`。
- **别名覆盖了原命令**：比如把 `status` 别名成别的东西，排错时自己都糊涂。
- **`core.editor` 没加 `--wait`**：Git 以为编辑器立刻退出，提交信息为空。加上 `--wait`。

## 仓库级覆盖和条件配置

全局配置是默认值，单个仓库可以覆盖。比如公司仓库要用工作邮箱：

```bash
cd ~/work/company-repo
git config --local user.email "you@company.com"
git config --local user.name "Your Name"
git config --show-origin --get user.email
# .git/config  you@company.com
```

也可以用 `includeIf` 按目录自动切换，避免每次手动设：

```ini
# ~/.gitconfig
[includeIf "gitdir:~/work/"]
  path = ~/.gitconfig-work
```

`~/.gitconfig-work` 里写工作身份。这样进入 `~/work/` 下的任何仓库都会自动用工作邮箱，离开就恢复个人配置。注意路径末尾的 `/` 不能少。

另一个常见问题是克隆别人的仓库后，`git remote -v` 指向的是 HTTPS 而不是 SSH，推的时候要求 token。统一改法：

```bash
git remote set-url origin git@github.com:用户名/仓库.git
```

如果仓库是从模板生成的，检查 `.git/config` 里有没有遗留的旧 remote。配置不是越多越好，先保证身份、默认分支、编辑器、换行符四件事正确，其余按痛点加。

## 备份和迁移你的配置

换电脑时，最值得带走的是 `~/.gitconfig` 和 `~/.ssh/config`（注意不要带私钥）。`git config --global --list` 可以先导出检查。不要把 token、密码写进 `.gitconfig`；代理地址可以，但也别写带账号密码的代理 URL。配置出问题时用 `git config --show-origin --list` 逐层排查，比删掉重装快。

## 三分钟自测

- 提交失败提示 “Please tell me who you are”，先配 `user.name` 和 `user.email`。
- 公开仓库用 noreply 邮箱，避免真实邮箱进入提交历史。
- 新仓库默认分支不是 main，检查 `init.defaultBranch`。
- 编辑器没加 `--wait`，会让提交信息为空。
- 仓库级配置能覆盖全局，`git config --show-origin --get 键` 查看真正生效的来源。

## 两个常见问题

**为什么提交记录里的作者和 GitHub 头像对不上？** 提交里写的是本机 `user.email`，不是登录账号。用 noreply 邮箱并确认该邮箱在 GitHub 已验证，提交才会算到你名下。旧提交要用 rebase 改，学习阶段一般不必。

**改了全局配置，某个仓库还是旧值？** 仓库的 `.git/config` 覆盖全局。`git config --show-origin --get user.email` 会显示来自哪个文件，把 local 的旧值删掉即可：`git config --local --unset user.email`。

## 记住这两件事

1. 先配 `user.name`、`user.email`、`init.defaultBranch main`，否则提交要么失败要么署名不对。
2. `core.quotepath false` 和 `pull.ff only` 能省掉中文文件名和意外合并两类常见麻烦。

## 下一章

[第 06 章：Git 到底存了什么，为什么它这么快 →](06-how-git-works.md)

**配套练习**：[练习 1：创建你的第一个仓库](../exercises/exercise-1-create-repo.md)（第 14 章会用到这里的身份配置；现在可以用 `git config --global --list` 自查。）

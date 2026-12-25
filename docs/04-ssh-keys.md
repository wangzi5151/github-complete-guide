# 配好 SSH：让 `git push` 不再每次问密码

> **层次**：核心主线（必读） · 第 04 章 / 30 · 项目：`my-site`
>
> **这一章解决**：生成一对 SSH 密钥，把公钥交给 GitHub，并验证终端能免密访问。
>
> **接着上一章**：账号有了。现在要把这台电脑和账号连起来，否则第 14 章推 `my-site` 时只能一遍遍输密码或 token。
>
> **上一篇**：[注册 GitHub 账号：别把用户名当网名随手起](03-signup-github.md)

先看看这台机器是不是已经有密钥：

```bash
ls -la ~/.ssh
```

如果看到 `id_ed25519` 和 `id_ed25519.pub`，说明以前生成过，可以直接跳到「把公钥加到 GitHub」。如果没有，或者只有旧的 `id_rsa`，建议新生成一把 ed25519 的，RSA 那套留给老系统。

## 生成密钥

在终端运行（把邮箱换成第 03 章注册 GitHub 用的邮箱，或者你的 noreply 邮箱）：

```bash
ssh-keygen -t ed25519 -C "123456+你的用户名@users.noreply.github.com"
```

它会问三件事：

```
Generating public/private ed25519 key pair.
Enter file in which to save the key (/Users/you/.ssh/id_ed25519):
Enter passphrase (empty for no passphrase):
Enter same passphrase again:
```

路径直接回车，用默认的 `~/.ssh/id_ed25519`。passphrase 建议设一个——它给私钥再加一层锁；如果嫌每次输入麻烦，可以留空，但那样任何能读到你用户目录的程序都能用这把钥匙。至少把私钥文件的权限守好：`chmod 600 ~/.ssh/id_ed25519`。

成功后你会得到两个文件：

- `id_ed25519`：**私钥**，只能留在本机，不要发给任何人，不要提交进仓库。
- `id_ed25519.pub`：**公钥**，就是要贴到 GitHub 上的那一串。

## 把公钥加到 GitHub

先打印公钥：

```bash
cat ~/.ssh/id_ed25519.pub
```

输出是一行，以 `ssh-ed25519` 开头，中间一长串，末尾是注释（邮箱）。整行复制。不想手动选可以：

```bash
# macOS
pbcopy < ~/.ssh/id_ed25519.pub
# Windows Git Bash
clip < ~/.ssh/id_ed25519.pub
# Linux（Wayland）
wl-copy < ~/.ssh/id_ed25519.pub
```

然后打开 GitHub：**头像 → Settings → SSH and GPG keys → New SSH key**。

- **Title** 填一个能认出设备的名字，比如 `macbook-air-2026`、`windows-desktop`。以后丢设备可以按名字删。
- **Key type** 选 `Authentication Key`。
- **Key** 粘贴整行公钥，点 Add SSH key。

GitHub 可能会让你再验证一次密码或 2FA，正常。

## 让 ssh-agent 记住私钥

macOS 和大多数桌面 Linux 会自带 ssh-agent。Windows 的 Git Bash 也能用，但服务可能没开。先启动：

```bash
eval "$(ssh-agent -s)"
ssh-add ~/.ssh/id_ed25519
```

成功会显示 `Identity added: ...`。macOS 上想把 passphrase 存进钥匙串：

```bash
ssh-add --apple-use-keychain ~/.ssh/id_ed25519
```

并在 `~/.ssh/config` 里加：

```
Host github.com
  AddKeysToAgent yes
  UseKeychain yes
  IdentityFile ~/.ssh/id_ed25519
```

Linux 如果每次开终端都要重新 `ssh-add`，可以在 shell 配置里加启动命令，或者用 `keychain` 工具。Windows 可以在 Git Bash 里跑 `eval "$(ssh-agent -s)"`，也可以在“服务”里启动 OpenSSH Authentication Agent 并设为自动。

## 验证连接

第一次连接 GitHub 会问 host key 指纹：

```
The authenticity of host 'github.com (140.82.112.3)' can't be established.
ED25519 key fingerprint is SHA256:+DiY3wvvV6TuJJhbpZisF/zLDA0zPMSvHdkr4UvCOqU.
Are you sure you want to continue connecting (yes/no/[fingerprint])?
```

这是正常的，GitHub 的官方指纹可以在文档里核对。输入 `yes` 回车，之后会记住。然后：

```bash
ssh -T git@github.com
```

看到这一句就通了：

```
Hi 你的用户名! You've successfully authenticated, but GitHub does not provide shell access.
```

注意它说的是“不提供 shell”，不是报错，这正是成功的样子。

## 出问题怎么查

**`Permission denied (publickey)`**：最常见。按顺序查：

1. 私钥加进 agent 了吗？`ssh-add -l` 有没有列出？
2. 公钥真的贴对了吗？到 GitHub 的 SSH keys 页面核对指纹，`ssh-keygen -lf ~/.ssh/id_ed25519.pub` 可以算。
3. 你连的是不是 `github.com` 的 22 端口被网络挡了？试 `ssh -T -p 443 git@ssh.github.com`，并在 `~/.ssh/config` 里给 `github.com` 配 `Port 443`、`Hostname ssh.github.com`。这是国内网络下很常见的绕行方式。
4. 有多个密钥？`ssh -vT git@github.com` 会打印它到底尝试了哪个文件，看有没有选错。
5. 仓库 remote 是 HTTPS 地址？`git remote -v` 看一眼；用 SSH 的地址应该是 `git@github.com:用户名/仓库.git`，不是 `https://...`。第 14 章会设置。

**`Could not open a connection to your authentication agent`**：agent 没启动，重新跑 `eval "$(ssh-agent -s)"`，或者检查 shell 配置。

**`Bad permissions` / `UNPROTECTED PRIVATE KEY FILE`**：私钥权限太宽。`chmod 600 ~/.ssh/id_ed25519`，`chmod 700 ~/.ssh`。

## 关于多账号和部署密钥

如果你有公司账号和个人账号，不要共用一把密钥。为每个账号生成不同文件，在 `~/.ssh/config` 里用 `Host` 别名区分：

```
Host github-work
  HostName github.com
  User git
  IdentityFile ~/.ssh/id_ed25519_work
```

克隆时用 `git@github-work:公司/仓库.git`。部署密钥（Deploy Key）则是只给单个仓库读写权限的密钥，适合服务器拉代码，别拿它当个人账号用。

## 新手最容易翻车的地方

- **把私钥发给别人或贴进 Issue**：公钥可以公开，私钥绝对不行。看到 `-----BEGIN OPENSSH PRIVATE KEY-----` 就立刻警觉。
- **忘了 passphrase 又没加 agent**：每次 push 都要输，容易以为配置没生效。
- **以为配了 SSH 就自动配好 Git 提交身份**：没有。第 05 章还要设置 `user.name` / `user.email`。
- **网络问题当成密钥问题**：先 `ssh -vT` 看卡在哪一步，再判断是认证失败还是连不上。

## 一份可用的 `~/.ssh/config`

把常用配置写进 `~/.ssh/config`，以后不用记参数：

```
Host github.com
  HostName github.com
  User git
  IdentityFile ~/.ssh/id_ed25519
  AddKeysToAgent yes
  # 22 端口被挡时取消下面两行注释
  # HostName ssh.github.com
  # Port 443
```

注意 `Host` 是别名，`HostName` 才是真实地址。上面这样写，`ssh -T git@github.com` 就会自动用指定私钥。若有两个账号，再加一段：

```
Host github-work
  HostName github.com
  User git
  IdentityFile ~/.ssh/id_ed25519_work
```

然后远程地址写成 `git@github-work:公司/仓库.git`。`ssh -G github.com | grep -E 'identityfile|port|hostname'` 可以检查最终生效的配置，比猜快。

第一次连接后，GitHub 的主机指纹会写进 `~/.ssh/known_hosts`。以后如果提示 “REMOTE HOST IDENTIFICATION HAS CHANGED”，先确认是不是网络中间人；不要直接删 known_hosts 了事。GitHub 官方页面列有当前指纹，可对比。

## 私钥丢了或设备丢了

私钥丢了不能恢复，只能重新生成一把，把新公钥加到 GitHub，然后删掉旧公钥。设备丢了更要立刻到 Settings → SSH and GPG keys 删除那台设备的 key，避免别人用它访问你的仓库。若私钥曾经泄露（比如误提交、误发聊天），同样按“先删 key、再排查记录”处理；只改密码没用，因为 SSH 认证不看密码。

## SSH 还是 HTTPS + Token

SSH 配一次长期省事，适合每天推代码；HTTPS + Personal Access Token 适合临时环境、CI 或公司代理只放行 443 的情况。两者不冲突，可以同时存在：`git remote -v` 看当前仓库用哪种，想换就 `git remote set-url`。不要在 HTTPS 地址里手写 `https://用户名:token@github.com/...`，token 会留在 `.git/config` 和 shell 历史里；用 `gh auth login` 或凭据管理器保存。

## 三分钟自测

- 私钥 `id_ed25519` 不分享、不提交；只有 `.pub` 公钥贴到 GitHub。
- `ssh -T git@github.com` 成功会显示 `Hi 用户名!`，不是报错。
- 失败先看 `ssh-add -l` 和 `ssh -vT`，区分认证失败和端口被挡。
- 22 端口不通时，用 `ssh.github.com:443`，并写进 `~/.ssh/config`。
- 每个 GitHub 账号用独立密钥，不要一把钥匙走天下。

## 两个常见问题

**为什么 GitHub 显示 key 已添加，仍然 permission denied？** 最常见是 agent 里加载了另一把旧 key，或者 `~/.ssh/config` 的 `IdentityFile` 写错路径。`ssh -vT git@github.com` 会打印尝试过的文件，逐个核对。

**`ssh -T` 必须输入 `yes` 接受指纹吗？** 第一次连接会问 host key，核对官方指纹后输入 `yes` 是正常的；之后指纹存在 `known_hosts`，不会再问。指纹突然变化时不要直接 `yes`。

## 记住这两件事

1. 私钥留在 `~/.ssh`，公钥贴到 GitHub；验证成功的标志是 `Hi 用户名!`。
2. 连不上时先分清认证失败（publickey）还是端口被挡（换 443）。

## 下一章

[第 05 章：Git 配置，把名字、编辑器和换行符一次设对 →](05-git-config.md)

**配套练习**：[练习 1：创建你的第一个仓库](../exercises/exercise-1-create-repo.md)（第 14 章第一次用 SSH push，届时回头检查 `ssh -T` 是否还正常。）

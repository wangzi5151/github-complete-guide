# 注册 GitHub 账号：别把用户名当网名随手起

> **层次**：核心主线（必读） · 第 03 章 / 30 · 项目：`my-site`
>
> **这一章解决**：注册账号、验证邮箱、打开两步验证，并让本机 Git 的记录和账号对得上。
>
> **接着上一章**：Git 已经装好。现在要有账号，才能把 `my-site` 推到一个属于自己的远端仓库。
>
> **上一篇**：[把 Git 装到电脑上：三个系统，一次说清](02-install-git.md)

打开 [github.com/signup](https://github.com/signup)。注册页要填的东西不多：邮箱、密码、用户名。麻烦的是后面——很多人注册完就关页面，结果第 04 章配 SSH、第 14 章推仓库时被登录验证拦住。

## 用户名怎么选

用户名会出现在仓库地址里，成为 `github.com/<用户名>`，也是别人认你的第一眼。它一旦被占用就不能重复，之后可以改但会牵动旧链接。选之前想清楚三件事：

- **别用中文或空格**：只允许字母、数字、连字符，长度上限 39 个字符。中文昵称放 Profile 的 Name 字段，不放这里。
- **别用敏感信息**：出生日期、手机号、学校学号都不要放。
- **尽量和你长期用的 ID 一致**：`wang-zhangsan` 这种带连字符的比 `zhangsan_1988` 好记。想匿名就起一个稳定的英文 ID，不要用 `abc123` 这种三个月后自己都忘掉的名字。

如果提示 “Username is not available”，换几个组合再试，不要反复提交导致风控。如果提示 “Too many attempts”，等一会儿再试，或者换个网络。

## 验证邮箱和选择计划

注册后会收到 GitHub 的验证邮件。没收到先看垃圾箱；还是没有，在设置里点 “Resend verification email”。**邮箱没验证前有些功能用不了**，比如开通 Actions 时的权限提示、找回密码，所以这一步别拖。

验证完会让你选计划。个人学习直接选 **Free**：

- 公开仓库无限；
- 私有仓库无限；
- 免费版私有仓库每月有 2,000 分钟 Actions 和 500 MB Packages 存储；
- 公开仓库的 Actions 分钟不计费（但有并发和使用政策限制）。

学生可以去 [GitHub Education](https://education.github.com/) 申请 Student Developer Pack，里面有 Copilot、域名、云资源等。申请需要学校邮箱或学生证明，审核要几天，不影响你继续主线。

## 两步验证（2FA）：一定要开

GitHub 从 2023 年起对贡献代码的账号逐步要求 2FA。别等被要求了再开，那时候可能正急着推代码。设置路径：

**头像 → Settings → Password and authentication → Two-factor authentication**

手机推荐用 TOTP 应用（1Password、Bitwarden、Google Authenticator、Microsoft Authenticator 都行），比短信稳。扫二维码，输入 6 位验证码，然后 GitHub 会给你一组 **recovery codes**。这组码请离线存好：打印、存密码管理器、放加密笔记都行，**不要只存在同一个手机里**。手机丢了，recovery code 是唯一的后路。

如果你用 Mac，也可以选 Security Key / Passkey。注意：用了 Passkey 也建议保留 TOTP 作为后备，别把唯一因素绑在一台设备上。

## 个人资料：让第 14 章的仓库有归属

注册完先花三分钟做三件事：

1. **Settings → Public profile**：填 Name（可以是中文）、Bio（一句话说明你在做什么）、头像。第 14 章把 `my-site` 推上去后，别人点进仓库能看到作者信息。
2. **Settings → Emails**：确认邮箱已验证；勾选 “Keep my email addresses private”。这样提交记录里可以用 `ID+用户名@users.noreply.github.com` 这个隐私邮箱，避免把真实邮箱暴露在公开提交里。第 05 章配置 `user.email` 会用到它。
3. **Settings → Notifications**：学习阶段可以把 “Participating, @mentions and assigned” 设为邮件提醒，其余关掉，否则你会被一堆开源仓库的通知淹没。

顺便认一下右上角头像菜单：Your profile、Your repositories、Your stars、Settings、Sign out。以后找设置不用满页面翻。

## 账号和本机 Git 的关系

这里有一个容易混淆的点：GitHub 账号管的是**网络上的身份**；本机 Git 提交时的 `user.name` 和 `user.email` 是**提交记录上的署名**。两者不会自动绑定。如果本机邮箱写错了，GitHub 上会出现一个没有头像的“幽灵提交”，不算到你的贡献里。第 05 章会专门配这两个值。

另外，Git 推送到 GitHub 时用的是 SSH 密钥或 HTTPS token，不是账号密码。第 04 章配 SSH，第 14 章第一次 push 时会真正验证这条链路。

## 新手最容易翻车的地方

- **用户名随手起，三个月后想改**：改用户名后旧仓库地址会跳转，但别人克隆的本地 remote 不会自动更新，得手动 `git remote set-url`。
- **开了 2FA 没存 recovery code**：换手机或丢手机时只能等 GitHub 客服，体验很差。
- **用真实邮箱提交公开项目**：垃圾邮件会找上门，用 GitHub 提供的 noreply 邮箱更省事。
- **在公共电脑上勾了 “Remember me”**：用完记得在 Settings → Sessions 里撤销那个会话。
- **收到 “Please verify your email” 却点了陌生链接**：只从 GitHub 设置页重新发送，别点邮件里来路不明的按钮。

## 换手机、改名和恢复账号

**换手机**：如果开了 TOTP，先把旧手机的验证器迁移或重新绑定新设备，再删除旧设备。操作前确认 recovery codes 在手边，否则可能被锁在门外。GitHub 也支持多台设备同时绑定 TOTP，换机前可以先加一个新设备。

**改用户名**：Settings → Account → Change username。旧仓库地址会 301 跳转到新地址，但别人本地 clone 的 remote 不会自动更新，需要他们自己 `git remote set-url`。如果你在 README 或 CI 里硬编码了旧用户名，也要一起改。建议学习阶段就选好，不要频繁改。

**账号被锁**：先确认邮箱还能收信，用 “Forgot password” 重置；2FA 丢失用 recovery code 登录，登录后在 Settings → Password and authentication 重新生成。两者都没有时只能走 GitHub Support 的人工验证，耗时较长。

**想注销**：Settings → Account → Delete account。注销前先转移或删除仓库，确认没有还在用的 Actions Secrets 和 Pages 站点；GitHub 会要求确认用户名和邮箱。

## 企业账号和 SSO

如果公司用 GitHub Enterprise Cloud，你的账号可能属于某个组织，登录要走公司的 SSO。SSO 会话过期后 `git push` 会突然要求重新认证，这不是密钥坏了；重新在浏览器登录 SSO，必要时在 SSH key 页面点 “Configure SSO” 授权该组织。个人账号和公司账号建议分开，避免把公司代码放到个人名下，也避免离职后个人仓库受影响。

## 记住这两件事

1. 用户名是长期地址，选稳定的；邮箱验证和 2FA 注册当天就做完。
2. GitHub 账号和本机 `user.name` / `user.email` 是两套身份，后者第 05 章单独配。

## 下一章

[第 04 章：生成 SSH 密钥，让 push 不用输密码 →](04-ssh-keys.md)

**配套练习**：[练习 1：创建你的第一个仓库](../exercises/exercise-1-create-repo.md)（账号有了就可以先建一个空练习仓库熟悉界面，主线仓库第 14 章再建。）

# 阶段导读：注册账号与账号安全

> **层次**：工具参考（查阅） · 阶段导读，不按主线顺序读
>
> **怎么读**：把这一页当注册后的检查表；操作细节在 [第 03 章](03-signup-github.md) 和 [第 04 章](04-ssh-keys.md)。

账号这一步最容易被“注册完就跑”坑到：邮箱没验证、2FA 没开、用户名随手起、提交邮箱用的是真实邮箱。这些问题不会立刻报错，但会在第一次 push、找回密码或贡献记录里集中爆发。

## 注册后 10 分钟检查表

- [ ] 邮箱已验证（Settings → Emails 显示 Verified）。
- [ ] 用户名稳定、好记，不含隐私信息。
- [ ] 2FA 已开（TOTP 或 Passkey），recovery codes 已离线保存。
- [ ] 头像和 Bio 填好，仓库作者信息不至于空白。
- [ ] 勾选 “Keep my email addresses private”，记住 `ID+用户名@users.noreply.github.com` 地址。
- [ ] 通知设置只保留 mentions/assigned，避免被开源仓库通知淹没。

## 账号和本机身份不是一回事

GitHub 账号是网络身份；提交上的 `user.name` / `user.email` 是本机 Git 写的署名。两者不会自动关联。用错邮箱会出现“没有头像的提交”，也不计入贡献图。修法在 [第 05 章](05-git-config.md)。

## 安全底线

- 不在聊天、Issue、截图里出现 token 或私钥。
- 公共电脑登录后到 Settings → Sessions 撤销会话。
- SSH 私钥留在 `~/.ssh`，公钥才贴到 GitHub。细节见 [第 04 章](04-ssh-keys.md)。
- 更完整的安全设置（Secret Scanning、PAT 权限）在 [第 28 章](28-security-permissions.md)。

---

<!-- stage-nav -->
**上一篇**：[阶段导读：安装 Git 与初始配置](00-git-installation-guide.md) · **下一篇**：[阶段导读：Git 基础命令地图](00-git-basics-guide.md) · [返回主线目录](../README.md)

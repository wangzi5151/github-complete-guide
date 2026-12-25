# 阶段导读：安装 Git 与初始配置

> **层次**：工具参考（查阅） · 阶段导读，不按主线顺序读
>
> **怎么读**：这一页只做“检查清单 + 指路”，具体步骤在对应的主线章节，不在这里重复。

这一页对应主线的第 02–05 章。装 Git 这件事容易被写得很长，其实只有四步：装好、验证、配身份、连上 GitHub。下面的清单可以用来查漏，每一步的详细操作和报错处理点进章节看。

## 四步检查清单

- [ ] **装 Git**：`git --version` 有输出，版本 2.30 以上。系统差异和 PATH 问题见 [第 02 章](02-install-git.md)。
- [ ] **注册账号**：邮箱已验证，2FA 已开并保存恢复码。见 [第 03 章](03-signup-github.md)。
- [ ] **SSH 免密**：`ssh -T git@github.com` 显示 `Hi 用户名!`。密钥生成、agent、443 端口见 [第 04 章](04-ssh-keys.md)。
- [ ] **Git 身份**：`git config --global user.name` 和 `user.email` 正确，默认分支是 `main`。见 [第 05 章](05-git-config.md)。

## 常见卡点对照

| 现象 | 先看哪里 |
|---|---|
| `git: command not found` | [第 02 章](02-install-git.md) 的 PATH 和重开终端 |
| `Permission denied (publickey)` | [第 04 章](04-ssh-keys.md) 的排查顺序 |
| `Please tell me who you are` | [第 05 章](05-git-config.md) 的身份配置 |
| 中文文件名显示成 `\346\226\207` | [第 05 章](05-git-config.md) 的 `core.quotepath` |
| 每次 pull 多出奇怪合并提交 | [第 05 章](05-git-config.md) 的 `pull.ff only` |

## 和主线的关系

这一阶段不涉及写代码，但它是后面所有操作的底座。如果你从第 06 章开始读，先确认上面四项都打勾；否则第 14 章第一次 push 时还会回来补。

---

<!-- stage-nav -->
**下一篇**：[阶段导读：注册账号与账号安全](00-github-signup-guide.md) · [返回主线目录](../README.md)

---

<!-- nav-extra -->
**上一篇**：[第 05 章：Git 配置](05-git-config.md)

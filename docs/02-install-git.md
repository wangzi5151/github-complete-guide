# 把 Git 装到电脑上：三个系统，一次说清

> **层次**：核心主线（必读） · 第 02 章 / 30 · 项目：`my-site`
>
> **这一章解决**：在你的系统上装好 Git，确认终端真的能调用它。
>
> **接着上一章**：上一章认识了 GitHub。要在本地和它同步，先得有一个能跑 `git` 命令的环境。
>
> **上一篇**：[GitHub 是什么：你的项目最后要住的地方](01-what-is-github.md)

先别急着下载。打开终端，敲一句：

```bash
git --version
```

如果看到类似 `git version 2.47.1` 的输出，说明已经装好了，直接跳到本章后面的「装完以后检查什么」。如果提示 `command not found`（macOS/Linux）或者 `'git' 不是内部或外部命令`（Windows），再按下面的系统对应安装。注意，Git 2.23 才加入 `git switch` 和 `git restore`，主线会大量用这两个命令，所以版本最好在 2.30 以上，2.40 以上更省心。

## Windows

去 [git-scm.com/download/win](https://git-scm.com/download/win) 下载 64 位安装包。安装向导里有十几个选项，大部分保持默认即可，只有三处值得停一下：

1. **Adjusting your PATH environment**：选 “Git from the command line and also from 3rd-party software”，这样 PowerShell、VS Code 终端里都能用 `git`。
2. **Configuring the line ending conversions**：保持默认的 “Checkout Windows-style, commit Unix-style line endings”。Windows 的换行是 `CRLF`，仓库里通常存 `LF`，这个选项会自动转换。团队里如果统一了 `.gitattributes`，以团队为准。
3. **Choosing the default editor**：不会用 Vim 的话，选 “Use Visual Studio Code” 或者 Notepad++。否则哪天忘了写 `-m`，会掉进 Vim 里出不来——按 `Esc`，输入 `:q!` 回车可以逃出来。

装完以后，**关掉所有终端再重开**。Windows 上还要确认开始菜单里装了 “Git Bash”，后面有些示例命令在 Git Bash 里最稳（尤其是路径和引号）。

如果提示不是内部或外部命令，通常是安装时 PATH 没勾。可以重新运行安装程序，选择 “Git from the command line...” 修复；也可以手动把 `C:\Program Files\Git\cmd` 加进环境变量 PATH，再重开终端。

## macOS

最省事的是让系统装命令行工具：

```bash
xcode-select --install
```

会弹出一个安装窗口，装完就有 `git` 了。这个版本通常比最新版旧一点，但够用。想要新版本可以用 Homebrew：

```bash
brew install git
```

注意 Homebrew 装的 Git 在 `/opt/homebrew/bin/git`（Apple Silicon）或 `/usr/local/bin/git`（Intel），`git --version` 如果还指向 `/usr/bin/git`，检查一下 PATH 的顺序，或者用 `which -a git` 看看到底装了几个。

macOS 第一次运行 `git` 还可能弹出一句 “The git command requires the command line developer tools”，点安装即可。不要装一半取消，否则每次都会弹。

## Linux

按发行版选命令：

```bash
# Debian / Ubuntu
sudo apt update && sudo apt install git

# Fedora / RHEL 8+
sudo dnf install git

# Arch
sudo pacman -S git
```

老系统仓库里的 Git 可能低于 2.23，先跑 `git --version` 确认。如果太老，可以用发行版的较新仓库，或者从源码 / 官方 PPA 装，但学习阶段不必折腾，找一台版本新的机器或容器也行。

## 装完以后检查什么

依次跑这三条：

```bash
git --version
git help --all | head
git config --list --show-origin
```

第一条要能看到版本号；第二条能列出命令列表；第三条可能只显示系统级配置，这是正常的，用户级配置在第 05 章再写。再确认一下当前终端能找到 SSH：

```bash
ssh -V
```

输出类似 `OpenSSH_9.8p1, OpenSSL 3.2.2` 就行。第 04 章生成密钥要用它。

## 新手最容易翻车的地方

- **装完不重开终端**：PATH 要新开进程才生效。这是“明明装了却找不到命令”的头号原因。
- **在 PowerShell 里用 Git Bash 的语法**：比如 `export`、单引号路径、`rm -rf` 的行为都不一样。看教程时先确认示例是 bash 还是 PowerShell；主线默认用 bash 风格。
- **以为装 Git 就装了 GitHub Desktop**：Git 是命令行工具，GitHub Desktop 是另一个可选客户端。主线会用命令行，图形工具第 U 章再对比。
- **版本太老导致命令报 `unknown option`**：比如 `git switch` 报错，先看 `git --version` 是不是低于 2.23，别怀疑自己敲错。
- **Windows 的换行符把整份文件标成修改**：第一次提交前后如果看到整文件都变了，回头看 `.gitattributes` 和 `core.autocrlf`，第 07、08 章会处理。

## 升级、多版本和终端选择

Git 的版本不需要追最新，但太老会缺命令。升级方式跟着安装方式走：

```bash
# macOS + Homebrew
brew upgrade git

# Ubuntu（官方 PPA 更稳定地拿到新版）
sudo add-apt-repository ppa:git-core/ppa
sudo apt update && sudo apt install git

# Windows：重新下载安装包覆盖安装，或
winget upgrade --id Git.Git
```

机器上同时装了系统自带 Git 和 Homebrew Git 时，`which -a git` 能看到多个路径。决定用哪一个之前，先看 `git --version` 和 `which git` 是否一致；VS Code 里的终端可能读的是另一套 PATH，遇到“命令行正常、编辑器终端报错”时重点查这里。

终端建议：Windows 用 Git Bash 或 Windows Terminal + PowerShell（注意命令语法差异）；macOS 用系统 Terminal 或 iTerm2；Linux 用默认 shell 即可。主线命令都按 bash 风格写，PowerShell 下遇到引号、`&&`、环境变量写法不同时，切到 Git Bash 最省事。

## 装完做一次最小实验

不要等第 07 章才发现装错。找一个临时目录：

```bash
mkdir git-check && cd git-check
git init
echo hello > a.txt
git add a.txt
git commit -m "first commit"
git log --oneline
```

能看到一行提交记录，说明 init、add、commit、log 四个环节都通了。如果 `commit` 报 “Please tell me who you are”，说明还没做第 05 章的配置，不是安装失败。试完可以删掉这个临时目录，或留着当练手仓库。

## 公司电脑不能随便装软件

有些受管电脑禁止运行安装包。可以先问 IT 要已批准的 Git，或者用自带包管理器的渠道（如 `winget`、公司软件中心）。实在装不了，有两个替代：用 GitHub Codespaces（第 W2 章）在浏览器里得到一个带 Git 的环境；或者用便携版 Git 解压到用户目录，把 `cmd` 目录加进当前终端 PATH。不要把安装包塞进项目仓库，也不要在共享电脑上保存个人 SSH 私钥。

## 三分钟自测

- `git --version` 输出的版本低于 2.23，`git switch` 会报 unknown option，先升级。
- 装完没重开终端，PATH 还是旧的，这是“装了却找不到”的第一原因。
- Windows 上 PowerShell 的引号和 bash 不一样，主线示例默认 bash。
- `git config --list --show-origin` 里如果出现多行同名配置，靠路径判断优先级。
- 不需要装 GitHub Desktop 才能用 Git；命令行和图形客户端可以共存，但别同时改同一个仓库。

## 两个常见问题

**为什么 `git --version` 显示了版本，VS Code 里还是找不到？** 因为终端和编辑器的 PATH 不是同一份。在 VS Code 集成终端里运行 `which git`，如果为空，重启 VS Code 或检查设置里的 terminal 环境；Windows 上尤其常见。

**可以用系统自带的 Git 吗？** 可以，只要版本不低于 2.23。老系统自带的版本往往偏旧，装一个用户级的新版更省事，但要确认 `which git` 指向的是新的那个。

## 记住这两件事

1. 判断装没装只看 `git --version`；装完要重开终端。
2. 主线依赖 `git switch` / `git restore`，版本尽量 2.30 以上。

## 下一章

[第 03 章：注册 GitHub 账号，并把安全设置做对 →](03-signup-github.md)

**配套练习**：[练习 1：创建你的第一个仓库](../exercises/exercise-1-create-repo.md)（第 14 章动手；现在只需要确认 `git --version` 有输出。）

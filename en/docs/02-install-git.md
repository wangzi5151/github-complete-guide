# Installing Git: One Chapter for All Three Systems

> **Layer**: Core main line (required) · Chapter 02 / 30 · Project: `my-site`
>
> **What this solves**: Get Git installed and confirm that your terminal can actually run it.
>
> **Continues from**: The previous chapter introduced GitHub. To sync with it, you first need a working `git` command locally.
>
> **Previous**: [What GitHub Is: Where Your Project Will Live](01-what-is-github.md)

Do not download anything yet. Open a terminal and run:

```bash
git --version
```

If you see something like `git version 2.47.1`, Git is already installed — skip ahead to "What to check after installing". If you get `command not found` (macOS/Linux) or `'git' is not recognized` (Windows), follow the section for your system. Note that `git switch` and `git restore` arrived in Git 2.23, and the main line leans on them, so use 2.30 or newer if you can; 2.40+ is even better.

## Windows

Download the 64-bit installer from [git-scm.com/download/win](https://git-scm.com/download/win). The wizard has a dozen screens; defaults are fine except three places worth pausing on:

1. **Adjusting your PATH environment**: choose "Git from the command line and also from 3rd-party software" so PowerShell and VS Code terminals can find `git`.
2. **Configuring the line ending conversions**: keep the default, "Checkout Windows-style, commit Unix-style line endings". Windows uses `CRLF`, repositories usually store `LF`, and this setting converts between them. If a team has a `.gitattributes`, follow that instead.
3. **Choosing the default editor**: if you do not know Vim, pick VS Code or Notepad++. Otherwise the first time you forget `-m`, you land in Vim and cannot leave — press `Esc`, type `:q!`, and hit Enter.

After installation, **close every terminal and open a new one**. Also check that "Git Bash" appears in the Start menu; some examples, especially paths and quoting, are smoother there.

If Windows still cannot find `git`, PATH was probably left unchecked. Re-run the installer and choose "Git from the command line...", or add `C:\Program Files\Git\cmd` to PATH manually and restart the terminal.

## macOS

The simplest route is the command line tools:

```bash
xcode-select --install
```

A window pops up; when it finishes you have `git`. That version lags a little behind upstream but works fine. For the newest version use Homebrew:

```bash
brew install git
```

Homebrew installs to `/opt/homebrew/bin/git` on Apple Silicon or `/usr/local/bin/git` on Intel. If `git --version` still points at `/usr/bin/git`, check PATH order with `which -a git`.

The first `git` invocation on macOS may also show "The git command requires the command line developer tools". Click install and let it finish; cancelling halfway makes the prompt return every time.

## Linux

Pick your distribution's command:

```bash
# Debian / Ubuntu
sudo apt update && sudo apt install git

# Fedora / RHEL 8+
sudo dnf install git

# Arch
sudo pacman -S git
```

Older distributions sometimes ship Git below 2.23. Run `git --version`. If it is too old, enable a newer package source, build from source, or use a newer machine/container; there is no need to fight it while learning.

## What to check after installing

Run these three commands:

```bash
git --version
git help --all | head
git config --list --show-origin
```

The first prints a version, the second lists commands, and the third may show only system-level settings. That is normal; user-level configuration comes in Chapter 05. Also check SSH:

```bash
ssh -V
```

Something like `OpenSSH_9.8p1, OpenSSL 3.2.2` is fine. Chapter 04 needs it to generate a key.

## Where beginners get burned

- **Not reopening the terminal**: PATH changes only apply to new processes. This is the number one cause of "I installed it but the command is missing".
- **Mixing PowerShell and Git Bash syntax**: `export`, single-quoted paths, and even `rm -rf` behave differently. Check which shell a tutorial assumes; the main line uses bash-style commands.
- **Thinking Git includes GitHub Desktop**: Git is the command line tool; GitHub Desktop is an optional GUI. We use the CLI here; Chapter U compares GUI clients.
- **An old version throwing `unknown option`**: if `git switch` fails, check `git --version` before doubting your typing. Below 2.23 it does not exist.
- **Line endings marking every line as changed**: if the first commit shows the whole file modified, look at `.gitattributes` and `core.autocrlf`. Chapters 07 and 08 deal with it.

## Upgrades, multiple versions, and terminal choice

Git does not need to be newest, but old versions miss commands. Upgrade the way you installed:

```bash
# macOS + Homebrew
brew upgrade git

# Ubuntu (official PPA for newer releases)
sudo add-apt-repository ppa:git-core/ppa
sudo apt update && sudo apt install git

# Windows: re-run the installer, or
winget upgrade --id Git.Git
```

If both system Git and Homebrew Git exist, `which -a git` lists them. Check `git --version` and `which git` agree; the VS Code terminal may read a different PATH, which explains "works in my shell, fails in the editor terminal".

Terminals: on Windows use Git Bash or Windows Terminal with PowerShell (watch syntax differences); macOS uses Terminal or iTerm2; Linux uses the default shell. Commands here are bash-style. When PowerShell quoting, `&&`, or env-var syntax diverges, switching to Git Bash is quickest.

## A smallest post-install experiment

Do not wait until Chapter 07 to discover a broken install. Use a temp folder:

```bash
mkdir git-check && cd git-check
git init
echo hello > a.txt
git add a.txt
git commit -m "first commit"
git log --oneline
```

One commit line means init, add, commit, and log all work. If commit says "Please tell me who you are", Chapter 05 is unfinished — not an install failure. Delete the temp folder or keep it for practice.

## When a managed computer blocks installers

Some managed machines forbid running installers. Ask IT for an approved Git or use a package channel (winget, company software center). If installation is truly blocked, two alternatives: GitHub Codespaces (W2) gives you a browser environment with Git; or a portable Git extracted into your home directory with its `cmd` folder added to the current terminal PATH. Never put the installer in the project repo, and do not store personal SSH private keys on shared computers.

## Three-minute self-check

- Below Git 2.23, `git switch` reports unknown option; upgrade first.
- If the terminal was not reopened after install, PATH is stale — the top cause of "installed but not found".
- PowerShell quoting differs from bash; examples here assume bash.
- Multiple values for one key in `git config --list --show-origin` are resolved by layer order.
- GitHub Desktop is not required; CLI and GUI can coexist, but do not edit one repo from both at once.

## Two common questions

**Why does `git --version` work but VS Code cannot find git?** Terminal and editor PATH differ. Run `which git` inside the VS Code terminal; if empty, restart VS Code or check terminal environment settings. Common on Windows.

**Can I use the system Git?** Yes, if it is 2.23 or newer. Old distributions ship old versions; a user-level newer install is easier, but confirm `which git` points at it.

## Two things to remember

1. `git --version` is the only proof Git is installed; reopen the terminal after installing.
2. The main line relies on `git switch` / `git restore`; use Git 2.30+.

## Next chapter

[Chapter 03: Create a GitHub account and set up security properly →](03-signup-github.md)

**Exercise**: [Exercise 1: Create your first repository](../exercises/exercise-1-create-repo.md) (Do it in Chapter 14; for now just confirm `git --version` prints something.)

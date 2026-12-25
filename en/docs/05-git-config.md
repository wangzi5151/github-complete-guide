# Git Configuration: Tell Git Who You Are, Then Patch the Usual Traps

> **Layer**: Core main line (required) · Chapter 05 / 30 · Project: `my-site`
>
> **What this solves**: Set your commit identity, default branch name, editor, and a few options that remove daily friction.
>
> **Continues from**: SSH lets this computer reach GitHub. Now configure local Git so the next commit does not fail with "Please tell me who you are".
>
> **Previous**: [Setting Up SSH: Stop Typing a Password on Every `git push`](04-ssh-keys.md)

The first commit on a fresh machine usually prints this:

```
Author identity unknown

*** Please tell me who you are.

Run

  git config --global user.email "you@example.com"
  git config --global user.name "Your Name"

to set your account's default identity.
```

Git does not care whether you have a GitHub account. It cares whose name goes into each commit. Set these once and move on.

## Three configuration levels

Git reads config from three places, later ones overriding earlier ones:

| Level | Location | Scope | Command |
|---|---|---|---|
| system | `/etc/gitconfig` | every user on the machine | `git config --system` |
| global | `~/.gitconfig` | every repo for this user | `git config --global` |
| local | `.git/config` in a repo | that repo only | `git config --local` |

For daily use, global is enough. If one repo needs a work email, override it with `--local`. To see where a value comes from:

```bash
git config --list --show-origin
```

## The four required values

```bash
# Name written into commits. Your GitHub handle or real name is fine.
git config --global user.name "wangzi5151"

# GitHub noreply address so your real email stays private.
git config --global user.email "12345678+wangzi5151@users.noreply.github.com"

# New repos start on main, not master.
git config --global init.defaultBranch main

# Default editor. Do not leave it as vim unless you actually use vim.
git config --global core.editor "code --wait"
```

The number in the noreply address appears under GitHub **Settings → Emails** as `12345678+username@users.noreply.github.com`. If "Keep my email addresses private" is enabled, commits must use this address; a different email produces an unattributed commit that does not count in your contribution graph.

`code --wait` opens VS Code and waits until the window closes. Vim users use `vim`; nano users use `nano`. On Windows, if `code` is not on PATH, use the full path or `"C:\\Program Files\\Microsoft VS Code\\bin\\code.cmd" --wait`.

## Strongly recommended extras

```bash
# Do not escape Chinese filenames as \346\226\207
git config --global core.quotepath false

# Pull only fast-forwards; stop instead of inventing a merge commit
git config --global pull.ff only

# Delete remote-tracking branches that no longer exist on the remote
git config --global fetch.prune true

# Readable status and branch output
git config --global color.ui auto
```

`pull.ff only` is the one I recommend most. When local and remote have diverged, `git pull` fails loudly instead of quietly creating a merge commit. The classic beginner accident is "I pulled and now there is a weird merge in my history". After the error, run `git log --graph --all`, decide between `pull --rebase` and a real merge, and proceed deliberately.

If you need a proxy in mainland China, scope it to GitHub only:

```bash
# Replace the port with your local proxy port
git config --global http.https://github.com.proxy http://127.0.0.1:7890
```

Remove it with `git config --global --unset http.https://github.com.proxy`. The proxy applies to HTTPS, not SSH; Chapter 04 covered SSH over 443.

## Line endings: the classic Windows trap

Windows uses `CRLF`; macOS and Linux use `LF`. Git's behavior depends on the installer choice. The repository should carry a `.gitattributes`:

```
* text=auto
*.md text eol=lf
*.sh text eol=lf
```

Then run `git add --renormalize .` once. If a one-line change turns into a whole-file red/green diff, line endings changed, not code. On Windows:

```bash
git config --global core.autocrlf true
```

macOS/Linux use `input`. When `.gitattributes` exists, it wins.

## Aliases: fewer keystrokes, not fewer brain cells

```bash
git config --global alias.st status
git config --global alias.lg "log --oneline --graph --decorate --all"
git config --global alias.last "log -1 --stat"
```

Now `git st` is `git status` and `git lg` shows the graph. Aliases are personal; do not assume teammates configured yours in shared scripts. More examples in [B-git-aliases.md](B-git-aliases.md).

## Verify

```bash
git config --global --list
```

You should see `user.name`, `user.email`, `init.defaultBranch`. Check nothing older is shadowing them:

```bash
git config --show-origin --get-all user.email
```

More than one line means you need to look at the paths; local overrides global.

## Where beginners get burned

- **Wrong email**: commits have no avatar and do not count. Changing config affects future commits only; rewriting old history needs rebase/filtering, usually unnecessary while learning.
- **Setting values with `--local` in one repo**: another folder does not see them. Use `--global` for defaults.
- **Conflicting `pull.rebase` and `pull.ff` settings**: keep it simple with `pull.ff only` and run `git pull --rebase` explicitly when you want it.
- **An alias shadowing a command you need**: troubleshooting gets confusing.
- **`core.editor` without `--wait`**: Git thinks the editor exited immediately and you get an empty message. Add `--wait`.

## Per-repo overrides and conditional config

Global config is the default; one repo can override it, for example a work email:

```bash
cd ~/work/company-repo
git config --local user.email "you@company.com"
git config --local user.name "Your Name"
git config --show-origin --get user.email
# .git/config  you@company.com
```

`includeIf` switches automatically by directory:

```ini
# ~/.gitconfig
[includeIf "gitdir:~/work/"]
  path = ~/.gitconfig-work
```

Put the work identity in `~/.gitconfig-work`. Any repo under `~/work/` uses it; leaving the folder restores personal settings. The trailing `/` matters.

Another common issue: a cloned repo's `git remote -v` points at HTTPS instead of SSH, so pushes ask for a token. Fix uniformly:

```bash
git remote set-url origin git@github.com:USERNAME/repo.git
```

For template-generated repos, check `.git/config` for leftover remotes. More config is not better; get identity, default branch, editor, and line endings right first, then add by pain point.

## Backing up and migrating config

When changing computers, the files worth carrying are `~/.gitconfig` and `~/.ssh/config` (not the private key). `git config --global --list` gives a quick audit. Do not put tokens or passwords in `.gitconfig`; proxy addresses are fine, but not proxy URLs containing credentials. When config misbehaves, `git config --show-origin --list` finds the layer, faster than reinstalling.

## Three-minute self-check

- "Please tell me who you are" means `user.name` / `user.email` are missing.
- Public repos should use the noreply email so the real address stays out of history.
- New repos defaulting to master means `init.defaultBranch` is wrong.
- An editor without `--wait` produces empty commit messages.
- Repo config overrides global; `git config --show-origin --get KEY` shows which layer wins.

## Two common questions

**Why does my commit not match my GitHub avatar?** Commits use local `user.email`, not your login. Use the noreply address verified on GitHub and commits count toward your profile. Old commits need rebase to fix; usually unnecessary while learning.

**I changed global config but one repo still uses the old value?** Repo `.git/config` overrides global. `git config --show-origin --get user.email` shows the source; remove the local value with `git config --local --unset user.email`.

## Two things to remember

1. Set `user.name`, `user.email`, and `init.defaultBranch main` first; without them commits fail or get the wrong author.
2. `core.quotepath false` and `pull.ff only` prevent two common classes of confusion.

## Next chapter

[Chapter 06: What Git actually stores and why it is fast →](06-how-git-works.md)

**Exercise**: [Exercise 1: Create your first repository](../exercises/exercise-1-create-repo.md) (Chapter 14 reuses this identity; for now verify with `git config --global --list`.)

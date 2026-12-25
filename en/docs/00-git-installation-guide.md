# Stage Guide: Installing Git and Initial Setup

> **Layer**: Reference (lookup) · stage overview, not part of the numbered main line
>
> **How to read**: this page is a checklist and signpost; detailed steps live in the main-line chapters, not repeated here.

This page covers Chapters 02–05. Installing Git is usually four steps: install, verify, set identity, connect to GitHub. Use the checklist to find gaps; click the chapters for commands and error handling.

## Four-step checklist

- [ ] **Install Git**: `git --version` prints a version, ideally 2.30+. System differences and PATH issues: [Chapter 02](02-install-git.md).
- [ ] **Create account**: email verified, 2FA enabled, recovery codes saved. [Chapter 03](03-signup-github.md).
- [ ] **SSH passwordless access**: `ssh -T git@github.com` prints `Hi username!`. Keys, agent, port 443: [Chapter 04](04-ssh-keys.md).
- [ ] **Git identity**: `git config --global user.name` and `user.email` correct, default branch `main`. [Chapter 05](05-git-config.md).

## Common blockers

| Symptom | Where to look |
|---|---|
| `git: command not found` | [Chapter 02](02-install-git.md): PATH and reopen terminal |
| `Permission denied (publickey)` | [Chapter 04](04-ssh-keys.md): troubleshooting order |
| `Please tell me who you are` | [Chapter 05](05-git-config.md): identity config |
| Chinese filenames shown as `\346\226\207` | [Chapter 05](05-git-config.md): `core.quotepath` |
| Unexpected merge commits on pull | [Chapter 05](05-git-config.md): `pull.ff only` |

## Relation to the main line

No code is written here, but this is the foundation for everything later. Starting at Chapter 06? Confirm all four boxes first, or you will be back during the first push in Chapter 14.

---

<!-- stage-nav -->
**Next**: [Stage Guide: Accounts and Account Security](00-github-signup-guide.md) · [Back to main README](../README.md)

---

<!-- nav-extra -->
**Previous**: [Chapter 05: Git Configuration](05-git-config.md)

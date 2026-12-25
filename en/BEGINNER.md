# 🎯 GitHub Beginner Learning Path

> This path maps one-to-one to the 00–29 core main line: five levels, 30 chapters, all on the same `my-site` project. Finish it in order and you can run a full collaboration from first commit to release.

---

## Three layers first

| Layer | Content | When to read |
|---|---|---|
| **Core main line (required)** | Chapters 00–29 | Start at Level 1 and go in order |
| **Reference (lookup)** | Letter series A–V and Z, plus 00-* stage guides | Look things up when stuck; not part of the sequence |
| **Advanced branch (optional)** | W, X, and Y series | Pick by direction after the main line |

Every chapter opens with the problem it solves and its relation to the previous chapter, and ends with the next chapter and a matching exercise. To see where you are, read the level tables below.

---

## Route overview

```
Level 1 ──→ Level 2 ──→ Level 3 ──→ Level 4 ──→ Level 5 ──→ Capstone
Ch 00–05      Ch 06–13      Ch 14–18      Ch 19–25      Ch 26–29      RepoPulse
Setup         Local Git     GitHub work   Automation    Maintenance
1–2 days      3–5 days      1 week        1–2 weeks     ongoing
```

---

## Level 1: Setup and account (Chapters 00–05)

**Goal**: understand version control, install Git, sign up for GitHub, configure SSH and commit identity.

| Ch | Title | What it solves |
|---|---|---|
| 00 | [What version control actually solves](docs/00-what-is-version-control.md) | Git vs. GitHub, the `my-site` project |
| 01 | [What GitHub is](docs/01-what-is-github.md) | repos, Issues, PRs, Actions, Pages and where they appear |
| 02 | [Installing Git](docs/02-install-git.md) | three systems, PATH, version check |
| 03 | [Creating an account](docs/03-signup-github.md) | username, email verification, 2FA, private email |
| 04 | [SSH keys](docs/04-ssh-keys.md) | generate, upload, verify `Hi username!`, port 443 |
| 05 | [Git configuration](docs/05-git-config.md) | identity, default branch, editor, `pull.ff only`, Chinese filenames |

**Done when**

- [ ] You can explain Git (local) vs. GitHub (remote collaboration).
- [ ] `git --version` prints a version; `ssh -T git@github.com` succeeds.
- [ ] `git config --global --list` shows correct `user.name`, `user.email`, `init.defaultBranch=main`.
- [ ] GitHub 2FA is on and recovery codes are stored offline.

**Look up when stuck**: [Stage Guide: installing Git](docs/00-git-installation-guide.md), [Stage Guide: accounts](docs/00-github-signup-guide.md), [C FAQ](docs/C-faq.md).

---

## Level 2: Local Git basics (Chapters 06–13)

**Goal**: independently commit, inspect history, branch, merge, resolve a conflict, and undo inside `my-site`.

| Ch | Title | What it solves |
|---|---|---|
| 06 | [How Git works](docs/06-how-git-works.md) | working tree/index/repo, commit/tree/blob |
| 07 | [Init and clone](docs/07-init-clone.md) | `git init` for `my-site`; how `git clone` differs |
| 08 | [Stage and commit](docs/08-add-commit.md) | add/commit, messages, `.gitignore`, no secrets |
| 09 | [History and diffs](docs/09-log-diff.md) | `log`, `diff`, `show`, `blame`, `bisect` |
| 10 | [Branching](docs/10-branching.md) | `feature/dark-mode`, switch, list, delete |
| 11 | [Merge and rebase](docs/11-merge-rebase.md) | fast-forward, three-way merge, merge vs. rebase |
| 12 | [Resolving conflicts](docs/12-resolve-conflicts.md) | markers, both intents, `merge --abort` |
| 13 | [Undo](docs/13-undo.md) | `restore`, `reset`, `revert`, `reflog`, `stash` |

**Done when**

- [ ] You can explain the three areas in `git status` and `diff` vs. `--staged`.
- [ ] You can commit on a branch, merge into `main`, and delete the branch.
- [ ] On conflicts you check `git status`, keep both intents, then commit.
- [ ] Unpushed uses `reset`; pushed uses `revert`; `--hard` is checked first.

**Look up when stuck**: [Stage Guide: Git command map](docs/00-git-basics-guide.md), [A commands](docs/A-common-commands.md), [M troubleshooting](docs/M-troubleshooting.md).

**Exercises**: 2, 4, 9, 10.

---

## Level 3: GitHub collaboration (Chapters 14–18)

**Goal**: push `my-site` to GitHub, record a problem in an Issue, and complete a real PR with review.

| Ch | Title | What it solves |
|---|---|---|
| 14 | [Create and manage repos](docs/14-create-repo.md) | empty repo, remote, first push |
| 15 | [README and docs](docs/15-readme-docs.md) | 30-second README, LICENSE, splitting into docs |
| 16 | [Issues](docs/16-issues.md) | reproducible bug report, labels, `Closes #N` |
| 17 | [Pull Requests](docs/17-pull-requests.md) | branch → push → PR → review → merge → cleanup |
| 18 | [Code Review](docs/18-code-review.md) | what to read, how to comment, approve vs. request changes |

**Done when**

- [ ] `my-site` is on GitHub and main matches local.
- [ ] You opened an Issue with repro steps and linked it with `Closes #N`.
- [ ] You merged a PR, deleted the branch, and synced main.
- [ ] You reviewed a PR with comments that include reason and fix.

**Look up when stuck**: [Stage Guide: GitHub feature map](docs/00-github-features-guide.md), [Stage Guide: collaboration map](docs/00-team-collaboration-guide.md).

**Exercises**: 1, 3, 24.

---

## Level 4: Automation and release (Chapters 19–25)

**Goal**: let a machine check `my-site`, publish with Pages, manage on a board, and release v1.0.0 by workflow.

| Ch | Title | What it solves |
|---|---|---|
| 19 | [GitHub Actions](docs/19-github-actions.md) | workflow structure, link check, permissions, YAML errors |
| 20 | [GitHub Pages](docs/20-github-pages.md) | two deploy modes, project-site path, 404 checklist |
| 21 | [GitHub Projects](docs/21-github-projects.md) | fields, repo link, auto status, Milestone vs. Project |
| 22 | [Fork and contribute](docs/22-fork-contribute.md) | fork/upstream, sync, PR from fork, CLA/DCO |
| 23 | [Team collaboration](docs/23-team-collaboration.md) | roles, branch protection, CODEOWNERS, templates |
| 24 | [Git workflows](docs/24-git-workflow.md) | GitHub/Git Flow/GitLab Flow/trunk-based |
| 25 | [Tags and releases](docs/25-tags-releases.md) | annotated tags, Releases, automation, immovable tags |

**Done when**

- [ ] Link checks run on every push/PR and block merging when red.
- [ ] `my-site` has a reachable Pages URL with relative asset paths.
- [ ] Issues move through Todo/In Progress/Done on a board.
- [ ] You tagged `v1.0.0` and published Release notes.
- [ ] You can justify GitHub Flow over Git Flow for this project.

**Look up when stuck**: [Stage Guide: security and automation](docs/00-security-devops-guide.md), [W9 Actions advanced](docs/W9-actions-advanced.md), [W26 team conventions](docs/W26-team-collaboration.md).

**Exercises**: 5, 6, 7, 15, 20, 35, 36, 38.

---

## Level 5: Maintenance and extension (Chapters 26–29)

**Goal**: move daily operations into the terminal, handle large files, set a security baseline, and integrate via API/Webhooks.

| Ch | Title | What it solves |
|---|---|---|
| 26 | [GitHub CLI](docs/26-github-cli.md) | `gh auth login`, PR/Issue/Actions/Release commands |
| 27 | [Git LFS](docs/27-git-lfs.md) | large-file errors, track, migrate, quotas, alternatives |
| 28 | [Security and permissions](docs/28-security-permissions.md) | 2FA, tokens, Secret Scanning, Actions perms, leak response |
| 29 | [APIs and Webhooks](docs/29-api-webhooks.md) | REST/GraphQL, rate limits, signature, idempotency |

**Done when**

- [ ] You can checkout a PR, read CI logs, and create a Release with `gh`.
- [ ] You know why files over 100 MB fail to push and how to handle them.
- [ ] Secret scanning/push protection is on; Actions permissions are minimal.
- [ ] You can list issues with `gh api`; Webhooks verify signatures, respond fast, and are idempotent.

**Look up when stuck**: [Stage Guide: advanced branches](docs/00-advanced-features-guide.md), [O security best practices](docs/O-security-best-practices.md), [P API guide](docs/P-github-api.md).

**Exercises**: 11, 14, 27, 28, 29, 33.

---

## Capstone

After the main line, test yourself with [Capstone: RepoPulse](docs/Y2-open-source-capstone.md) and [Exercise 39](exercises/exercise-39-open-source-capstone.md): from Issue to PR, CI, security, docs, and Release — ship one maintainable project.

---

## Pick your starting point

| Your situation | Start at |
|---|---|
| Never used Git/GitHub | Level 1, Chapter 00 |
| Know `add`/`commit`, never pushed a PR | Level 3, Chapter 14 (skim Chapters 06–13 checks) |
| Used PRs, never configured Actions/Pages | Level 4, Chapter 19 |
| Daily operations fine, need security and automation | Level 5, Chapter 26, or jump into W/X branches |

Do not re-read everything to "complete" it. Read the two opening lines and the two closing takeaways; if you can answer them, move on.

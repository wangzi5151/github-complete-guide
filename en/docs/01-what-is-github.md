# What GitHub Is: Where Your Project Will Live

> **Layer**: Core main line (required) · Chapter 01 / 30 · Project: `my-site`
>
> **What this solves**: What the GitHub nouns mean, and which features `my-site` will use.
>
> **Continues from**: The previous chapter explained Git as local history. Now we put that history somewhere other people can reach — GitHub.
>
> **Previous**: [From a Pile of "Final" Files: What Version Control Actually Solves](00-what-is-version-control.md)

Open [github.com](https://github.com) and the first things you see are a search box and a wall of other people's repositories. Ignore the "world's largest code hosting platform" marketing for a minute. Think of GitHub as three products stacked together:

1. A place to host Git repositories, with the full commit history intact.
2. Collaboration tools built around code: Issues, Pull Requests, code review.
3. An automation platform: Actions runs tests and deployments, Pages serves static sites.

Microsoft bought GitHub in 2018. It is free for individual developers: unlimited public repositories, private repositories at no cost, and a monthly allowance of Actions minutes for private repos. Public repos get generous Actions usage. For learning, the free plan is plenty. You do not need to study Pro, Team, and Enterprise until you actually work with a team.

## What is inside a repository

A repository (repo) is the basic unit on GitHub. `my-site` will live at:

```
https://github.com/YOUR_USERNAME/my-site
```

The top of the page shows the file list, then the README. The sidebar has About, Releases, Packages, and so on. Above the files are tabs:

- **Code**: files, commit history, branch selector.
- **Issues**: tasks, bugs, discussions. Every issue gets a number such as `#1`.
- **Pull requests**: a request to merge one branch into another, abbreviated PR.
- **Actions**: workflow runs, successful or failed.
- **Projects**: boards that connect issues and PRs.
- **Wiki / Discussions**: documentation and forum-style threads, optional per project.
- **Settings**: permissions, branch protection, Pages, Secrets.

These tabs are not decoration. Chapters 14–29 use them one by one: `my-site` shows up under Code, an Issue records a bug, a PR fixes it, Actions checks the fix, Pages publishes the site, and Releases marks `v1.0.0`.

## Issues and Pull Requests: two building blocks

Git alone can handle code. What gets messy with several people is "who is changing what" and "should this change enter the main line". GitHub answers those with two building blocks.

An **Issue** records *what needs to be done*. It can be a bug ("on mobile, the navigation covers the article text") or a feature ("add dark mode"). Issues have numbers, labels, assignees, and can be closed. If a commit message or PR says `Closes #1`, merging the PR closes the issue automatically.

A **Pull Request** says *I have made the change; please look before merging*. It lays out the diff between two branches, lets reviewers comment line by line, runs automated checks through Actions, and merges only when everyone is satisfied. Chapter 17 walks through a PR end to end, from creating the branch to deleting it after merge.

The order matters: first an Issue describes the problem, then a PR solves it. Many teams require every PR to link an Issue so that six months later you can still see *why* a line changed.

## GitHub is more than code hosting

A quick map of the other pieces — skim now, dig in when you need them:

| Feature | What it does | Where it appears in the main line |
|---|---|---|
| GitHub Pages | Publishes static files from a repo as a website | Chapter 20 publishes `my-site` |
| GitHub Actions | Runs commands when you push, open a PR, etc. | Chapter 19 adds a link check |
| GitHub Projects | Board-style planning linked to issues | Chapter 21 plans v1.0 |
| GitHub CLI | The `gh` command for terminal workflows | Chapter 26 |
| GitHub Copilot | AI completion and chat inside your editor | Reference H / W7 / X1 |
| GitHub Discussions | Long-form forum-style threads | Reference I |
| GitHub Packages | Hosts npm, Docker, and other packages | Reference J |

One detail many people miss: your GitHub profile is also a repository. If a repo is named exactly like your username (for example `wangzi5151/wangzi5151`), its `README.md` appears at the top of your profile page. After `my-site` is done, you can create a profile README and link to it.

## Access from mainland China

If `github.com` is slow, `git clone` hangs, or images do not load, that is a network issue, not a broken account or repository. Separate the three layers: the website, SSH connections, and HTTPS clones. Website access may need a different network or proxy; Git can use a proxy only for `github.com`; SSH can run over port 443. The details live in [Q: China acceleration guide](Q-china-acceleration.md) and [Q2: direct access](Q2-china-direct-access.md). We keep them out of the main line so it stays focused.

## Where beginners get burned

- **Using GitHub as a cloud drive**: dragging a zip into the web UI without a commit message. Two months later nobody can tell what changed. Commit locally, then push.
- **Assuming a private repo is safe for secrets**: private means not public, not encrypted from mistakes. API keys and ID photos still do not belong in Git. Chapter 28 covers `.gitignore` and secret scanning.
- **Editing `main` directly on the website**: fine for a quick typo while learning, unusual on a team. Chapters 17 and 23 explain why.
- **Skipping two-factor authentication**: enable 2FA early. Chapter 03 walks through it.

## Public, private, and forks

When creating a repo, choose visibility. **Public** means anyone can read, clone, open Issues and PRs; **Private** means only you and invited people. Learning projects should be public so Pages, Actions, and contribution history work; company projects follow compliance requirements.

Without write access, others **Fork** the repo to their account, change it there, and open a PR upstream (Chapter 22). A fork is not copy-paste: it keeps history and the upstream relationship, with fixed commands to sync.

**Star** bookmarks a repo; **Watch** subscribes to notifications. Do not watch dozens of large repos early or your inbox drowns. **Issues** and **Pull requests** are work areas, not forums; open-ended "how should this feature work" belongs in Discussions.

## Two things to remember

1. GitHub = Git hosting + Issue/PR collaboration + Actions/Pages automation.
2. The `my-site` main line uses Code, Issues, Pull requests, Actions, Projects, and Releases in that order.

## Next chapter

[Chapter 02: Installing Git on your computer →](02-install-git.md)

**Exercise**: [Exercise 1: Create your first repository](../exercises/exercise-1-create-repo.md) (After signing up, skim the task; do it properly in Chapter 14.)

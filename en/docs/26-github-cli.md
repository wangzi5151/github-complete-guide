# GitHub CLI (`gh`): Bring Web Operations Back to the Terminal

> **Layer**: Core main line (required) · Chapter 26 / 30 · Project: `my-site`
>
> **What this solves**: Install and log in to `gh`, then list Issues, check out PRs, read CI logs, and create Releases.
>
> **Continues from**: `my-site` v1.0.0 is out. Replace repetitive browser clicks with commands, especially if you open several PRs a day.
>
> **Previous**: [Tags and Releases: Stamp `my-site` v1.0.0](25-tags-releases.md)

`gh` is GitHub's official CLI. It does not replace Git; it handles the layer above: Issues, PRs, Actions, Releases, API. After login, many tasks finish with one command inside the repo.

## Install and authenticate

```bash
# macOS
brew install gh

# Windows
winget install --id GitHub.cli

# Debian / Ubuntu (official repository)
type -p curl >/dev/null || sudo apt install curl -y
curl -fsSL https://cli.github.com/packages/githubcli-archive-keyring.gpg | sudo dd of=/usr/share/keyrings/githubcli-archive-keyring.gpg
sudo chmod go+r /usr/share/keyrings/githubcli-archive-keyring.gpg
echo "deb [arch=$(dpkg --print-architecture) signed-by=/usr/share/keyrings/githubcli-archive-keyring.gpg] https://cli.github.com/packages stable main" | sudo tee /etc/apt/sources.list.d/github-cli.list > /dev/null
sudo apt update && sudo apt install gh -y
```

Verify and log in:

```bash
gh --version
gh auth login
```

It asks:

1. Host: `GitHub.com`.
2. Protocol: `SSH` or `HTTPS`. With Chapter 04's SSH configured, choose SSH; it can upload the key.
3. Authentication: browser login (recommended) or paste a token.
4. A browser opens with a one-time code; authorize.

Check state:

```bash
gh auth status
```

You should see `✓ Logged in to github.com account USERNAME` and token scopes. Never paste `gh auth token` anywhere — it is your credential. On shared machines, `gh auth logout` when finished.

## Daily commands: repo to PR

Inside `my-site`:

```bash
# open the repo in a browser
gh repo view --web

# clone
gh repo clone YOUR_USERNAME/my-site

# list issues (table)
gh issue list
# 1  OPEN  Dark mode choice lost after refresh  bug  2026-12-25

# create an issue
gh issue create --title "Add a 404 page" --label enhancement --body "See README roadmap"

# view issue 1
gh issue view 1

# status of PRs for this branch/repo
gh pr status

# list PRs
gh pr list

# open PR 2 in a browser
gh pr view 2 --web

# check out PR 2 locally (creates a branch)
gh pr checkout 2

# diff and checks
gh pr diff 2
gh pr checks 2
```

`gh pr checks 2` lists each check; add `--watch` to refresh:

```
links   pass   18s   https://github.com/.../actions/runs/123
```

Review:

```bash
gh pr review 2 --approve -b "Link check passes; verified at 375px locally."
gh pr review 2 --request-changes -b "Button lacks aria-pressed; see inline comment."
```

Merge:

```bash
gh pr merge 2 --squash --delete-branch
```

It uses an allowed merge method and deletes local and remote branches. If branch protection is unsatisfied, it reports why.

## Actions and Releases

```bash
# recent workflow runs
gh run list

# follow a run live
gh run watch

# failed logs only
gh run view 123456 --log-failed

# manually trigger workflow_dispatch
gh workflow run ci.yml

# releases
gh release list
gh release create v1.0.1 --generate-notes
gh release download v1.0.0
```

`gh run watch` beats refreshing the browser while waiting for CI. `--log-failed` prints only failing steps.

## `gh api`: curl without hand-managed auth

```bash
gh api repos/YOUR_USERNAME/my-site
gh api repos/YOUR_USERNAME/my-site/issues --method POST -f title="test" -f body="from gh api"
gh api rate_limit
```

`-f` sends strings, `-F` sends typed values (numbers, booleans). Chapter 29 covers the REST details; `gh api` automatically attaches authentication.

## Aliases and config

```bash
gh alias set prs "pr list --state open"
gh alias set ci "run list --limit 10"
gh config set editor "code --wait"
gh config set git_protocol ssh
```

Now `gh prs` and `gh ci` work. `gh config list` shows settings. Keep aliases readable; another machine will not know them.

## Common errors

**`To get started with GitHub CLI, please run: gh auth login`**: not logged in or token expired. Log in again.

**`HTTP 403: Resource not accessible by integration`**: insufficient token scopes, or a restricted `GH_TOKEN` environment variable is set. Normal user login rarely hits this.

**`gh: command not found`**: not installed or PATH stale. Reopen the terminal; check `which gh`.

**`Could not resolve to a PullRequest with the number of 999`**: wrong number, or the current remote is a different repo. Confirm with `gh repo view`.

**`gh pr checkout` says branch exists**: a local branch has that name. Switch to it or delete it first.

**Timeouts/slow access**: `gh` uses HTTPS; set `HTTPS_PROXY` if needed. This is separate from Git's SSH proxy.

## Security notes

- `gh auth token` is equivalent to a password. Never paste it into chat or commit it.
- In CI, use `secrets.GITHUB_TOKEN` with minimal permissions.
- On shared machines, `gh auth logout`, or override temporarily with `GH_TOKEN`.
- Review authorized apps under GitHub **Settings → Applications** and revoke old ones.

## Where beginners get burned

- **Expecting `gh` to replace Git identity**: `gh` handles platform operations; commit authorship still needs `user.name` / `user.email` (Chapter 05).
- **Running `gh pr` in the wrong folder**: `gh` finds the repo from git remotes; check `git remote -v`.
- **Using `gh pr merge` to bypass review**: protection stops it. Do not ask admins to disable rules for convenience.
- **Making `--admin` the default**: bypassing protection must be explicit, never scripted casually.
- **Merging without reading `gh pr checks`**: if red checks still merge, protection is misconfigured — revisit Chapter 23.

## Two common questions

**Is `gh` auth the same as Git auth?** No. `gh auth login` authenticates the GitHub API/web operations and may configure Git to use SSH or HTTPS. `git push` uses your SSH key or credential helper. Configure both; `gh auth status` only proves the former.

**How do I use a different account with `gh`?** `gh auth switch` switches between logged-in accounts; `gh auth login` adds another. For scripts, override temporarily with `GH_TOKEN`.

**Does `gh pr checkout` create a local branch?** It fetches the PR branch and creates a local branch (sometimes prefixed). If a branch with that name exists, switch to it or delete it first. Do not edit unrelated files while on a PR branch.

**Scripts: `gh` or API?** `gh` is fastest for queries, comments, and creating PRs; complex JSON, pagination, and GraphQL use `gh api` or Octokit. Do not parse human-readable output in scripts; use `--json`, e.g. `gh pr list --json number,title,state`.

## One last piece of advice

Keep the handful of `gh` commands you actually use in shell history or team docs: `gh pr checkout`, `gh pr checks`, `gh run watch`, `gh issue create`. `gh` is not the only entrance; the web UI is still better for templates, diffs, and permissions. Switch by task.

Add shell completion for `gh` (bash/zsh/fish supported) to avoid memorizing flags. In team scripts use `--json` for structured output; do not parse tables, whose columns can change between versions.

Before commands that change remote state, use `--dry-run` where supported or `view` first. `gh` makes dangerous operations easy, which means easy to misclick.

If you manage personal and work repos in one terminal, run `gh auth status` before write commands and `gh auth switch` to change accounts, so PRs do not land in the wrong repository.

## Two things to remember

1. After `gh auth login`, `gh pr checkout`, `gh run watch`, and `gh release create` cover most browser work.
2. `gh` handles the platform, Git handles commits; the token is a password — do not leak it.

## Next chapter

[Chapter 27: Big images and video? Use Git LFS before the repo explodes →](27-git-lfs.md)

**Exercise**: [Exercise 11: GitHub CLI in depth](../exercises/exercise-11-github-cli.md) (Ready now; connects Issues, PRs, and Actions.)

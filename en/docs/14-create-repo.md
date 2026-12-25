# Push `my-site` to GitHub: The First Handshake with a Remote

> **Layer**: Core main line (required) · Chapter 14 / 30 · Project: `my-site`
>
> **What this solves**: Create a remote repository on GitHub, connect local `my-site`, and complete the first push.
>
> **Continues from**: The local repo has commit history. Now give it a cloud address so Issues, PRs, and Actions can happen there.
>
> **Previous**: [The Undo Button: Wrong Files, Wrong Commits, Deleted Branches](13-undo.md)

## Create an empty repository on the web

Open GitHub, click **+ → New repository**. Three options matter:

- **Repository name**: `my-site`, matching the local folder.
- **Visibility**: choose **Public** while learning. It is free and makes Pages and Actions simpler. Private repos work too, with slightly stricter Pages permissions.
- **Do not check Add a README / Add .gitignore / Choose a license.** The local repo already has history. Initializing the remote creates an unrelated first commit, and the first push fails with `non-fast-forward`. An empty repo is cleanest.

Click **Create repository**. Because nothing was initialized, GitHub shows an empty-repo page with "...or push an existing repository from the command line" — exactly what we need.

## Connect local and push

Inside `my-site`:

```bash
git remote add origin git@github.com:YOUR_USERNAME/my-site.git
git remote -v
```

`remote -v` prints two lines:

```
origin  git@github.com:YOUR_USERNAME/my-site.git (fetch)
origin  git@github.com:YOUR_USERNAME/my-site.git (push)
```

`origin` is the conventional alias for the remote. The SSH URL requires the key from Chapter 04 (`ssh -T git@github.com` must say `Hi username!`). If SSH is not set up, use the HTTPS URL and a Personal Access Token as the password (Chapter 28).

Push:

```bash
git push -u origin main
```

First push prints object counts and results:

```
Enumerating objects: 18, done.
Counting objects: 100% (18/18), done.
Delta compression using up to 8 threads
Compressing objects: 100% (15/15), done.
Writing objects: 100% (18/18), 4.21 KiB | 1.42 MiB/s, done.
Total 18 (delta 4), reused 0 (delta 0), pack-reused 0
To github.com:YOUR_USERNAME/my-site.git
 * [new branch]      main -> main
branch 'main' set up to track 'origin/main'.
```

`-u` is `--set-upstream`: it links local `main` to `origin/main`, so later `git push` and `git pull` need no arguments. Verify:

```bash
git branch -vv
# * main 4f5e6d7 [origin/main] Merge branch 'docs/footer-copy'
```

Refresh GitHub. Files and commits should match local. Under Commits you can browse everything from "initialize personal homepage" to the footer merge — that history is your project's record.

## Or one `gh` command

With GitHub CLI installed (Chapter 26):

```bash
gh repo create my-site --public --source=. --remote=origin --push
```

It creates the repo, adds the remote, and pushes. While learning, do the web flow once so `remote add` and `push -u` are not magic. Automate later.

## Common errors

**`fatal: remote origin already exists`**: a remote is already configured. Check `git remote -v`; change it with:

```bash
git remote set-url origin git@github.com:YOUR_USERNAME/my-site.git
```

**`remote: Support for password authentication was removed on August 13, 2021.`**: you used an HTTPS URL with an account password. Use SSH (Chapter 04) or a Personal Access Token (Chapter 28).

**`Permission denied (publickey)`**: SSH is not configured. Run `ssh -T git@github.com` and confirm it prints `Hi username!`.

**`! [rejected] main -> main (fetch first)`**: the remote has commits you do not, usually because README or `.gitignore` was initialized there. Run `git pull --rebase origin main` to attach those commits, then push. Do not `--force`, which overwrites remote work.

**`error: src refspec main does not match any`**: there is no local `main`, or no commits at all. Check `git branch --show-current` and `git log --oneline`. If the branch is `master`, rename with `git branch -m main`.

**`remote: Repository not found`**: typo in URL or username, or a private repo without permission. Copy the URL from the repo's Clone button.

## Public or private

Public repos can be read, cloned, and receive Issues/PRs from anyone. Private repos are visible only to you and invited people. For a learning project, public is better: Pages is free (Chapter 20) and others can see your PR history (Chapter 22). Choose private for company work according to policy.

Invite collaborators under **Settings → Collaborators and teams → Add people**. Chapter 23 covers team permissions; no need to invite now.

## Where beginners get burned

- **Initializing README on GitHub**: local already has commits, so the first push diverges. Either `pull --rebase` as above or create an empty repo.
- **HTTPS URL plus account password**: GitHub no longer accepts it. SSH or PAT.
- **Pasting a browser URL as the remote**: trailing slash or missing `.git` breaks it. Use the Clone button.
- **Typing `origin main` on every push**: after the first `-u`, plain `git push` is enough.
- **Force-pushing after a rejection**: check `git fetch` first unless you are certain nobody pushed.

## Rename, transfer, and delete a repository

**Rename**: Settings → General → Repository name. Old URLs 301-redirect, but local remotes do not update:

```bash
git remote set-url origin git@github.com:USERNAME/newname.git
```

If Pages is enabled, the site URL changes with the repo name; update README links.

**Transfer ownership**: Settings → General → Danger Zone → Transfer. Confirm the target account/org exists, permissions are sufficient, and no Secrets or custom domains still depend on the old owner. Old URLs redirect, but collaborators must confirm access.

**Delete**: also Danger Zone. Deletion is irreversible — Issues, PRs, Actions history, Releases all vanish. Back up first:

```bash
git clone --mirror git@github.com:USERNAME/my-site.git my-site-backup.git
```

**Add collaborators**: Settings → Collaborators → Add people. Follow least privilege from Chapter 23: Write or lower, not Admin by default.

## Four checks before the first push

```bash
git status                 # clean working tree
git log --oneline -3       # history looks right
git remote -v              # SSH URL spelled correctly
ssh -T git@github.com      # prints Hi username!
```

When all four pass, `git push -u origin main` rarely fails; if it does, you can quickly tell network, permission, or history.

## Two common questions

**Why is a branch missing on GitHub after push?** Only the current branch is pushed by default; use `git push -u origin BRANCH` for others. Tags also need `git push origin TAG`.

**Push rejected with `non-fast-forward`?** The remote has commits you lack. `git fetch origin` to inspect, then `git pull --rebase origin main`, resolve, and push. Do not `--force`.

## One last piece of advice

After the first successful push, `git branch -vv` should show `[origin/main]`. If you later change the remote URL, username, or SSH setup, check `git remote -v` and `git fetch` to confirm access. Renaming a repo keeps local history but changes Pages URLs, hardcoded CI links, and README badges; search the old name across the repo before renaming.

Once URL and permissions stabilize, review cloned commands, Pages URLs, and CI badges in the README. The first successful push is only the start; a repo is properly created when others can clone and contribute without friction.

After the first push, confirm the default branch on GitHub is `main`. If it shows another name, change it under Settings → Branches so clones start on the right branch.

## Two things to remember

1. Create an empty GitHub repo → `git remote add origin <SSH URL>` → `git push -u origin main`.
2. If the first push is rejected, the remote was initialized; `git pull --rebase` instead of force-pushing.

## Next chapter

[Chapter 15: Write a README people actually want to open →](15-readme-docs.md)

**Exercise**: [Exercise 1: Create your first repository](../exercises/exercise-1-create-repo.md) (Ready end to end: create, clone, commit, push, branch, PR.)

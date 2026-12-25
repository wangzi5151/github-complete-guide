# Branching: Add Dark Mode to `my-site` Without Touching Main

> **Layer**: Core main line (required) · Chapter 10 / 30 · Project: `my-site`
>
> **What this solves**: Create, switch, inspect, and delete branches, and understand that a branch is just a pointer to a commit.
>
> **Continues from**: `my-site` main has three commits. If you want to try a risky style change, do it on a side line.
>
> **Previous**: [Reading History: Stop Saying "I Don't Know Who Changed This Line"](09-log-diff.md)

Suppose someone asks for dark mode. Editing `main` directly is a bad idea: if an urgent fix appears halfway through, your working tree is a mess. Create a feature branch, commit there, and merge when it is done.

## Create and switch

```bash
git switch -c feature/dark-mode
# Switched to a new branch 'feature/dark-mode'
```

`-c` creates and switches. The older form is `git checkout -b feature/dark-mode`; `switch` exists specifically for branches and reads more clearly. Confirm:

```bash
git branch
#   main
# * feature/dark-mode
```

The asterisk marks the current branch. See where each points:

```bash
git branch -vv
# * feature/dark-mode 9c1d2e3 chore: ignore system and local environment files
#   main              9c1d2e3 chore: ignore system and local environment files
```

Both point at the same commit. A branch is not a folder copy; it is a tiny reference file. That is why creating one is instant even with a hundred thousand files.

## Implement dark mode on the branch

Add a button and script to `index.html`:

```html
<button id="theme-toggle" type="button">Toggle dark</button>
<script>
  const toggle = document.getElementById("theme-toggle");
  toggle.addEventListener("click", () => {
    document.body.classList.toggle("dark");
  });
</script>
```

Append to `style.css`:

```css
body.dark {
  background: #0d1117;
  color: #e6edf3;
}

body.dark a {
  color: #58a6ff;
}
```

Commit:

```bash
git add index.html style.css
git commit -m "feat: add dark mode toggle"
```

Switch back to main:

```bash
git switch main
git status
# On branch main
# nothing to commit, working tree clean

git log --oneline
# 9c1d2e3 chore: ignore system and local environment files
# ...
```

In the browser the button is gone and `.dark` is missing from `style.css`. Main still points at the old commit; the branch's commit is not in main's history. Look at all branches:

```bash
git log --oneline --graph --all
```

```
* 4f5e6d7 (feature/dark-mode) feat: add dark mode toggle
* 9c1d2e3 (HEAD -> main) chore: ignore system and local environment files
* 7b2c4d5 style: add base typography
* 3f2a1bc chore: initialize personal homepage
```

A line leaves `9c1d2e3` and continues separately.

## Naming and lifetime

Prefix names with intent:

- `feature/dark-mode` for a feature
- `fix/mobile-nav-overlap` for a bug
- `docs/readme-quickstart` for documentation
- `refactor/link-checker` for restructuring

Chapter 24 covers team workflows. For now remember two rules: **the name says what it does**, and **the shorter the branch lives, the better**. A branch alive for three days is normal; alive for three weeks it diverges by hundreds of commits and conflicts everywhere.

If you forget where you are, `git status` starts with `On branch ...`, or run `git branch --show-current` (good for shell prompts). Uncommitted changes follow you when switching, unless the target branch has different content for the same file, in which case Git stops you:

```
error: Your local changes to the following files would be overwritten by checkout:
        index.html
Please commit your changes or stash them before you switch branches.
```

Commit first, or run `git stash`; Chapter 13 and Exercise 9 cover stash. Do not force the switch with `--force` unless losing those changes is acceptable.

## Deleting branches

Before merging, `git branch -d` refuses to delete:

```bash
git branch -d feature/dark-mode
# error: The branch 'feature/dark-mode' is not fully merged.
```

After Chapter 11 merges it into main, `-d` succeeds. Use `-D` only when you truly want to discard the branch. Deleting removes the pointer; objects linger in the reflog for a while, but do not treat that as a recycle bin.

## Common errors

**`fatal: A branch named 'feature/dark-mode' already exists`**: check `git branch`; either switch to it or pick another name.

**`fatal: invalid reference: main`**: there is no `main` yet or you mistyped it. `git branch -a` shows what exists; a fresh `init` may still be on `master`.

**`error: Your local changes to the following files would be overwritten by checkout`**: commit or stash first.

**`fatal: not a valid object name`**: the branch was never created, or you are in another repository/folder.

## Where beginners get burned

- **Thinking switching loses files**: uncommitted changes travel with you unless they conflict; committed changes stay on their branch.
- **Editing on main before creating a branch**: recoverable — `git switch -c feature/x` carries the changes — but do not drag confused history around.
- **Vague branch names**: `test1` and `new` are unrecognizable in two days.
- **Long-lived branches**: they get harder to merge until you rewrite everything.
- **Force-pushing a shared remote branch**: Chapter 17 explains why not.

## Rename, remote tracking, and comparing

Rename a mistyped branch:

```bash
git branch -m feature/darkmode feature/dark-mode
# omit the old name to rename the current branch
```

If already pushed, delete the old remote branch and push the new one:

```bash
git push origin --delete feature/darkmode
git push -u origin feature/dark-mode
```

See local/remote tracking:

```bash
git branch -vv
git branch -r
git branch --merged main    # safe to delete
git branch --no-merged main # not merged yet
```

Compare branches:

```bash
git log --oneline main..feature/dark-mode   # commits only on the branch
git diff main...feature/dark-mode           # diff from merge-base to branch
```

Careful: `..` and `...` differ between log and diff. `git diff main...feature` compares merge-base to feature, showing a PR's net change; in `git log`, `main..feature` means commits in feature not in main.

## Three-minute self-check

- `git switch -c` creates and switches; `git switch` switches to an existing branch.
- `git branch -vv` shows each branch's commit and upstream.
- Uncommitted changes follow you across switches; if the target has different content, Git stops and asks you to commit or stash.
- `-d` refuses to delete unmerged branches; `-D` forces. Use it only when certain.
- Keep branches short-lived, one purpose each.

## Two common questions

**Why do files change when switching branches but commits stay?** Switching replaces the working tree with that branch's snapshot. Uncommitted changes try to travel; if the target has different content in the same file, Git blocks the switch.

**Can I work on several branches at once?** Yes, in multiple terminals, or with `git worktree add ../my-site-fix fix/xxx`, which creates another working directory for the same repo.

## One last piece of advice

Local and remote branches are separate: local `main` tracks `origin/main`, and deleting a local branch does not delete the remote. Push new branches with `git push -u origin BRANCH`, then plain `git push` works; delete remote with `git push origin --delete BRANCH`. When confused, inspect `git branch -vv` and `git remote -v` together.

The goal is not "more branches looks professional", but each branch has a one-line purpose and merges within days. Decide when a branch ends before creating it; that beats cleaning up `test2` and `backup` later.

## Two things to remember

1. A branch is a commit pointer; `git switch -c` creates and switches, `git branch -vv` shows where each points.
2. One purpose per branch, merged soon, never left drifting.

## Next chapter

[Chapter 11: Merge dark mode back, and understand merge vs. rebase →](11-merge-rebase.md)

**Exercise**: [Exercise 2: Branch and merge practice](../exercises/exercise-2-branch-merge.md) (Do it after Chapter 11; it covers both chapters.)

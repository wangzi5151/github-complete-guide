# The Undo Button: Wrong Files, Wrong Commits, Deleted Branches

> **Layer**: Core main line (required) · Chapter 13 / 30 · Project: `my-site`
>
> **What this solves**: Tell `restore`, `reset`, `revert`, and `reflog` apart, and know which one fits which situation.
>
> **Continues from**: Conflicts are resolved. Now add the other kind of safety: how to undo a mistake without losing someone else's work.
>
> **Previous**: [Conflicts Are Not Disasters: Two People Edited the Same Line](12-resolve-conflicts.md)

Git loses almost nothing, as long as you do not reach for `reset --hard` first. Learn by scenario rather than memorizing commands.

## Scenario 1: You broke a file, nothing committed

Discard working-tree changes and return to the last commit (or index):

```bash
git restore index.html
```

Name a file to discard only that file. To discard every unstaged change, confirm nothing needs saving, then `git restore .`. This touches the working tree, not history.

Already staged? Unstage but keep the content:

```bash
git restore --staged index.html
git status --short
#  M index.html
```

The old form `git reset HEAD index.html` does the same. Since Git 2.23 the split is clear: **restore handles files, switch handles branches, reset handles history**.

To park current work and switch branches:

```bash
git stash push -m "dark mode halfway done"
git switch main
# handle the urgent thing
git switch feature/dark-mode
git stash pop
```

`git stash list` shows all entries, `git stash drop` removes one, `git stash apply` applies without dropping. Stash is temporary parking, not long-term storage. Exercise 9 drills it.

## Scenario 2: Wrong message, or you forgot a file

Only if the commit has not been pushed:

```bash
# forgot a file: stage it, then amend
git add style.css
git commit --amend --no-edit

# change only the message
git commit --amend -m "fix: correct footer copy"
```

`--amend` does not edit the existing commit; it creates a new commit replacing the branch tip. The old one stays in the reflog. **Never amend a commit already pushed to a shared branch**; other clones diverge and only a force push fixes it. After Chapter 14, remember this.

## Scenario 3: The commit exists but should go away

Two cases: unpushed and pushed.

**Unpushed** — move the branch pointer with `reset`:

```bash
git reset --soft HEAD~1    # undo commit, changes stay staged
git reset HEAD~1           # undo commit, changes stay in working tree (default mixed)
git reset --hard HEAD~1    # undo commit and throw changes away
```

| Mode | History | Index | Working tree | Use when |
|---|---|---|---|---|
| `--soft` | moves back | keeps changes | keeps changes | re-commit, squash commits |
| `--mixed` (default) | moves back | clears | keeps changes | re-select files to commit |
| `--hard` | moves back | clears | **discards changes** | certain the commit and changes are unwanted |

`--hard` is the only destructive mode. Run `git status` first; if it was a mistake, the reflog is the only recovery.

**Already pushed** — do not rewrite history; create an inverse commit:

```bash
git revert <commit-hash>
```

Output:

```
[main 9a8b7c6] Revert "feat: add dark mode toggle"
 1 file changed, 22 deletions(-)
```

The old commit stays; a new commit at the tip undoes its changes. Safe on shared branches. Reverting a merge needs the parent: `git revert -m 1 <merge-hash>`.

## Scenario 4: A deleted branch or "lost" commit

Breathe, then:

```bash
git reflog
```

It lists `HEAD@{0}`, `HEAD@{1}`, and recent switches, commits, merges. Find the lost hash and:

```bash
git switch -c rescue <lost-hash>
# or point a branch at it
git branch -f main <target-hash>
```

Reflog keeps entries for about 90 days by default (unreachable objects may survive longer). Anything committed is usually recoverable. The unrecoverable cases are: never committed, cleaned past retention, or deleting `.git`.

## Scenario 5: Undo a merge or rebase

```bash
git merge --abort
git rebase --abort
```

If the merge already committed, `git revert -m 1 <merge-hash>`. If a rebase rewrote a chain, find the pre-rebase entry in `git reflog` and `git reset --hard HEAD@{n}` after confirming the working tree is clean.

## Where beginners get burned

- **Using `reset --hard` to fix everything**: uncommitted work vanishes with no checkpoint. Check status, commit or stash first.
- **Resetting pushed main and force-pushing**: destroys the team's history. Use `revert` on shared branches.
- **Expecting `git restore --staged` to restore content**: it only unstages; the working file is unchanged. Use `git restore` without `--staged` to discard content.
- **Slipping with old `git checkout -- file`**: it permanently discards working changes. Prefer `git restore file`.
- **Treating reflog as a backup**: important branches still belong on the remote.

## Recovering deleted files and cleaning untracked files

Deleted but not committed:

```bash
git restore style.css
```

Already committed deletion, recover an older version:

```bash
git restore --source=HEAD~1 style.css
```

A file never tracked by Git is beyond Git's help; check editor local history or system backups. Cleaning untracked files demands care:

```bash
git clean -n    # preview
git clean -f    # delete files
git clean -fd   # include directories
```

`git clean` bypasses the recycle bin and has no reflog. Always preview with `-n` and confirm no un-added new code is inside.

Finally, `git stash` is not permanent storage. Dropped stash objects may be found via `git fsck --unreachable`, but that is painful. Important temporary work belongs on a WIP branch.

## Three-minute self-check

- Unstaged changes: `git restore file`. Staged: `git restore --staged file`.
- Unpushed commits: `reset --soft/--mixed`; `--hard` discards working changes.
- Pushed commits: `git revert` creates an inverse commit without rewriting shared history.
- Lost branch or commit: check `git reflog`; the hash recovers it.
- `git stash` is temporary; long-lived unfinished work belongs on a WIP branch.

## Two common questions

**Can I recover after `git reset --hard`?** If it was committed: `git reflog` finds the pre-reset hash, then `git reset --hard <hash>`. Uncommitted working-tree changes have no object to recover — commit or stash first.

**`git revert` or `git reset`?** On a shared branch (remote main), revert without rewriting history. Unpushed local work: reset is cleaner. When unsure, revert cannot break other clones.

## Two things to remember

1. Unpushed: `reset` / `amend`. Pushed: `revert`. `--hard` discards working changes — check first.
2. `git reflog` recovers most "disappeared" commits and branches.

## Next chapter

[Chapter 14: Create the GitHub repository and push `my-site` →](14-create-repo.md)

**Exercise**: [Exercise 9: Git stash in practice](../exercises/exercise-9-stash.md) (Perfect after this chapter; covers saving, listing, restoring, and dropping stashes.)

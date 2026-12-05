# Merge and Rebase

> Integrating changes across branches is a core collaboration skill. This guide covers Merge, Rebase, Cherry-pick and Revert — and when to use each.

## What Are Merge and Rebase?

- **Merge**: combines changes from two branches, preserving the real branch history.
- **Rebase**: replays your branch's commits on top of another branch for a linear history.
- **Cherry-pick**: copies a single commit onto the current branch.
- **Revert**: creates a new "reverse commit" to undo a previous change.

```
Merge result (forked)           Rebase result (linear)
A---B---C         main          A---B---C         main
     \         /                       \
      D---E---M                        D'---E'   feature
```

## Merging on GitHub

### Method 1: Via Pull Request (Recommended)

**Step 1: Create a PR**
1. Push your feature branch
2. Click **Compare & pull request**

**Step 2: Review**
1. View the diff
2. Add comments
3. Click **Approve**

**Step 3: Merge**
1. Find the merge button at the bottom of the PR
2. Choose a merge method
3. Click **Merge pull request** → **Confirm merge**

```
┌─────────────────────────────────────────────┐
│  Merge pull request                          │
│                                             │
│  All checks have passed                      │
│  ┌─────────────────────────────────────┐    │
│  │  ○ Create a merge commit            │    │
│  │  ○ Squash and merge                 │    │
│  │  ○ Rebase and merge                 │    │
│  └─────────────────────────────────────┘    │
│        [Merge pull request]                 │
│  ┌─────────────────────────────────────┐    │
│  │  ▸ Auto-merge (optional)            │    │
│  └─────────────────────────────────────┘    │
└─────────────────────────────────────────────┘
```

**Merge methods:**

| Method | Result | Use case |
|--------|--------|----------|
| **Create a merge commit** | Adds a merge commit, full history | Default, recommended for teams |
| **Squash and merge** | All commits squashed into one | Feature branches with many small commits |
| **Rebase and merge** | Commits replayed on main, linear | Clean history fans |

> 💡 **Auto-merge**: once enabled, GitHub merges the PR automatically when all required checks pass.

### Method 2: Direct Merge (Not Recommended)

⚠️ Direct pushes to the main branch are usually blocked by branch protection rules / Rulesets. Use PRs. See [GitHub Rulesets](W5-github-rulesets.md).

## Merging in the Terminal

### Fast-forward Merge

When the target branch has no new commits:

```bash
git checkout main
git merge feature
```

```
Before:
main:    A --- B --- C
                      \
feature:               D --- E

After (fast-forward, no new commit):
main:    A --- B --- C --- D --- E
```

### Three-way Merge

When both branches have new commits, Git creates a merge commit:

```bash
git checkout main
git merge feature
```

```
Before:
main:    A --- B --- C --- F
                      \
feature:               D --- E

After:
main:    A --- B --- C --- F --- M (merge commit)
                      \         /
feature:               D --- E
```

### Disable Fast-forward

```bash
git merge --no-ff feature
```

### Merge Strategies

```bash
# On conflict, always take the current branch's version
git merge -X ours feature
# Always take the merged branch's version
git merge -X theirs feature
```

### Visualize Merge History

```bash
git log --oneline --graph --all
```

## Rebase

### Basic Rebase

```bash
git checkout feature
git rebase main
```

### Interactive Rebase

```bash
git rebase -i HEAD~3
```

| Command | Effect |
|---------|--------|
| `pick` | keep (default) |
| `reword` | edit message |
| `edit` | stop to amend |
| `squash` | squash into previous |
| `fixup` | squash, discard message |
| `drop` | remove |

```
pick abc1234 feat: add button style
squash def5678 feat: implement button
squash ghi9012 fix: fix style bug
```

> Hands-on practice: [Exercise 10: Interactive Rebase](../exercises/exercise-10-interactive-rebase.md).

### rebase --onto

Move a branch onto a new base:

```bash
git rebase --onto main dev feature
```

### Aborting / Continuing

```bash
git rebase --continue
git rebase --skip
git rebase --abort
```

## Cherry-pick

Copy a single commit onto the current branch:

```bash
git checkout main
git cherry-pick abc1234
```

**Typical use:** urgently apply one bugfix commit to main while other feature work is incomplete.

```bash
git cherry-pick abc1234 def5678   # multiple commits
git cherry-pick A..B              # a contiguous range (excluding A)
```

On conflict: resolve → `git add .` → `git cherry-pick --continue`; or `git cherry-pick --abort`.

## Revert

Undo committed/merged changes without rewriting history:

```bash
git revert abc1234        # creates a "reverse commit"
```

| Operation | Rewrites history? | Use for |
|-----------|-------------------|---------|
| `git revert` | No (new commit) | Pushed/public commits ✅ |
| `git reset` | Yes (deletes commits) | Local, unpushed commits |

> ⚠️ For pushed commits, always use `revert`, never `reset` + force push.

## Keeping a Feature Branch Up to Date

```bash
# Option 1: rebase (linear, recommended for personal branches)
git checkout feature
git fetch origin
git rebase origin/main

# Option 2: merge (preserves history)
git merge origin/main

# Pull with rebase (= fetch + rebase)
git pull --rebase
```

Make `pull --rebase` the default:

```bash
git config --global pull.rebase true
```

## Merge vs Rebase

| Aspect | Merge | Rebase |
|--------|-------|--------|
| History | Preserves forks | Linear |
| Commit hashes | Preserved | New hashes |
| Complexity | Simple | More steps |
| Conflicts | Resolved once | May repeat per commit |
| Traceability | Good | Weaker |
| Use case | Public branches, teams | Personal/feature branches |

## Best Practices

```bash
# Feature → main: merge, preserve history
git checkout main
git merge --no-ff feature

# Update feature branch: rebase, stay clean
git checkout feature
git rebase main
```

**Golden rule: never rebase commits that have been pushed and that others may have built work on.**

If you've rebased a pushed branch and must update the remote:

```bash
git push --force-with-lease    # safer than --force
```

## Canceling

```bash
git merge --abort
git rebase --abort
```

## Resolving Conflicts

**Step 1:** see conflicted files

```bash
git status          # shows "both modified"
```

**Step 2:** edit conflicted files — look for markers:

```
<<<<<<< HEAD
current branch's content
=======
merged branch's content
>>>>>>> feature
```

**Step 3:** keep the correct content and remove markers.

**Step 4:** mark resolved:

```bash
git add filename
git commit                 # when merging
# or
git rebase --continue      # when rebasing
```

> Full conflict-resolution walkthrough: [Resolve Conflicts](12-resolve-conflicts.md).

---

## Practice

**Task 1: create a branch**
```bash
git checkout main
git checkout -b feature-test
echo "feature code" > feature.txt
git add feature.txt
git commit -m "feat: add feature"
```

**Task 2: back to main and change**
```bash
git checkout main
echo "main change" >> main.txt
git add main.txt
git commit -m "fix: change main"
```

**Task 3: merge**
```bash
git merge feature-test
```

**Task 4: cherry-pick and revert**
```bash
echo x > tmp.txt && git add tmp.txt && git commit -m "wip: temp"
git checkout -b hotfix main
git cherry-pick <temp-commit-hash>
git revert HEAD
```

**Verify:**
- `git log --oneline --graph` shows the merged history
- File contents are correct

## Next Steps

- [Resolve Conflicts →](12-resolve-conflicts.md)
- [Undo Operations →](13-undo.md)

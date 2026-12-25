# Merge and Rebase: Bring Dark Mode Back into `my-site`

> **Layer**: Core main line (required) · Chapter 11 / 30 · Project: `my-site`
>
> **What this solves**: Merge a feature branch into `main`, and understand what `merge` and `rebase` each do to history.
>
> **Continues from**: `feature/dark-mode` has one commit; `main` has not moved. This chapter joins the two lines.
>
> **Previous**: [Branching: Add Dark Mode to `my-site` Without Touching Main](10-branching.md)

## The simplest merge: fast-forward

Switch to the branch that receives work, then merge:

```bash
git switch main
git merge feature/dark-mode
```

If main has no new commits since the branch started:

```
Updating 9c1d2e3..4f5e6d7
Fast-forward
 index.html | 12 ++++++++++++
 style.css  | 10 ++++++++++
 2 files changed, 22 insertions(+)
```

`Fast-forward` means main simply moves forward to the branch's commit; no merge commit is created and history stays linear. Delete the branch:

```bash
git branch -d feature/dark-mode
# Deleted branch feature/dark-mode (was 4f5e6d7).
```

## Both lines moved: a three-way merge

Create a branch for an About section:

```bash
git switch -c feature/about
```

Before `</body>` in `index.html`, add:

```html
<section id="about">
  <h2>About</h2>
  <p>The first site I built while learning GitHub.</p>
</section>
```

Commit:

```bash
git add index.html
git commit -m "feat: add about section"
```

Switch back to main and change something else to force divergence:

```bash
git switch main
```

Append to `style.css`:

```css
footer {
  margin-top: 3rem;
  color: #6e7781;
  font-size: 0.9rem;
}
```

Commit:

```bash
git add style.css
git commit -m "style: add footer styles"
```

Now each branch has a new commit. Merge:

```bash
git merge feature/about
```

Output:

```
Merge made by the 'ort' strategy.
 index.html | 6 ++++++
 1 file changed, 6 insertions(+)
```

No `Fast-forward` this time. Git creates a merge commit with two parents:

```bash
git log --oneline --graph --decorate --all
```

```
*   a1b2c3d (HEAD -> main) Merge branch 'feature/about'
|\
| * 8f9e0d1 (feature/about) feat: add about section
* | 5c6d7e8 style: add footer styles
|/
* 4f5e6d7 feat: add dark mode toggle
...
```

The "three" in three-way merge are: main's tip, the branch tip, and their common ancestor. Git compares all three and combines both sides. Different files merged automatically.

To force a merge commit even when fast-forward is possible:

```bash
git merge --no-ff feature/about -m "Merge branch 'feature/about'"
```

Whether a team requires `--no-ff` is a convention; defaults are fine for small projects.

## Rebase: move a branch on top of the latest main

Different situation: you started `feature/about`, are halfway done, and a teammate pushed two commits to main. You can merge, or rebase.

Merge creates a merge commit and keeps the fork in history. Rebase lifts your commits off, then replays them on top of main's latest commit, producing a straight line:

```bash
git switch feature/about
git rebase main
```

Output:

```
Successfully rebased and updated refs/heads/feature/about.
```

Switch to main and the merge is now a fast-forward:

```bash
git switch main
git merge feature/about
# Fast-forward
```

How to choose:

| | merge | rebase |
|---|---|---|
| History shape | keeps forks and merge commits | straight line |
| Rewrites commits? | no, adds a merge commit | yes, hashes change |
| Conflicts | resolved once at merge | may need resolving per commit |
| Good for | integrating into main, shared branches | cleaning a local branch, catching up |
| Bad for | teams that require linear history | **branches others already work on** |

That last row is a rule: **do not rebase a branch other people build on**. Rebase changes hashes; the next pull gives them two histories and baffling conflicts. Your own unpushed branch: rebase freely. `main`, `develop`, someone else's PR branch: leave it alone.

## If merge or rebase goes wrong

Conflicts get full treatment next chapter. Two escape hatches:

```bash
git merge --abort    # abandon this merge, back to before it started
git rebase --abort   # abandon this rebase, back to before it started
```

Whenever state is unclear, `git status` says whether you are mid-merge or mid-rebase and what to do next. Aborting back to a clean tree is safer than guessing.

## Common errors

**`merge: feature/about - not something we can merge`**: typo, or the branch exists only on the remote and has not been fetched. Check `git branch -a`.

**`fatal: Not possible to fast-forward, aborting.`**: `pull.ff only` or `--ff-only` is set, and history diverged. Read `git log --graph --all`, then choose merge or rebase.

**`error: Your local changes ... would be overwritten by merge`**: commit or stash first.

**`CONFLICT (content): Merge conflict in ...`**: you are now in a conflicted merge. Chapter 12 fixes it; for now `git merge --abort`.

## Where beginners get burned

- **Merging main into a feature branch repeatedly**: it works, but muddies history. Usually merge the feature into main, or rebase the feature onto main.
- **Rebasing a pushed shared branch**: other clones diverge. Tell the team first if it is truly necessary.
- **Merging without reading the diff**: run `git diff main feature/about`, especially on someone else's PR.
- **Deleting conflict markers blindly**: loses one side. Chapter 12 shows how to preserve both intents.
- **Hoarding merged branches**: `git branch --merged` lists ones safe to delete.

## Previewing a merge and squash merges

To see the result before creating a merge commit:

```bash
git merge --no-commit --no-ff feature/about
git status
git diff --staged
```

If it looks right, `git commit`; otherwise `git merge --abort`. Useful when integrating someone else's PR or a large branch.

If the branch has a pile of "try again" commits, squash at merge time:

```bash
git merge --squash feature/about
git commit -m "feat: add about section"
```

`--squash` stages the combined diff instead of writing a merge commit with two parents. It does not record the branch relationship, so `git branch -d` may warn "not fully merged"; use `-D` or keep the branch if you need the trail.

Another overlooked step: `git fetch origin` before merging, so you are looking at current main. Merging a stale local branch can hide conflicts until after the fact.

## Three-minute self-check

- Switch to the receiving branch (usually main) first, then `git merge BRANCH`.
- No divergence means fast-forward; divergence creates a merge commit.
- Rebase rewrites commit hashes; use it only on your own unshared branches.
- Unsure of state? `git merge --abort` or `git rebase --abort` returns to before the operation.
- After merging, `git branch -d` cleans up; `git branch --merged` lists candidates.

## Two common questions

**How do I undo a merge?** Before committing: `git merge --abort`. After committing: `git revert -m 1 <merge-hash>`, which adds an inverse commit. Do not reset pushed main.

**Why did the commit hash change after rebase?** Rebase creates new commit objects (new parent, timestamps), so hashes change. That is why it is only for branches nobody else uses.

## Two things to remember

1. Switch to the receiving branch first; merge fast-forwards when it can, otherwise creates a merge commit.
2. Rebase straightens history but rewrites hashes; use it on your own branches only.

## Next chapter

[Chapter 12: Two people edited the same line — resolving conflicts →](12-resolve-conflicts.md)

**Exercise**: [Exercise 2: Branch and merge practice](../exercises/exercise-2-branch-merge.md) (Ready to do now; Exercise 4 covers conflicts after the next chapter.)

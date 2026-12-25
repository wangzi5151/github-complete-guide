# Conflicts Are Not Disasters: Two People Edited the Same Line

> **Layer**: Core main line (required) · Chapter 12 / 30 · Project: `my-site`
>
> **What this solves**: Read conflict markers, keep what both sides actually wanted, and finish the merge safely.
>
> **Continues from**: The merges in the previous chapter were easy because they touched different files. This chapter deliberately edits the same line on two branches.
>
> **Previous**: [Merge and Rebase: Bring Dark Mode Back into `my-site`](11-merge-rebase.md)

Create a real conflict. From the current `main`:

```bash
git switch -c docs/footer-copy
```

Add a footer to `index.html`:

```html
<footer>
  <p>© 2026 my-site · keep it simple</p>
</footer>
```

Commit:

```bash
git add index.html
git commit -m "docs: add footer copyright"
```

Switch back and write a different version in the same place:

```bash
git switch main
```

```html
<footer>
  <p>© 2026 my-site · built with GitHub</p>
</footer>
```

Commit:

```bash
git add index.html
git commit -m "docs: add footer and credit GitHub"
```

Merge:

```bash
git merge docs/footer-copy
```

Output:

```
Auto-merging index.html
CONFLICT (content): Merge conflict in index.html
Automatic merge failed; fix conflicts and then commit the result.
```

Git will not guess which copy is better. It hands the decision to you and pauses in a merging state.

## Read the state before editing

```bash
git status
```

```
On branch main
You have unmerged paths.
  (fix conflicts and run "git commit")
  (use "git merge --abort" to abort the merge)

Unmerged paths:
  (use "git add <file>..." to mark resolution)
        both modified:   index.html
```

`both modified` means both sides changed the same spot. Open `index.html`:

```
<<<<<<< HEAD
  <p>© 2026 my-site · built with GitHub</p>
=======
  <p>© 2026 my-site · keep it simple</p>
>>>>>>> docs/footer-copy
```

What the markers mean:

- `<<<<<<< HEAD` to `=======`: the **current branch** (the one you are merging into), here main's version.
- `=======` to `>>>>>>> docs/footer-copy`: the **incoming branch**.
- The three marker lines were inserted by Git; they were not in the file.

Before deleting anything, run `git log --merge` to see which commits touched this, and `git show` to read why. Most conflicts are not choose-one; they are combine-both. Here:

```html
<footer>
  <p>© 2026 my-site · built with GitHub, keep it simple</p>
</footer>
```

Remove all three marker lines and keep the final text. Then:

```bash
git add index.html
git status
# All conflicts fixed but you are still merging.
#   (use "git commit" to conclude merge)

git commit
```

`git commit` opens the editor with `Merge branch 'docs/footer-copy'` prefilled. Save and exit, or use `git commit --no-edit`.

## ours and theirs during a merge

You can pick a whole side:

```bash
git checkout --ours index.html     # keep the current branch version
git checkout --theirs index.html   # keep the incoming version
```

That discards the other side; only use it when you are sure. More often you edit by hand or run `git mergetool` (VS Code has a three-way merge view; set `git config --global merge.tool vscode`).

Careful: **during rebase, ours and theirs swap meaning**. Rebase replays your commits onto the target branch, so `ours` is the target and `theirs` is your commit. If unsure, skip `--ours/--theirs` and read the branch names in the markers.

## Types of conflict

`git status` names them:

| Status | Situation | What to do |
|---|---|---|
| `both modified` | both edited the same region | edit and combine |
| `both added` | both created the same filename | keep one or merge contents |
| `deleted by us` / `deleted by them` | one side deleted, the other edited | decide delete or keep |
| `renamed` | rename collides with edits | inspect the diff, keep the new name if appropriate |

If it gets messy, exit:

```bash
git merge --abort
```

That restores the pre-merge state. During a rebase:

```bash
git rebase --abort
```

Or, after resolving one conflict:

```bash
git add <resolved files>
git rebase --continue
```

## Check for leftover markers

```bash
git diff --check
```

It reports leftover conflict markers and trailing whitespace. You can also search:

```bash
grep -rn '<<<<<<<\|=======\|>>>>>>>' --include='*.html' .
```

Confirm there are none before `git add` and commit. Committing `<<<<<<<` is the classic cause of "we resolved the conflict but the page shows angle brackets".

## How to have fewer conflicts

Conflicts are not failures; Git is saying "two intentions meet here, a human must decide". Still, you can reduce them:

- **Short-lived branches**: small, frequent merges mean small conflicts.
- **Start from current main**: if a branch is old, rebase it onto main or merge main in first.
- **One concern per file**: two people restructuring the same section collide most.
- **Read your staged diff**: `git diff --staged`, and do not mix formatting with logic.
- **Agree on formatting**: shared indentation, line endings, and auto-formatters eliminate many fake conflicts.
- **Fetch before merging**: `git fetch origin`, then `git log --graph --all`, so you know what others changed.

## Where beginners get burned

- **Deleting one side wholesale**: looks clean, loses features. Read both commit messages first.
- **Deleting markers without `git add`**: Git still sees unresolved paths and refuses to commit.
- **Committing `<<<<<<<`**: code or page breaks immediately. Run `git diff --check`.
- **Switching branches mid-merge**: Git stops you ("you need to resolve your current index first"). Finish or abort.
- **Panicking with `reset --hard`**: wipes your resolution and can lose commits. Use `merge --abort`.

## Let Git remember your resolutions

For recurring conflicts, enable rerere (reuse recorded resolution):

```bash
git config --global rerere.enabled true
```

The next identical conflict replays your previous resolution and prints `Resolved 'index.html' using previous resolution.` Still check it. Useful on long-lived branches.

For messy conflicts, use a graphical three-way tool:

```bash
git mergetool
```

VS Code can be configured with `git config --global merge.tool vscode`, showing Current / Incoming / Result. Whatever tool you use, after resolving:

1. `git diff --check` to confirm no markers remain;
2. open the page or run tests to confirm both changes survive;
3. `git add` resolved files, then `git commit` or `git rebase --continue`.

During rebase, resolve each commit and run `git rebase --continue`; abort with `git rebase --abort`. Do not replace `--continue` with `git commit`, which creates duplicate commits.

## Three-minute self-check

- `<<<<<<< HEAD` is the current branch; `>>>>>>> branch` is the incoming one.
- Resolve = remove markers, keep or combine both intents, `git add`, commit.
- `git diff --check` catches leftover markers.
- During merge `--ours` is the current branch; during rebase it swaps. Do not memorize blindly.
- Stuck? `git merge --abort` / `git rebase --abort`, never gamble with `reset --hard`.

## Two common questions

**Both sides are wanted — how do I keep both?** Delete markers and arrange both blocks as needed, or take one side with `--ours/--theirs` and paste the other back. Read `git log --merge` to understand what each side intended.

**Conflict resolved but `git commit` still fails?** You probably forgot `git add` on a resolved file. `git status` lists remaining `unmerged` paths; all must be added.

## One last piece of advice

After resolving, do not commit just because the angle brackets are gone — open the page or run tests at least once. A conflict means two histories made different assumptions about the same spot; a clean merge does not guarantee correct behavior, especially for config, dependency versions, and migrations. Note the verification in the merge commit message.

## Two things to remember

1. Left is the current branch, right is the incoming branch. Resolve = remove markers, keep or combine both intents, `git add`, commit.
2. Stuck? `git merge --abort` / `git rebase --abort`. Do not gamble with `reset --hard`.

## Next chapter

[Chapter 13: Wrong commit, deleted file — how Git's undo actually works →](13-undo.md)

**Exercise**: [Exercise 4: Fix a merge conflict](../exercises/exercise-4-fix-conflict.md) (Ready after this chapter; the task walks through the full conflict flow again.)

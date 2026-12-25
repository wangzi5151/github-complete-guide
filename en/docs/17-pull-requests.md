# Pull Requests: Fix #1 and Land the Change Safely

> **Layer**: Core main line (required) · Chapter 17 / 30 · Project: `my-site`
>
> **What this solves**: The full PR flow from branch to merge, including descriptions, review, checks, and merge strategies.
>
> **Continues from**: Issue #1 recorded "dark mode is lost after refresh". Now fix it and merge through a PR.
>
> **Previous**: [Issues: Turn "The Page Is Broken" into Work Someone Can Do](16-issues.md)

Back in the local repo, confirm a clean tree on main:

```bash
cd ~/code/my-site
git status
# On branch main
# nothing to commit, working tree clean
git pull --ff-only
```

Create a fix branch named after the issue:

```bash
git switch -c fix/remember-theme
# Switched to a new branch 'fix/remember-theme'
```

## Write the code, then commit

The Chapter 10 script only toggled a class. Make it read `localStorage` and update the button label:

```html
<button id="theme-toggle" type="button">Toggle dark</button>
<script>
  const toggle = document.getElementById("theme-toggle");
  const saved = localStorage.getItem("theme");

  if (saved === "dark") {
    document.body.classList.add("dark");
    toggle.textContent = "Toggle light";
  }

  toggle.addEventListener("click", () => {
    const isDark = document.body.classList.toggle("dark");
    localStorage.setItem("theme", isDark ? "dark" : "light");
    toggle.textContent = isDark ? "Toggle light" : "Toggle dark";
  });
</script>
```

Click and refresh in the browser to confirm the choice persists. Read the diff:

```bash
git diff
```

Make sure only the intended lines changed — no accidental reformatting. Commit:

```bash
git add index.html
git commit -m "fix: remember theme choice across refreshes"
```

## Push and open the PR

```bash
git push -u origin fix/remember-theme
```

GitHub prints a link:

```
remote:
remote: Create a pull request for 'fix/remember-theme' on GitHub by visiting:
remote:      https://github.com/YOUR_USERNAME/my-site/pull/new/fix/remember-theme
remote:
To github.com:YOUR_USERNAME/my-site.git
 * [new branch]      fix/remember-theme -> fix/remember-theme
```

Open the link, or go to **Pull requests → New pull request**:

- **base** is the target, normally `main`;
- **compare** is `fix/remember-theme`;
- Files changed below should show only your fix.

Click **Create pull request**. The title names the action; the body answers four questions:

```markdown
## What changed

- Persist dark/light choice in localStorage and restore it on load
- Button label reflects the current theme

Closes #1

## Why

Issue #1: refreshing reset dark mode, forcing users to toggle again.

## How to verify

1. Click "Toggle dark"; page turns dark
2. Refresh; it stays dark
3. Click again; it turns light and stays light after refresh
4. Repeat at 375px width

## Risk

Only the homepage theme toggle. Users without a stored value default to light.
```

`Closes #1` is the key line: merging the PR closes Issue #1 automatically and links the PR in the issue timeline. Use `Refs #1` to link without closing.

The sidebar sets Reviewers, Assignees, Labels (`bug`), Projects, and Milestone. For a solo project these are optional, but `Closes #1` belongs in the body.

## Reading the PR page

Tabs across the top:

- **Conversation**: description, comments, review history, CI timeline.
- **Commits**: every commit in the PR.
- **Checks**: automated checks, populated in Chapter 19.
- **Files changed**: line-by-line diff.

Green adds, red removes. Click the `+` beside a line to comment. **Start a review** collects several comments into one submission. Three review outcomes:

- **Comment**: feedback only, does not block merging.
- **Approve**: approved.
- **Request changes**: blocks merging until addressed.

For a small suggestion, use **Add a suggestion**; the author can apply it in one click.

## Updating a PR: push more commits to the same branch

A reviewer asks to rename the button. Do not close and reopen the PR. Stay on the branch:

```bash
git switch fix/remember-theme
# edit
git add index.html
git commit -m "fix: clarify theme toggle label"
git push
```

The PR updates automatically; the new commit shows in Commits. Do not `--amend` a pushed commit already under review unless you have coordinated a force push — old comments may lose their line anchors.

## Checks before merging

Before clicking Merge:

1. **Review**: someone approved; for solo work, read Files changed yourself once.
2. **Checks**: green. Chapter 19 wires this up; right now there may be none.
3. **No conflicts**: if the page says `This branch has conflicts that must be resolved`, merge or rebase main locally, resolve per Chapter 12, push again.

If the branch is behind main, GitHub shows `This branch is out-of-date with the base branch`. Use **Update branch** or `git rebase main` locally and force-push. Follow the repo's CONTRIBUTING.

## Three merge buttons, three histories

| Method | History shape | Good for |
|---|---|---|
| **Create a merge commit** | keeps branch and merge commit | preserving development context |
| **Squash and merge** | combines every PR commit into one | noisy branches with "typo fix" commits |
| **Rebase and merge** | replays commits onto main, linear | clean commits and linear history |

Solo projects often choose **Squash and merge**: one PR becomes one clear unit in `git log`. If every commit matters, use Rebase and merge. Merge commits suit teams that want branch context.

After **Confirm merge**, GitHub offers **Delete branch**. Click it, then sync locally:

```bash
git switch main
git pull --ff-only
git branch -d fix/remember-theme
```

Issue #1 should now be Closed and the PR purple Merged. Refresh main: the theme choice persists.

## Draft PRs and PRs from forks

Not finished but want early direction? Choose **Create draft pull request**. Drafts cannot merge until **Ready for review**.

External contributors without write access fork the repo, push to their fork, and open a PR against upstream (Chapter 22). The PR page shows which fork and branch it came from.

## Common errors

**`There isn't anything to compare`**: no difference between compare and base, or same branch. Check that you committed and pushed the right branch.

**`Can't automatically merge` / conflict warning**: PR and main touched the same lines. Locally `git switch fix/remember-theme && git merge main`, resolve, push.

**`You're not authorized to merge`**: no write access, or branch protection wants reviews/checks. Wait for a maintainer; do not ask for admin.

**`No commits between main and ...`**: branch pushed before any commit. Commit first.

**A pile of unrelated files in the PR**: wrong base branch or committed `.env`/build output. Inspect `git diff main...fix/remember-theme --stat` before fixing.

## Where beginners get burned

- **Giant PRs**: thirty files scare reviewers away. One Issue per PR.
- **Description is just "fix"**: no context or verification.
- **No linked Issue**: six months later nobody knows why the PR exists. Add `Closes #N`.
- **Merging without addressing comments**: resolve only after changing or explaining.
- **Not deleting the branch or syncing main**: you keep working on an old branch and push confusing history.
- **Editing main directly then asking for a PR**: the diff is empty or history is already mixed.
- **Approving without reading the diff**: that is not review. Check Files changed, or check it out locally with `gh pr checkout` (Chapter 26).

## What else happens on PRs with several people

**A reviewer asks for a design change, not a line edit**: do not argue in twenty comments. State the approach in the PR (add a paragraph or diagram), agree, then change. If the change is large, split it into commits so Commits is readable; if the PR has grown unwieldy, closing it and opening a focused one is legitimate.

**CI turns red only after merge**: checks on main and on the PR are not always identical (a deploy-only check, or two PRs that were each green but break together). Read the latest main run; if needed, `git revert` the merge commit or open a fix PR. Branch protection's "Require branches to be up to date before merging" reduces this.

**Force-pushing a PR makes comments disappear**: GitHub keeps them but may mark them outdated. Warn reviewers before rewriting history; prefer additional commits over amend/rebase on a pushed branch. Especially never force-push while someone builds on your branch.

**Local main is stale after merge**: merging happens on GitHub; local main still points at the old commit. Run `git switch main && git pull --ff-only`, then delete the local branch, or your next branch starts from old history and the PR shows unrelated files.

**Undoing a merged PR**: deleting the branch is not enough. Use `git revert -m 1 <merge-commit>` to create an inverse commit, then open a PR through checks. History keeps the record that it was merged and reverted; that beats force-pushing.

## Two things to remember

1. A PR asks to merge one branch into another. Describe what, why, and how verified; link the Issue with `Closes #N`.
2. Merge strategy shapes history: merge keeps forks, squash collapses, rebase linearizes. Delete the branch and sync main afterwards.

## Next chapter

[Chapter 18: Review someone's PR without just saying "LGTM" →](18-code-review.md)

**Exercise**: [Exercise 3: Pull Request workflow](../exercises/exercise-3-pull-request.md) (Ready end to end: branch, commit, push, open, review, merge, clean up.)

# Fork and Contribute: A PR to Someone Else's Project That Gets Accepted

> **Layer**: Core main line (required) · Chapter 22 / 30 · Project: `my-site`
>
> **What this solves**: Fork a project, sync upstream, branch on your fork, and open a clean PR against upstream.
>
> **Continues from**: You can run your own project. Now change someone else's — where you usually lack write access, so you need a Fork.
>
> **Previous**: [GitHub Projects: Lay Out v1.0 on One Board](21-github-projects.md)

Suppose you want to fix a typo in an open source project's docs or add an example. The repo is not yours; `git push` is denied. The standard flow: Fork a copy to your account, change it there, and ask upstream to merge.

## Fork vs clone

- **Fork**: copies the repository on GitHub into your account, with full history and an upstream relationship.
- **Clone**: downloads a repository to your computer. You can clone your fork or the original, but pushing to the original usually fails.

Click **Fork** at the top right of the repo, choose your account, and you now have `YOUR_USERNAME/project`. Clone your fork:

```bash
git clone git@github.com:YOUR_USERNAME/project.git
cd project
git remote -v
```

There is one remote, `origin`, pointing at your fork. Add upstream:

```bash
git remote add upstream git@github.com:ORIGINAL_OWNER/project.git
git remote -v
```

Now four lines appear:

```
origin    git@github.com:YOUR_USERNAME/project.git (fetch/push)
upstream  git@github.com:ORIGINAL_OWNER/project.git (fetch/push)
```

`origin` is yours; `upstream` is theirs. **Never push to upstream** unless you are a maintainer.

## Before changing: sync upstream and branch

```bash
git fetch upstream
git switch main
git merge --ff-only upstream/main
git push origin main
```

`--ff-only` keeps history clean; if it refuses, your local main diverged — inspect before continuing. `gh repo sync` can also sync the fork through GitHub.

Then branch:

```bash
git switch -c docs/fix-typo
```

Edit, commit, push:

```bash
git add README.md
git commit -m "docs: fix broken link in quickstart"
git push -u origin docs/fix-typo
```

This pushes to `origin` (your fork) and leaves upstream alone.

## Open a PR from the fork

GitHub offers a link after the push, or open your fork page and click **Contribute → Open pull request**. Check the direction:

```
base repository: ORIGINAL_OWNER/project   base: main
head repository: YOUR_USERNAME/project     compare: docs/fix-typo
```

Make sure it is not reversed. Write a description covering:

- what changed and why;
- linked Issue (`Closes #123`);
- how you verified (for docs, which pages; for code, test command and output);
- screenshots for UI changes.

Do not write "please merge quickly"; maintainers work on their own schedule. When review arrives, respond as in Chapter 18 and push fixes to the same branch.

## CLA, DCO, and templates

Large projects add three gates:

- **CLA**: a bot asks you to sign a contributor license agreement in the browser, once.
- **DCO**: every commit needs `Signed-off-by`. Use `git commit -s`:

  ```bash
  git commit -s -m "docs: fix broken link in quickstart"
  ```

  Forgot it? `git rebase --signoff HEAD~1`.
- **Templates and contributing guide**: read `CONTRIBUTING.md`. Some projects want an Issue discussing the approach before a big PR; skipping that gets PRs closed.

If the PR shows "This branch has conflicts that must be resolved", upstream changed the same lines. Sync and resolve:

```bash
git fetch upstream
git switch docs/fix-typo
git merge upstream/main
# resolve
git push
```

Or `git rebase upstream/main` then `git push --force-with-lease` to your fork branch. Prefer `--force-with-lease`; it refuses to overwrite if someone else updated the branch.

## From a maintainer's view: what gets accepted

- **Small and focused**: one PR, one problem. Several small PRs beat one kitchen sink.
- **Tests or verification**: others can reproduce your check.
- **Project style**: indentation, commit messages, layout.
- **Honest description**: say what is uncertain; do not pretend everything is verified.
- **Patience**: maintainers are often volunteers; days are normal. After two weeks a polite comment is fine; do not spam.

After merge, click **Delete branch** on the PR, sync main, and start the next contribution from current main.

## Common errors

**`remote: Permission to ORIGINAL_OWNER/project.git denied`**: you are pushing to upstream. Inspect `git remote -v` and the branch upstream; push to your fork's origin.

**`fatal: 'upstream' does not appear to be a git repository`**: the remote is missing or wrong. Add the original owner's SSH URL.

**`This branch has conflicts`**: upstream diverged; fetch/merge or rebase as above.

**`You need to sign the CLA`**: follow the bot link, sign, and leave a comment.

**`Authentication failed`**: HTTPS or SSH? Confirm the Chapter 04 key belongs to your GitHub account.

**PR contains commits it should not**: wrong base branch or started from an old main. Inspect `git log --oneline main..YOUR_BRANCH`, then rebase or recreate the branch.

## Where beginners get burned

- **Cloning upstream directly**: discover no permission only after editing. Fork first, clone the fork.
- **Pushing to upstream instead of origin**: permission error, or worse, experimental code in main if you do have rights.
- **Forgetting to sync upstream**: the PR is already old when opened, with piles of conflicts.
- **Ten changes in one PR**: maintainers cannot review it, and one bad hunk blocks all.
- **Getting emotional in review**: discuss code, ask when unsure. Do not turn a first contribution into a fight.
- **Never deleting old branches**: your fork fills with stale branches.

## Two common questions

**Upstream moved after my fork — how do I sync?** `git fetch upstream`, `git switch main && git merge --ff-only upstream/main`, then `git push origin main`. Or run `gh repo sync YOUR_USERNAME/project`.

**Can one fork send PRs to several upstreams?** One fork maps to one upstream. For multiple projects, fork each and name remotes distinctly (`upstream-project`) rather than calling everything upstream.

## One last piece of advice

Do not start with a huge refactor. Pick a `good first issue`, a documentation typo, or a broken example, and walk the full fork → branch → PR → review → merge flow; it gets accepted more easily than a 2,000-line change. Being asked for changes is not rejection; respond point by point. After merge, sync your fork to keep the next contribution clean.

Open source contribution is not only code: docs, examples, issue triage, and bug reproduction count. After your first PR merges you know the flow; later contributions repeat the same steps.

## Two things to remember

1. A fork is your server-side copy; `origin` is your fork, `upstream` is the original, and PRs go from a fork branch to upstream.
2. Read CONTRIBUTING, keep the branch small, describe it clearly, and follow CLA/DCO rules.

## Next chapter

[Chapter 23: Team collaboration is not a group chat — permissions and process →](23-team-collaboration.md)

**Exercise**: [Exercise 6: Contribute to open source](../exercises/exercise-6-open-source.md) (Ready now; walk fork → branch → PR.)

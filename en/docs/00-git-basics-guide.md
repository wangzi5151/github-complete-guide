# Stage Guide: Git Command Map

> **Layer**: Reference (lookup) · stage overview, not part of the numbered main line
>
> **How to read**: this page is a command map for checking gaps; scenarios, errors, and traps live in [Chapters 06–13](06-how-git-works.md), with a quick reference in [A-common-commands.md](A-common-commands.md).

Git has many commands, but daily work circles four questions: **where is my work, how do I save a version, how do I branch and merge, how do I undo**. Map:

| Question | Core commands | Main-line chapter |
|---|---|---|
| Where is my work | `git status`, `git diff`, `git log` | [06](06-how-git-works.md), [09](09-log-diff.md) |
| How to save a version | `git init`, `git add`, `git commit` | [07](07-init-clone.md), [08](08-add-commit.md) |
| Branch and merge | `git switch -c`, `git merge`, `git rebase` | [10](10-branching.md), [11](11-merge-rebase.md), [12](12-resolve-conflicts.md) |
| Undo | `git restore`, `git reset`, `git revert`, `git reflog` | [13](13-undo.md) |

## The least you need to know (12 commands)

```bash
git status --short          # current state
git add <file>              # stage
git commit -m "type: msg"   # checkpoint
git log --oneline --graph   # history
git diff --staged           # what will be committed
git switch -c feat/x        # create branch
git switch main             # switch branch
git merge feat/x            # merge
git restore <file>          # discard working changes
git restore --staged <file> # unstage
git push -u origin main     # push to remote
git pull --ff-only          # pull without auto-merge
```

## Do not memorize; separate them first

- `restore` handles files, `switch` handles branches, `reset` handles history.
- `git diff` is working tree; `git diff --staged` is index.
- Unpushed: `reset` / `amend`. Pushed: `revert`.
- `--hard` discards working changes; run `git status` first.

---

<!-- stage-nav -->
**Previous**: [Stage Guide: Accounts and Account Security](00-github-signup-guide.md) · **Next**: [Stage Guide: GitHub Feature Map](00-github-features-guide.md) · [Back to main README](../README.md)

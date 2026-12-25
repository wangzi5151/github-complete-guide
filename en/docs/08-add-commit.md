# The First Commit: Checkpoint `my-site` Instead of Dumping It in a Cloud Drive

> **Layer**: Core main line (required) · Chapter 08 / 30 · Project: `my-site`
>
> **What this solves**: Use `git add` and `git commit`, write messages other people can understand, and keep things that should never be committed out of the repo.
>
> **Continues from**: `my-site` has one untracked `index.html`. This chapter turns it into the first commit in history.
>
> **Previous**: [Creating a Repository: From an Empty Folder to Day One of `my-site`](07-init-clone.md)

Current state:

```bash
cd ~/code/my-site
git status --short
# ?? index.html
```

`??` means untracked. Git does not automatically include new files. You tell it what belongs in this commit. That is what the staging area is for.

## Add first, then commit

```bash
git add index.html
git status --short
# A  index.html
```

`A` in the left column means a new file is staged. Commit:

```bash
git commit -m "chore: initialize personal homepage"
```

Output:

```
[main (root-commit) 3f2a1bc] chore: initialize personal homepage
 1 file changed, 14 insertions(+)
 create mode 100644 index.html
```

`root-commit` means there was no earlier commit. `3f2a1bc` is the short hash; yours differs. Check:

```bash
git log --oneline
# 3f2a1bc chore: initialize personal homepage
```

If you forget `git add`, `git commit` says `no changes added to commit`. If you edit a tracked file without staging, it says `Changes not staged for commit`. Both mean the same thing: **commits take the index, not the working tree**.

## Reading `git status -s`

Two columns per line: left is the index, right is the working tree.

| Output | Meaning |
|---|---|
| `?? file` | untracked file |
| `A  file` | new file staged |
| ` M file` | tracked file modified, not staged |
| `M  file` | modification staged |
| `MM file` | staged version exists, then the file changed again |
| `D  file` | deletion staged |

For `MM`, either `git add file` again to stage the latest content, or `git restore --staged file` to unstage and choose again. No need to start over.

## What to commit and what to ignore

Add a stylesheet for the second commit:

```bash
cat > style.css <<'EOF'
body {
  max-width: 720px;
  margin: 2rem auto;
  padding: 0 1.25rem;
  font-family: system-ui, sans-serif;
  line-height: 1.7;
}
EOF
git add style.css
git commit -m "style: add base typography"
```

Then create `.gitignore` to keep OS junk and local environments out:

```gitignore
# macOS
.DS_Store

# editors
.vscode/
.idea/

# dependencies and build output
node_modules/
dist/

# local environment and secrets
.env
.env.local
*.pem
```

Commit the ignore file too:

```bash
git add .gitignore
git commit -m "chore: ignore system and local environment files"
```

Rules of thumb:

- **Secrets never enter the repo.** `.env`, `*.pem`, `id_rsa`, cloud credentials. Once committed, deleting the file later leaves it in history. Removing it requires rewriting history with `git filter-repo`, and you must revoke the credential immediately.
- **Dependency folders stay out.** `node_modules/`, `vendor/`, `target/` are hundreds of megabytes and can be rebuilt from lockfiles.
- **Large files stay out of plain Git.** GitHub rejects files over 100 MB; Chapter 27 uses Git LFS.
- **`.gitignore` does not untrack an already tracked file.** Run `git rm --cached file` first, then commit.

Check why a file is ignored:

```bash
git check-ignore -v .DS_Store
# .gitignore:2:.DS_Store   .DS_Store
```

## Commit messages: write for yourself in three months

A message is for future you and your reviewers, not for the machine. A simple format:

```
<type>: <what changed>

<optional body: why, and what differs from before>
```

Common types: `feat`, `fix`, `docs`, `style` (formatting or visual style), `refactor`, `test`, `chore`. Pick one language and stay consistent; Chapter 24 connects this to team workflow.

Compare:

| Message | Understandable in three months? |
|---|---|
| `update` | No. Updated what? |
| `fix` | Barely. Which bug? |
| `fix: keep mobile nav from covering content` | Yes, and searchable |
| `feat: add dark mode toggle to homepage` | Yes, names the feature |

Keep the subject around 50 characters. Do not pack “also updated README, bumped dependencies, fixed three bugs” into one line. Split it. One commit, one purpose — that is what makes `git revert` and `git bisect` precise later.

For a body, run `git commit` without `-m`; the editor from Chapter 05 opens. Subject, blank line, body:

```
fix: keep mobile nav from covering content

At 375px the fixed nav is 64px tall but the content has no matching
top padding. Add padding-top to .content and a media query.
```

## Partial staging: two changes in one file

If `style.css` both changes spacing and adds dark mode, and you want to commit only spacing:

```bash
git add -p style.css
```

Git asks `Stage this hunk [y,n,q,a,d,e,?]?` for each hunk. `y` stages it, `n` skips it, `q` quits. If that feels fussy, stage the file and unstage with `git restore --staged`, then choose again. Beginners do not need perfect commit surgery; the habit of “one commit, one purpose” matters more.

## Check after committing

```bash
git status
# On branch main
# nothing to commit, working tree clean

git log --oneline
# 9c1d2e3 chore: ignore system and local environment files
# 7b2c4d5 style: add base typography
# 3f2a1bc chore: initialize personal homepage
```

If `git status` is not clean, something is uncommitted or `.gitignore` missed a temp file. Do not switch branches with a pile of unexplained changes; later chapters show why.

## Where beginners get burned

- **`git add .` without looking**: stages `node_modules`, `.env`, zip files. Check `git status --short` first, or use `git add -p`.
- **Messages like "update"**: useless in two weeks and useless in review.
- **Ten things in one commit**: cannot revert one without the others. Split.
- **Deleting a committed secret only from the working tree**: history still has it. Revoke and rewrite.
- **Expecting `git commit -am` to include new files**: `-a` only stages tracked files.
- **Committing in the wrong directory**: verify with `git rev-parse --show-toplevel`.

## One last look before committing

Make this a habit:

```bash
git diff --staged
git status --short
```

The first confirms the content about to be committed; the second catches missing new files or stray temp files. `git diff --staged --stat` shows only file names and line counts, handy before a larger commit.

If a debug `console.log` slipped in and the commit is not pushed, fix it and `git commit --amend --no-edit`. If it is pushed, do not amend; add a `fix:` commit instead (Chapter 13 explains why). Keep commits small but do not split into one commit per file for its own sake: "HTML, then CSS, then script" for one feature beats a giant confused commit, but a one-line comment does not deserve its own commit.

## Two things to remember

1. A commit contains the index; `git add` selects which changes get checkpointed.
2. Messages say what and why, one purpose per commit, and secrets/large files never enter Git.

## Next chapter

[Chapter 09: Read history and diffs to find the commit that broke something →](09-log-diff.md)

**Exercise**: [Exercise 1: Create your first repository](../exercises/exercise-1-create-repo.md) (Practice the local commits now; push in Chapter 14.)

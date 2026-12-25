# Reading History: Stop Saying "I Don't Know Who Changed This Line"

> **Layer**: Core main line (required) · Chapter 09 / 30 · Project: `my-site`
>
> **What this solves**: Use `git log`, `git diff`, and `git blame` to trace a commit, a file, or a line back to why it exists.
>
> **Continues from**: `my-site` has three commits. Commits are save points; this chapter teaches you how to inspect them.
>
> **Previous**: [The First Commit: Checkpoint `my-site` Instead of Dumping It in a Cloud Drive](08-add-commit.md)

Current history:

```bash
git log --oneline
```

```
9c1d2e3 chore: ignore system and local environment files
7b2c4d5 style: add base typography
3f2a1bc chore: initialize personal homepage
```

Plain `git log` prints hash, author, date, and full message — informative but noisy. These combinations cover daily use:

```bash
# one line per commit, with branches and tags
git log --oneline --decorate

# graph view of all branches
git log --oneline --graph --decorate --all

# last three commits
git log -n 3

# commits from the last two days
git log --since="2 days ago"

# one author
git log --author="wangzi5151"

# search commit messages
git log --grep="style"

# history of one file (keep the --)
git log --oneline -- style.css
```

Everything after `--` is a path, so a filename that matches a branch name is unambiguous. For renamed files add `--follow`.

## What one commit changed

`git show` means "show me this one commit":

```bash
git show 7b2c4d5
git show --stat HEAD
```

It prints author, date, message, then the diff. `--stat` shows only file names and line counts:

```
7b2c4d5 style: add base typography
 style.css | 8 ++++++++
 1 file changed, 8 insertions(+)
```

To read a file as it existed at an older commit:

```bash
git show HEAD~1:index.html
```

`HEAD~1` is one commit back, `HEAD^` too; `HEAD~2` is two back. On merge commits `~` follows the first parent while `^2` follows the second. That distinction matters after Chapter 11.

## Three diffs that people mix up

| Command | Compares | When to use |
|---|---|---|
| `git diff` | working tree vs index | changes not staged yet |
| `git diff --staged` | index vs latest commit | changes about to be committed |
| `git diff HEAD` | working tree vs latest commit | everything since the last commit |
| `git diff main feature` | tips of two branches | before merging |
| `git diff HEAD~1 HEAD` | previous commit vs current | net change of one commit |

The most common confusion: you edited a file and `git diff` prints nothing. You already ran `git add`; the change sits in the index. Use `git diff --staged`. The other one: the output is trapped in `less`; press `q` to exit.

Try it: change a heading, do not stage:

```bash
sed -i 's/Hello from my-site/Hello from my-site (test)/g' index.html
git diff
```

You see `-` and `+` lines. Undo the test:

```bash
git restore index.html
```

## Who touched this line: `git blame`

```bash
git blame index.html
```

Output:

```
3f2a1bc5 (wangzi5151 2026-12-25 10:12:00 +0800 1) <!doctype html>
3f2a1bc5 (wangzi5151 2026-12-25 10:12:00 +0800 2) <html lang="zh-CN">
```

Restrict to a range with `-L`:

```bash
git blame -L 10,14 index.html
```

`blame` is for context, not blame in the human sense. Take the hash and run `git show <hash>` to read the full change and message. Clear messages make this ten seconds instead of ten minutes — another reason Chapter 08 cares.

## Search history by content

When was this string added?

```bash
git log -S "dark-mode" --oneline
```

`-S` finds commits that added or removed that string (the "pickaxe"). `--grep` searches messages; `-G` with a regex searches diff content.

## Finding the commit that broke something

Suppose `my-site` suddenly looks wrong but was fine yesterday:

```bash
git bisect start
git bisect bad HEAD
git bisect good HEAD~5
```

Git checks out a commit in the middle. Open the page, mark `git bisect good` or `git bisect bad`, and repeat until the culprit appears. Finish with `git bisect reset`. Small, focused commits make this fast — Chapter 08 again.

## Where beginners get burned

- **`git log` appears frozen**: you are in a pager. Press `q`.
- **`git diff` prints nothing**: changes are staged. Use `git diff --staged`.
- **`git log style.css` errors or prints nothing**: missing `--`; Git reads `style.css` as a branch.
- **`git blame` shows only the latest edit**: that is its job. Follow the hash with `git show`, or use `git log -p --follow -- file`.
- **Treating `HEAD~1` as "previous commit" on merges**: merge commits have multiple parents; read the graph first.

## Smoother ways to look

Default `git log` is noisy; format ad hoc without changing global config:

```bash
git log --oneline --decorate --graph --all
git log -5 --stat
git log --name-only -3
git log --format="%h %ad %an %s" --date=short
git shortlog -sn
```

`shortlog -sn` counts commits per author, common in team retros. `--format` builds fields: `%h` short hash, `%ad` date, `%an` author, `%s` subject. Two diff options help too:

```bash
git diff --word-diff        # word-level instead of line-level
git diff --stat HEAD~3      # file change summary for the last three commits
```

If `git log` fills the screen, press `q` to leave the pager; `git --no-pager log -5` avoids it. Do not paste entire logs into issues; quote a few relevant lines or use `git show --stat <hash>`.

## Three-minute self-check

- `git diff` is working tree vs index; `--staged` is index vs latest commit.
- `git show <hash>` for one commit, `git blame` for a line, `log -S` for when a string appeared.
- The `--` in `git log -- file` is mandatory, or Git reads the file as a branch.
- Press `q` to leave the pager; the terminal is not frozen.
- Merge commits have multiple parents; `HEAD~1` and `HEAD^2` take different paths.

## Two common questions

**Why does `git diff` show nothing after my edit?** The change is already staged; use `git diff --staged` or `git diff HEAD`. If even `git status` shows nothing, check you are in the right folder/repo.

**How do I see only one person's commits from the last week?** Combine filters: `git log --author="Name" --since="1 week ago" --oneline`. `--author` matches name or email; `--since` accepts natural dates.

## One last piece of advice

Before digging, decide whether the question is "which commit changed this", "who changed this line", or "when did this string appear" — use `log -- path`, `blame`, and `log -S` respectively instead of one command for everything. Once you find a suspicious commit, read `git show` and the message for intent; if the message is poor, write yours better next time.

If you need the same format often, make it an alias (Chapter 05, B). Do not make shared team scripts depend on personal aliases; a copied script that errors wastes more time than typing a few extra characters.

Narrow history questions first: file, author, date, or keyword; then pick `log`, `blame`, or `show`. `--oneline --graph --all` is the overview; expand only when needed.

## Two things to remember

1. `git diff` is working tree, `--staged` is index, `HEAD` is both combined.
2. `blame` for a line, `show` for one commit, `log -S` for when a string appeared.

## Next chapter

[Chapter 10: Branching — add dark mode to `my-site` →](10-branching.md)

**Exercise**: [Exercise 9: Git stash in practice](../exercises/exercise-9-stash.md) (Do it alongside Chapter 13 on undo; for now get comfortable with `log` and `diff`.)

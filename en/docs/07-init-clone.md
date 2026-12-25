# Creating a Repository: From an Empty Folder to Day One of `my-site`

> **Layer**: Core main line (required) · Chapter 07 / 30 · Project: `my-site`
>
> **What this solves**: Turn an empty folder into a repository with `git init`, and copy an existing repo with `git clone`.
>
> **Continues from**: You know what Git stores. Now create `my-site` and learn the difference between starting fresh and cloning.
>
> **Previous**: [What Git Actually Stores: Three Trees, Four Objects, and a Pile of Pointers](06-how-git-works.md)

Pick a folder for code (create one if needed):

```bash
mkdir -p ~/code && cd ~/code
mkdir my-site && cd my-site
git init
```

Output looks like:

```
Initialized empty Git repository in /Users/you/code/my-site/.git/
```

If `.git` exists, it worked. The repo has no commits yet, so:

```bash
git log
# fatal: your current branch 'main' does not have any commits yet
```

That is normal. `git status` shows the branch and whether files are tracked:

```bash
git status
# On branch main
# No commits yet
# nothing to commit (create/copy files and use "git add" to track)
```

If your default branch says `master`, check `init.defaultBranch` from Chapter 05, or run `git init -b main`.

## Create the first files for `my-site`

A minimal homepage:

```bash
cat > index.html <<'EOF'
<!doctype html>
<html lang="en">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>My site</title>
</head>
<body>
  <h1>Hello from my-site</h1>
  <p>This site grows chapter by chapter.</p>
</body>
</html>
EOF
```

Check status:

```bash
git status
```

```
On branch main

No commits yet

Untracked files:
  (use "git add <file>..." to include in what will be committed)
        index.html

nothing added to commit but untracked files present (use "git add" to track)
```

`Untracked files` means Git sees the file but has not started tracking it. Chapter 08 runs `git add` and makes the first commit.

Look at what Git keeps inside:

```bash
ls -la
ls -la .git
```

`.git` contains at least `HEAD`, `config`, `description`, `hooks/`, `info/`, `objects/`, `refs/`. You rarely edit it by hand, but knowing history lives there explains why backups must include `.git`.

## `git init` vs `git clone`

| | `git init` | `git clone <url>` |
|---|---|---|
| Purpose | Turn an empty folder into a new repo | Copy an existing repo |
| History | Starts at zero | Copies every commit, branch, and tag |
| Remote | No `origin`; add it manually | Sets `origin` to the source URL |
| Typical use | Starting your own project | Joining a project or moving to a new machine |

`my-site` starts from zero, so use `init`. In Chapter 14 we create the GitHub remote and connect it. For now, see how `clone` feels. Clone a public repo into a temporary folder:

```bash
cd ~/code
git clone https://github.com/octocat/Hello-World.git hello-world-demo
```

Output:

```
Cloning into 'hello-world-demo'...
remote: Enumerating objects: 13, done.
remote: Total 13 (delta 2), reused 13 (delta 2), pack-reused 0
Receiving objects: 100% (13/13), done.
Resolving deltas: 100% (2/2), done.
```

Step inside:

```bash
cd hello-world-demo
git log --oneline
git remote -v
git branch -a
```

You see full history, `origin` pointing at the GitHub URL, and branches including `main` and `origin/main`. Chapter 14 explains these in detail. Delete the temp folder when done; do not change it.

Cloning with an SSH URL (`git@github.com:...`) requires the key from Chapter 04. For a public repo without SSH configured, HTTPS is simpler.

## Common errors

**`fatal: not a git repository (or any of the parent directories): .git`**: you are outside the repo. Check `pwd` and `cd` into the folder containing `.git`.

**`fatal: destination path 'my-site' already exists and is not an empty directory`**: clone target exists. Choose another name, or check what is inside before deleting anything.

**`warning: initializing an empty Git repository in the wrong directory`**: you ran `git init` inside another repo's subfolder. Check `git rev-parse --show-toplevel`; keep one `.git` per project.

**`hint: Using 'master' as the name for the initial branch`**: older Git default. Set `init.defaultBranch main`, or rename with `git branch -m main`.

**Running `git init` on your Desktop or home directory**: every file becomes part of the repo and `git status` takes forever. Always create a dedicated project folder first.

## Where beginners get burned

- **Initing on the Desktop**: suddenly thousands of files are untracked. Delete that `.git` — but verify the path first.
- **Expecting `git init` to commit files**: it only creates `.git`. The first commit is next chapter.
- **Sending the `.git` folder to someone**: they get full history, including old passwords or large blobs you wanted gone. Share via push/clone.
- **Nesting repos**: the outer repo treats the inner folder as ordinary files; operations interfere. Submodules have a proper way, covered in W4.

## Removing a repo, bare repos, and shallow clones

**Turn a repo back into a plain folder**: delete `.git`. Working files remain, but history, branches, and tags are gone. Check `pwd` first; do not delete the wrong `.git` on your Desktop.

**Bare repository**: `git init --bare project.git` has no working tree, only history, useful as a server-side repo or backup. Normal projects do not need one; GitHub already provides it.

**Shallow clone**: `git clone --depth 1 <url>` fetches only the latest commit. Fast and small, good for reading code or temporary CI builds; you lose full history and cannot rebase far back. Fetch the rest with `git fetch --unshallow`.

**Cloning into an existing folder**: `git clone` expects an empty target; if files exist, confirm no conflict or clone into a new folder and copy what you need. Never overwrite existing files blindly.

## Three-minute self-check

- `git init` only creates `.git`; it does not commit anything.
- `git clone` copies full history and sets the source as `origin`.
- Clone targets must be empty; otherwise "already exists and is not an empty directory".
- One `.git` per project; do not `init` inside a repo subfolder.
- Never `init` on the Desktop or home directory; `git status` will scan thousands of files.

## Two common questions

**After `git init` there is no `main` branch yet — normal?** With no commits, the branch is an unborn HEAD. `git status` says `On branch main`; `git log` says there are no commits. The branch appears after the first commit in Chapter 08.

**SSH or HTTPS for cloning?** Use SSH after Chapter 04; without it, or when only HTTPS passes the network, use HTTPS + token. Public repos clone anonymously over HTTPS, but pushing still needs credentials.

## One last piece of advice

After cloning someone else's repo, check `git remote -v` and `git branch -a` to confirm whether the default branch is `main` or `master` and that the URL is right. Never run `git init` inside a clone or delete files from `.git` to "clean space". If the repo is huge, run `git count-objects -v` to see whether history or working files dominate, then choose shallow clone or sparse checkout.

To read an open source project without contributing, a shallow clone plus `--filter=blob:none` saves space. For contributing or inspecting full history, a complete clone is safer. Do not cut corners on practice repos; incomplete clones cause many confusing errors.

## Two things to remember

1. `git init` creates an empty repository; `git clone` copies an existing one and configures `origin`.
2. Keep one `.git` per project, and never `init` on the Desktop or in your home directory.

## Next chapter

[Chapter 08: Staging and committing — the first commit of `my-site` →](08-add-commit.md)

**Exercise**: [Exercise 1: Create your first repository](../exercises/exercise-1-create-repo.md) (Not yet; wait until the push in Chapter 14.)

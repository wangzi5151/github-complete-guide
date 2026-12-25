# What Git Actually Stores: Three Trees, Four Objects, and a Pile of Pointers

> **Layer**: Core main line (required) · Chapter 06 / 30 · Project: `my-site`
>
> **What this solves**: Understand working tree, staging area, and repository, and see what a commit really contains.
>
> **Continues from**: Configuration is done. Before building `my-site`, open the hood for ten minutes so conflicts, reset, and rebase make sense instead of being memorized commands.
>
> **Previous**: [Git Configuration: Tell Git Who You Are, Then Patch the Usual Traps](05-git-config.md)

Many tutorials describe Git as "magic backups for files". Open the `.git` directory and there is surprisingly little: objects, refs, one index file, and config. Once these make sense, the three sections of `git status`, the modes of `git reset`, and the speed of branching all explain themselves.

## Working tree, staging area, repository

Remember three places:

```
Working tree            the files you edit
    │  git add
    ▼
Staging area (index)    .git/index, the manifest for the next commit
    │  git commit
    ▼
Repository              commit history inside .git/objects
```

The working tree is your folder. The staging area (index) is a snapshot manifest of "what the next commit includes", which is why one commit can contain only part of your changes. The repository stores every commit and every version. `git status` compares all three:

```
Changes not staged for commit:   working tree vs index differs
Changes to be committed:         index vs repository has something new
Untracked files:                 in working tree, not in index or repository
```

## Four objects: blob, tree, commit, tag

Git stores four kinds of objects under `.git/objects`, named by the SHA-1 (or SHA-256 in new repos) of their content:

- **blob**: one file's content. It stores content only, not the filename.
- **tree**: one directory. It maps filenames and permissions to blobs or subtrees.
- **commit**: one commit. Root tree, author, time, message, parent commit.
- **tag**: an annotated tag, a named pointer with a message. Chapter 25 uses these.

Make a practice repo and look inside:

```bash
mkdir git-internals && cd git-internals
git init
echo "hello" > a.txt
git add a.txt
git commit -m "first"
```

Then inspect the latest commit:

```bash
git cat-file -p HEAD
```

Roughly:

```
tree 4b825dc642cb6eb9a060e54bf8d69288fbee4904
author wangzi5151 <12345678+wangzi5151@users.noreply.github.com> 1766540000 +0800
committer wangzi5151 <12345678+wangzi5151@users.noreply.github.com> 1766540000 +0800

first
```

Follow the tree:

```bash
git cat-file -p HEAD^{tree}
# 100644 blob ce013625030ba8dba906f756967f9e9ca394464a    a.txt

git cat-file -p HEAD^{tree} | awk '{print $3}' | xargs git cat-file -p
# hello
```

A commit points to a tree, a tree points to blobs. There is no "diff file": every commit is a complete tree, and unchanged files reuse the same blob. That is why branching is instant — a branch is a line pointing at a commit, not a copy of the directory.

## Refs and HEAD

`.git/refs/heads/main` contains a 40-character hash pointing at the latest commit on that branch:

```bash
cat .git/refs/heads/main
git rev-parse HEAD
git symbolic-ref HEAD
```

`HEAD` usually contains `ref: refs/heads/main`, meaning "I am on the main branch". If HEAD contains a raw hash you are in detached HEAD state, often after checking out an old commit or a tag. Commits made there belong to no branch; create a branch before changing anything.

Branches, tags, and remote-tracking branches are all refs. They are cheap, which is why Git encourages many short-lived branches.

## Why Git feels instant

1. **Local**: commits, log, and branch switching do not touch the network.
2. **Content-addressed**: identical content is stored once, so renaming does not duplicate data.
3. **Snapshot reuse**: trees reuse unchanged blobs.
4. **Packfiles**: over time loose objects get compressed into packs. `git count-objects -v` shows `count`, `size-pack`, and friends.

`git gc` repacks loose objects. It usually runs automatically; no need to do it daily.

## Where beginners get burned

- **Deleting or hand-editing `.git`**: remove `.git` and the working files survive, but all history is gone. The repo becomes an ordinary folder.
- **Thinking a branch is a folder copy**: it is a pointer to a commit. Deleting the branch removes the pointer; objects remain until garbage collection.
- **Expecting commits to be editable**: commit objects are immutable. `--amend` creates a new commit and moves the ref; the old one stays in the reflog for a while.
- **Committing without `git add`**: commits take the index, not the working tree. `git commit -a` auto-stages tracked files only; new files still need `git add`.
- **Committing in detached HEAD**: after switching back to main the work seems lost; `git reflog` recovers it. Chapter 13 covers this.

## Checksums and object corruption

Git hashes content. Change one byte and the hash changes completely, so historical objects cannot be silently tampered with. Check repository integrity manually:

```bash
git fsck --full
git cat-file -t HEAD          # commit
git cat-file -t HEAD^{tree}   # tree
git cat-file -t HEAD:index.html  # blob
```

`git fsck` reporting dangling commits is not necessarily bad — reset or rebase leaves old objects that the reflog still references. Missing blobs are real corruption. Another overlooked detail: many small files under `.git/objects` make `ls` slow; Git packs automatically, and you can run `git gc`. After packing, `git count-objects -v` shows `in-pack` growing and `count` shrinking, which is normal.

## Three-minute self-check

- `git add` writes the index; `git commit` freezes the index into a commit.
- A commit points to a tree, a tree points to blobs; filenames live in trees, not blobs.
- A branch is a ref to a commit, which is why creating and switching is fast.
- HEAD points to the current branch; a raw hash means detached HEAD.
- Deleting `.git` wipes all history. Working files remain, but that is not "recovering the repo".

## Two common questions

**Why did `git commit` not include the file I just edited?** Commits take the index. Editing the working tree without `git add` leaves the change in `Changes not staged` or `Untracked`.

**Can I delete `.git` and start over?** Yes, but all history disappears while working files remain. Fine for a ruined practice repo, never for real work. To keep history, `git clone` or back up `.git` first.

## One last piece of advice

The object model pays off when debugging: `fatal: bad object` usually means corruption or an incomplete repo, while `dangling commit` is usually a recoverable leftover from reset/rebase. Run `git fsck`, inspect with `git cat-file` and `reflog`, and do not rush to re-clone. Re-cloning fixes sync issues but loses unpushed local commits, so back up first.

Remember: Git is fast because operations are local and content is shared, not because of magic. That explains instant branch switching and tells you what to check when `.git` grows: `git count-objects -v` first, then decide between `gc` and purging large-file history.

## Two things to remember

1. A commit is a root tree plus parent, author, and message; a branch is just a pointer to a commit.
2. `git add` puts working-tree content into the index; `git commit` freezes the index. Unstaged changes do not go in.

## Next chapter

[Chapter 07: Create the `my-site` repository and clone it →](07-init-clone.md)

**Exercise**: [Exercise 10: Interactive rebase in practice](../exercises/exercise-10-interactive-rebase.md) (History editing makes more sense after this; do it after Chapter 11.)

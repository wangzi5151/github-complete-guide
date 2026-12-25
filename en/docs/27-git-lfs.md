# Large Files: One 142 MB Image Is Enough to Choke Your Repo

> **Layer**: Core main line (required) · Chapter 27 / 30 · Project: `my-site`
>
> **What this solves**: Know when Git LFS fits, track and commit large files, and migrate history without bloating the repo.
>
> **Continues from**: v1.0 shipped. Now you want a high-resolution cover image or a demo video, and plain Git refuses.
>
> **Previous**: [GitHub CLI (`gh`): Bring Web Operations Back to the Terminal](26-github-cli.md)

Start with the real error. Add `assets/hero.psd` (142 MB), commit, push:

```
remote: Resolving deltas: 100% (1/1), done.
remote: error: Trace: 8f2c1a...
remote: error: See https://gh.io/lfs for more information.
remote: error: File assets/hero.psd is 142.00 MB; this exceeds GitHub's file size limit of 100.00 MB
remote: error: GH001: Large files detected. You may want to try Git Large File Storage - https://git-lfs.github.com
To github.com:YOUR_USERNAME/my-site.git
 ! [remote rejected] main -> main (pre-receive hook declined)
error: failed to push some refs to 'git@github.com:YOUR_USERNAME/my-site.git'
```

Git stores every version of every file forever inside `.git`. A 100 MB file changed ten times is 1 GB, and every clone downloads all of it. GitHub rejects single files over 100 MB, warns above 50 MB, and flags repos that stay huge. Git LFS (Large File Storage) stores a tiny pointer in the repo and the real content in LFS storage, downloaded on checkout.

## Install and enable

```bash
git lfs install
# Updated Git hooks.
# Git LFS initialized.
```

Run once per machine. Check version:

```bash
git lfs version
```

Tell LFS which files to manage:

```bash
git lfs track "*.psd" "*.mp4" "assets/*.png"
```

This creates or updates `.gitattributes` at the repo root:

```
*.psd filter=lfs diff=lfs merge=lfs -text
*.mp4 filter=lfs diff=lfs merge=lfs -text
assets/*.png filter=lfs diff=lfs merge=lfs -text
```

**Commit `.gitattributes` too**, or clones do not know the rules. Order:

```bash
git add .gitattributes
git add assets/hero.psd assets/demo.mp4
git commit -m "assets: add hero image and demo video via LFS"
git push
```

Push uploads LFS objects:

```
Uploading LFS objects: 100% (2/2), 152 MB | 12 MB/s, done.
```

List tracked files:

```bash
git lfs ls-files
# 3e4f5a6b * assets/hero.psd
# 7c8d9e0f * assets/demo.mp4
```

Open one to see the pointer:

```bash
cat assets/hero.psd
# version https://git-lfs.github.com/spec/v1
# oid sha256:...
# size 148897792
```

The pointer is a hundred-odd bytes. The binary lives under the `oid` in LFS storage.

## Already committed a large file

Deleting and committing again does not remove it from history. Rewrite history:

```bash
git lfs migrate info
git lfs migrate import --include="*.psd,*.mp4" --everything
git push --force-with-lease
```

`--everything` covers all branches and tags; `--force-with-lease` overwrites the remote. **This rewrites history**, so coordinate with the team: everyone must re-clone or reset afterward. Back up first, or test on a small branch.

If GitHub already rejected the push, nothing reached the remote yet: run `git lfs migrate import --include="assets/hero.psd"` on current history, then push. If the file is staged but not committed, `git reset` and re-add under LFS instead.

## Cloning and CI

Anyone cloning an LFS repo needs `git-lfs` installed; otherwise they get pointer files (tiny text), not real images. If files are missing:

```bash
git lfs pull
git lfs fetch --all
```

In CI, configure checkout:

```yaml
- uses: actions/checkout@v7
  with:
    lfs: true
```

Without it, builds see pointers and image processing says "not a valid PNG". For Pages, make sure the deployed artifact has real files: use `lfs: true`, or keep small display images (tens of KB) in plain Git. They do not need LFS.

## Quotas and alternatives

Free GitHub accounts have limited LFS storage and monthly bandwidth (at time of writing, 1 GB storage and 1 GB/month; check GitHub billing). One 142 MB PSD plus a few revisions burns through it. Ask first: does this file belong in version control?

Alternatives:

- **Release assets**: release zips, installers, demo videos go under Release Assets; not in Git history, up to 2 GB per file.
- **Object storage/CDN**: images and video in S3, Cloudflare R2, etc.; the repo stores URLs.
- **Compress and resize**: homepage images as WebP at a few hundred KB; do not ship camera originals.
- **Link design sources**: keep PSD/Figma files in design tools or cloud drives; commit exported images.

For `my-site`: compress display images under 200 KB into plain Git; keep source files and video out; use LFS only when truly needed.

## Common errors

**`git: 'lfs' is not a git command`**: not installed. macOS `brew install git-lfs`, Ubuntu `sudo apt install git-lfs`, Windows re-run the installer or `winget install GitHub.GitLFS`.

**`This repository is over its data quota`**: LFS quota exhausted. Remove unneeded large files with history migration or buy a data pack.

**`Encountered 1 file(s) that should have been tracked by Git LFS`**: `.gitattributes` was added after staging. `git add --renormalize .` or re-add.

**Files are pointer text after clone**: LFS missing or objects not fetched. Install it and `git lfs pull`.

**CI reports corrupt images**: checkout lacked `lfs: true`.

## Where beginners get burned

- **Committing first, thinking about LFS later**: history already has it; migration plus force push. Configure `.gitattributes` first.
- **Committing the large file but not `.gitattributes`**: clones miss the rules.
- **Using LFS as a cloud drive**: quotas are smaller than expected; video and source files fit Release assets or external storage better.
- **Force-pushing rewritten history without telling the team**: everyone must re-sync.
- **Putting a 50 MB PNG in plain Git**: below the 100 MB limit, but clones and Pages builds get slow. Compress.

## Two common questions

**How do I know a file is an LFS pointer?** Open it: does it start with `version https://git-lfs.github.com/spec/v1`? Or run `git lfs ls-files` to list tracked files.

**Can I convert LFS back to plain Git?** Yes but painfully: `git lfs migrate export` rewrites history to restore real files, and you must check the 100 MB limit. Worth it only when a small file was tracked by mistake. More often, move files to Release assets or external storage and purge history.

## One last piece of advice

Before LFS, ask whether the file belongs in version control at all: build outputs, video, and design sources usually do not; compressed display images fit plain Git. LFS solves "large files that must be versioned", not free cloud storage. Commit `.gitattributes` and document in CONTRIBUTING that clones need Git LFS installed, or newcomers get a folder of pointer files.

One last reminder: install Git LFS before cloning an LFS repo, set `lfs: true` in CI checkout, and confirm build artifacts contain real files, not pointers, before Pages deploy. Write these three in the README.

LFS files preview on the web, but source archives may contain pointers. Before sending a zip, run `git lfs pull` and check file sizes inside.

## Two things to remember

1. Large files: `git lfs track` and commit `.gitattributes`; the repo stores pointers, LFS stores content.
2. Compress display images; source files and video belong in Release assets or external storage, not unlimited LFS.

## Next chapter

[Chapter 28: Security and permissions — think before a secret leaks →](28-security-permissions.md)

**Exercise**: [Exercise 29: Git LFS large file workflow](../exercises/exercise-29-git-lfs-workflow.md) (Ready now; covers tracking, committing, cloning, and migration.)

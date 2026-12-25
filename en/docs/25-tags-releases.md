# Tags and Releases: Stamp `my-site` v1.0.0

> **Layer**: Core main line (required) · Chapter 25 / 30 · Project: `my-site`
>
> **What this solves**: Create annotated tags, publish a GitHub Release, and understand why published tags must not move.
>
> **Continues from**: The workflow is set. Now ship `my-site` v1.0 by that workflow.
>
> **Previous**: [Git Workflows: Do Not Copy a Big Company, Choose for Your Team](24-git-workflow.md)

Commit hashes are accurate but unreadable. A tag gives a commit a human name, usually a version like `v1.0.0`. Two kinds:

- **Lightweight** (`git tag v1.0.0`): a ref pointing at a commit, nothing more.
- **Annotated** (`git tag -a v1.0.0 -m "..."`): an object with author, date, and message.

Use annotated tags for releases so you know who tagged it and why. In `my-site`, confirm main is current and CI green:

```bash
git switch main
git pull --ff-only
git log --oneline -5
```

Tag it:

```bash
git tag -a v1.0.0 -m "my-site v1.0.0: homepage, dark mode, about section, Pages deployment"
git tag -n
```

`git tag -n` lists tags and messages. See which commit it points at:

```bash
git show v1.0.0 --stat
```

It starts with `tag v1.0.0`, `Tagger: ...`, date, and message, then the commit.

## Push tags explicitly

**Tags do not go out with a normal `git push`**:

```bash
git push origin v1.0.0
```

Output:

```
To github.com:YOUR_USERNAME/my-site.git
 * [new tag]         v1.0.0 -> v1.0.0
```

Push several with `git push origin v1.0.0 v1.0.1`, or `git push --tags`. `--tags` pushes every local tag, including experimental ones, so naming the tag is safer.

## Write a Release on GitHub

A tag is a Git marker; a **Release** is GitHub's page on top of a tag with notes, binary assets, and source archives. It shows in the repo sidebar and the Releases list.

Path: **Releases → Draft a new release**.

- **Choose a tag**: select `v1.0.0` (or type a new one and let GitHub create it).
- **Release title**: `my-site v1.0.0`.
- **Describe this release**: Added / Changed / Fixed.
- **Attach binaries**: a static site needs none; GitHub provides source zip/tar.gz automatically.
- **Set as pre-release**: for betas; leave off for stable.
- **Set as the latest release**: on for stable.

Example notes:

```markdown
## Added

- Homepage and base typography
- Dark mode toggle persisted in localStorage (#1)
- About section (#2)

## Changed

- Deployed to GitHub Pages
- CI checks local links

## Fixed

- Theme lost after refresh
- Content overflow on mobile widths
```

Click **Publish release**. The repo sidebar shows v1.0.0. Merely pushing to main does not create a Release; publishing is the explicit "this version exists" step.

## Generate notes with `gh`

If commits follow Conventional Commits, GitHub can group PRs and commits:

```bash
gh release create v1.0.0 --generate-notes --title "my-site v1.0.0"
```

`--generate-notes` drafts categories from changes since the last tag; edit in the browser before publishing if needed. Or provide a file:

```bash
gh release create v1.0.0 --notes-file RELEASE_NOTES.md
```

## Publish automatically on tag push

`.github/workflows/release.yml`:

```yaml
name: Release

on:
  push:
    tags:
      - "v*"

permissions:
  contents: write

jobs:
  release:
    runs-on: ubuntu-latest
    steps:
      - name: Checkout
        uses: actions/checkout@v7
        with:
          fetch-depth: 0

      - name: Create GitHub Release
        env:
          GH_TOKEN: ${{ secrets.GITHUB_TOKEN }}
        run: gh release create "${{ github.ref_name }}" --generate-notes
```

`fetch-depth: 0` gets full history for accurate notes. The workflow listens only to `v*` tags, not ordinary pushes. `contents: write` is the minimum needed to create a Release.

## Rule: do not move a published tag

A tag points at a commit; once pushed and fetched by others, treat it as immutable. Do not:

```bash
# Wrong: delete and re-create a published v1.0.0
git tag -d v1.0.0
git push origin :refs/tags/v1.0.0
git tag -a v1.0.0 -m "redo" <other-commit>
git push origin v1.0.0
```

Other clones and CI caches still point the same version at the old commit. One version, two codebases, unreproducible builds. Ship `v1.0.1` instead.

Deleting an unpublished local tag is fine:

```bash
git tag -d v1.0.0-beta
git push origin :refs/tags/v1.0.0-beta   # delete remote tag
```

But published tags only move with an explicit team decision.

## Version numbers

Semantic Versioning `MAJOR.MINOR.PATCH`:

- incompatible change: `v2.0.0`
- backwards-compatible feature: `v1.1.0`
- fix: `v1.0.1`
- pre-release: `v1.1.0-rc.1`, mark pre-release in the Release

Use a consistent `v` prefix. Mixing `1.0.0` and `v1.0.0` breaks sorting and tag matching in Actions.

## Where beginners get burned

- **Tag without Release**: users see no notes; only developers know the version.
- **Forgot to push the tag**: exists locally, missing on GitHub.
- **Tag on the wrong commit**: check `git show v1.0.0 --stat` before publishing; delete and retag only if unpublished.
- **Moving published tags**: breaks reproducibility.
- **Secrets or internal info in Release notes**: releases are public.
- **Holding everything for one big version**: ship small versions so problems map to a change set.

## Two common questions

**Why is the tag missing on GitHub after `git push`?** A normal push does not push tags. Run `git push origin v1.0.0`. Confirm locally with `git tag -n` and remotely with `git ls-remote --tags origin`.

**Must a Release and tag exist together?** A Release can use an existing tag or create one during publishing, but without a tag there is no fixed commit. Prefer tagging and pushing first, then creating the Release.

**Annotated vs lightweight tag?** A lightweight tag is just a ref with no author, date, or message. An annotated tag is an object with tagger, date, message, and optional signature. Releases use annotated tags; temporary local marks can be lightweight.

## One last piece of advice

Release notes are for users, not for Git. Lead with what is new, what is fixed, and what is incompatible; then add upgrade steps and known issues. Pasting the commit list is useless to readers. Before each release confirm main CI is green, the working tree is clean, and the tag points at the same commit the Release page describes.

Finally, "Latest release" points only at the release you mark; do not mark pre-releases as latest or users download betas by default. Release notes can be edited, but never move the commit the tag points at.

After publishing, verify the source archive downloads and the tag matches CI records. If users report a bad installer, confirm they downloaded latest before cutting a patch.

## Two things to remember

1. Release with annotated tags `git tag -a vX.Y.Z -m "..."` and explicitly `git push origin vX.Y.Z`.
2. A Release is a tag plus notes and assets; published tags do not move, problems get a new patch version.

## Next chapter

[Chapter 26: Use `gh` to connect Issues, PRs, Actions, and Releases from the terminal →](26-github-cli.md)

**Exercise**: [Exercise 15: Release management in practice](../exercises/exercise-15-release-management.md) (Ready now; Exercise 38 automates releases with Actions.)

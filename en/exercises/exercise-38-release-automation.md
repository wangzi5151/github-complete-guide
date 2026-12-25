# Exercise 38: Automate GitHub Releases with Actions

> **Related chapter**: [Tags and Releases: Stamp `my-site` v1.0.0](../docs/25-tags-releases.md) · **When to do it**: after that chapter

## Goal

Use a version tag to trigger GitHub Actions, create a GitHub Release, and attach a checksum for the source archive.

## 1. Create the release workflow

Create `.github/workflows/release.yml`:

```yaml
name: Release

on:
  push:
    tags: ["v*.*.*"]

permissions:
  contents: write

jobs:
  release:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v7
        with:
          fetch-depth: 0
      - name: Create source archive and checksum
        run: |
          git archive --format=tar.gz --prefix="${GITHUB_REPOSITORY##*/}/" \
            -o "${GITHUB_REPOSITORY##*/}-${GITHUB_REF_NAME}.tar.gz" "$GITHUB_SHA"
          sha256sum "${GITHUB_REPOSITORY##*/}-${GITHUB_REF_NAME}.tar.gz" \
            > "${GITHUB_REPOSITORY##*/}-${GITHUB_REF_NAME}.tar.gz.sha256"
      - name: Publish GitHub Release
        env:
          GH_TOKEN: ${{ github.token }}
          GH_REPO: ${{ github.repository }}
          TAG: ${{ github.ref_name }}
        run: |
          gh release create "$TAG" \
            "${GITHUB_REPOSITORY##*/}-${TAG}.tar.gz" \
            "${GITHUB_REPOSITORY##*/}-${TAG}.tar.gz.sha256" \
            --generate-notes --verify-tag
```

## 2. Create and push a version tag

First, make sure reviewed changes have been merged into the default branch:

```bash
git switch main
git pull --ff-only
git tag -a v1.0.0 -m "Release v1.0.0"
git push origin v1.0.0
```

Pushing the tag triggers the workflow. Check its status and the release page:

```bash
gh run list --workflow release.yml --limit 5
gh release view v1.0.0
```

## 3. Verify the downloaded file

Download the `.tar.gz` and `.sha256` files from the Release page, then run this on Linux or macOS:

```bash
sha256sum --check REPOSITORY-v1.0.0.tar.gz.sha256
```

If `sha256sum` is unavailable, macOS can use `shasum -a 256 -c REPOSITORY-v1.0.0.tar.gz.sha256`.

## Completion criteria

- [ ] The workflow succeeds after pushing the `v1.0.0` tag
- [ ] The Release page shows automatically generated release notes
- [ ] The release includes the source archive and SHA-256 file
- [ ] The checksum verification passes

## Notes

Create tags only from reviewed commits. Do not overwrite a published tag; use a new patch version, such as `v1.0.1`, to correct a release.

---

<!-- ex-nav -->
**Previous exercise**: [Exercise 37: Dependabot Updates with Safe Auto-Merge](exercise-37-dependabot-automerge.md) · **Next exercise**: [Exercise 39: Complete the RepoPulse Open Source Capstone](exercise-39-open-source-capstone.md)

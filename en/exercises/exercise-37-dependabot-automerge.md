# Exercise 37: Dependabot Updates with Safe Auto-Merge

> **Related chapter**: [Security and Permissions: Deleting the File Is Too Late](../docs/28-security-permissions.md) · **When to do it**: after that chapter

## Goal

Configure Dependabot to check for dependency updates, validate patch updates with CI, and merge them automatically after required checks pass.

## Prerequisites

- A GitHub repository
- CI checks configured on the default branch
- Repository settings allow Actions to create pull requests and allow auto-merge

## 1. Add Dependabot configuration

Create `.github/dependabot.yml`. This example uses npm. Replace `package-ecosystem` and `directory` for a different ecosystem.

```yaml
version: 2
updates:
  - package-ecosystem: npm
    directory: "/"
    schedule:
      interval: weekly
      day: monday
      time: "09:00"
      timezone: Asia/Shanghai
    open-pull-requests-limit: 5
    groups:
      npm-patch:
        update-types:
          - patch
    labels:
      - dependencies
```

## 2. Add the auto-merge workflow

Create `.github/workflows/dependabot-auto-merge.yml`:

```yaml
name: Dependabot safe auto-merge

on:
  pull_request:
    types: [opened, synchronize, reopened]

permissions:
  contents: write
  pull-requests: write

jobs:
  enable-auto-merge:
    if: github.actor == 'dependabot[bot]'
    runs-on: ubuntu-latest
    steps:
      - name: Read Dependabot update metadata
        id: metadata
        uses: dependabot/fetch-metadata@v3
        with:
          github-token: ${{ secrets.GITHUB_TOKEN }}
      - name: Enable auto-merge for patch updates
        if: steps.metadata.outputs.update-type == 'version-update:semver-patch'
        env:
          GH_TOKEN: ${{ github.token }}
          GH_REPO: ${{ github.repository }}
          PR_URL: ${{ github.event.pull_request.html_url }}
        run: |
          gh pr merge "$PR_URL" --auto --squash
```

The repository must also have required status checks. Auto-merge completes only after those checks pass; minor and major upgrades still need human review.

## 3. Verify the configuration

```bash
git add .github/dependabot.yml .github/workflows/dependabot-auto-merge.yml
git commit -m "ci: configure safe Dependabot updates"
git push
```

In **Settings → Actions → General**, allow Actions to create pull requests. In **Settings → General → Pull Requests**, enable Allow auto-merge. Then inspect a Dependabot PR, its checks, and its merge status.

## Completion criteria

- [ ] Dependabot recognizes the configuration
- [ ] At least one dependency update PR runs CI
- [ ] A patch update can auto-merge after required checks pass
- [ ] Non-patch updates are not auto-merged

## Security note

Before auto-merging dependency updates, make sure CI covers builds and important tests. Do not auto-merge every dependency update without conditions.

---

<!-- ex-nav -->
**Previous exercise**: [Exercise 36: Public Acceptance Testing for a GitHub Pages Detail Page](exercise-36-pages-public-acceptance.md) · **Next exercise**: [Exercise 38: Automate GitHub Releases with Actions](exercise-38-release-automation.md)

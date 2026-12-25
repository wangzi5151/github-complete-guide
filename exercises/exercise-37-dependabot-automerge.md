# 练习 37：配置 Dependabot 并安全合并补丁更新

> **对应章节**：[安全与权限：密钥泄露之后，删文件已经晚了](../docs/28-security-permissions.md) · **建议时机**：读完这一章再做

## 目标

让 Dependabot 定期检查依赖更新，通过 CI 验证补丁版本更新，并在检查通过后自动合并。

## 前置条件

- 一个 GitHub 仓库
- 仓库默认分支已配置 CI 检查
- 仓库设置中允许 Actions 创建 Pull Request，并允许自动合并

## 1. 添加 Dependabot 配置

创建 `.github/dependabot.yml`。下面以 npm 为例；如果项目使用其他生态，替换 `package-ecosystem` 和 `directory`。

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

## 2. 添加自动合并工作流

创建 `.github/workflows/dependabot-auto-merge.yml`：

```yaml
name: Dependabot safe auto-merge

on:
  pull_request:
    types: [opened, synchronize, reopened]

permissions:
  contents: write
  # Dependabot metadata action reads the PR details.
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

仓库还必须有 Required status checks。自动合并只会在这些检查通过后完成；小版本和大版本升级仍需要人工审查。

## 3. 验证配置

```bash
git add .github/dependabot.yml .github/workflows/dependabot-auto-merge.yml
git commit -m "ci: configure safe Dependabot updates"
git push
```

在仓库 **Settings → Actions → General** 中启用允许 Actions 创建 Pull Request；在 **Settings → General → Pull Requests** 中启用 Allow auto-merge。然后检查 Dependabot 创建的 PR、检查结果和合并状态。

## 完成标准

- [ ] Dependabot 配置被识别
- [ ] 至少一个依赖更新 PR 运行了 CI
- [ ] 补丁更新通过必需检查后可以自动合并
- [ ] 非补丁更新没有被自动合并

## 安全提示

自动合并依赖升级前，先确保 CI 覆盖构建和关键测试。不要对所有依赖更新无条件自动合并。

---

<!-- ex-nav -->
**上一个练习**：[练习 36：GitHub Pages 静态详情页公网验收](exercise-36-pages-public-acceptance.md) · **下一个练习**：[练习 38：用 GitHub Actions 自动生成版本发布](exercise-38-release-automation.md)

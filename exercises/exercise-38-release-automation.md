# 练习 38：用 GitHub Actions 自动生成版本发布

> **对应章节**：[标签与发布：给 `my-site` 打上 v1.0.0](../docs/25-tags-releases.md) · **建议时机**：读完这一章再做

## 目标

通过推送版本标签触发 GitHub Actions，自动生成 GitHub Release，并附上可校验的源码归档校验和。

## 1. 创建发布工作流

创建 `.github/workflows/release.yml`：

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

## 2. 创建并推送版本标签

先确保默认分支上的变更已审查并合并：

```bash
git switch main
git pull --ff-only
git tag -a v1.0.0 -m "Release v1.0.0"
git push origin v1.0.0
```

推送标签会触发工作流。查看运行状态和发布页面：

```bash
gh run list --workflow release.yml --limit 5
gh release view v1.0.0
```

## 3. 校验下载文件

在 Release 页面下载 `.tar.gz` 与 `.sha256` 文件，然后在 Linux 或 macOS 终端运行：

```bash
sha256sum --check REPOSITORY-v1.0.0.tar.gz.sha256
```

如果平台没有 `sha256sum`，macOS 可使用 `shasum -a 256 -c REPOSITORY-v1.0.0.tar.gz.sha256`。

## 完成标准

- [ ] 推送 `v1.0.0` 标签后工作流成功
- [ ] Release 页面显示自动生成的发布说明
- [ ] Release 附件包含源码归档和 SHA-256 文件
- [ ] 校验和检查通过

## 注意事项

只从已经审查的提交创建版本标签。不要覆盖已发布的标签；修正发布内容时请使用新的补丁版本号，例如 `v1.0.1`。

---

<!-- ex-nav -->
**上一个练习**：[练习 37：配置 Dependabot 并安全合并补丁更新](exercise-37-dependabot-automerge.md) · **下一个练习**：[练习 39：完成 RepoPulse 开源毕业项目](exercise-39-open-source-capstone.md)

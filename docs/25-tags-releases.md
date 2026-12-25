# 标签与发布：给 `my-site` 打上 v1.0.0

> **层次**：核心主线（必读） · 第 25 章 / 30 · 项目：`my-site`
>
> **这一章解决**：创建带注释的标签，发布 GitHub Release，并知道为什么已发布的标签不能随便移动。
>
> **接着上一章**：工作流定好了。现在按流程把 `my-site` 的 v1.0 正式发出去。
>
> **上一篇**：[Git 工作流：别照抄大厂，按团队规模选一条](24-git-workflow.md)

提交哈希像身份证号，准确但没人记得住。标签（tag）是给某个提交起一个人类可读的名字，通常是版本号 `v1.0.0`。Git 标签分两种：

- **轻量标签**（`git tag v1.0.0`）：只是指向提交的引用，没有额外信息。
- **附注标签**（`git tag -a v1.0.0 -m "..."`）：带作者、日期、说明，是一个独立对象。

发布版本应该用附注标签，方便以后知道谁打的、为什么打。在 `my-site` 里，先确认 main 是最新且 CI 通过：

```bash
git switch main
git pull --ff-only
git log --oneline -5
```

然后打标签：

```bash
git tag -a v1.0.0 -m "my-site v1.0.0: 首页、深色模式、关于区块、Pages 部署"
git tag -n
```

`git tag -n` 会列出标签和说明。查看标签指向哪个提交：

```bash
git show v1.0.0 --stat
```

输出开头会显示 `tag v1.0.0`、`Tagger: ...`、日期和说明，然后才是提交内容。

## 推送标签

**标签不会随 `git push` 自动推送**，要显式推：

```bash
git push origin v1.0.0
```

输出：

```
To github.com:你的用户名/my-site.git
 * [new tag]         v1.0.0 -> v1.0.0
```

一次推多个标签用 `git push origin v1.0.0 v1.0.1`，或者 `git push --tags`。`--tags` 会把本地所有标签推上去，如果本地有实验性的临时标签，容易误推，所以更推荐指定标签名。

## 在 GitHub 上写 Release

标签只是 Git 的标记；**Release** 是 GitHub 在标签基础上加的发布页面，包含说明、二进制附件、源码归档，还会出现在仓库首页右侧的 Releases 列表里。

路径：仓库 **Releases → Draft a new release**。

- **Choose a tag**：选 `v1.0.0`（如果还没推标签，可以在这里输入新标签名，GitHub 会帮你建）。
- **Release title**：`my-site v1.0.0`。
- **Describe this release**：写变更说明，按 Added / Changed / Fixed 分类。
- **Attach binaries**：静态站点不需要上传 zip，GitHub 会自动提供 “Source code (zip/tar.gz)”。
- **Set as pre-release**：测试版勾上，正式版不勾。
- **Set as the latest release**：正式发布勾上。

一个简短的 Release Notes 例子：

```markdown
## Added

- 首页与基础排版
- 深色模式开关，选择保存到 localStorage (#1)
- 关于我区块 (#2)

## Changed

- 部署到 GitHub Pages
- CI 自动检查本地链接

## Fixed

- 刷新页面后主题丢失
- 移动端宽度下正文溢出
```

点 **Publish release**。仓库主页右侧会出现 v1.0.0，标签页也能看到。发布到 `main` 的推送不会自动生成 Release，这一步是显式的“宣布版本”。

## 用 `gh` 自动生成说明

如果提交遵循 Conventional Commits，GitHub 能按 PR/提交自动归类：

```bash
gh release create v1.0.0 --generate-notes --title "my-site v1.0.0"
```

`--generate-notes` 会拉取自上一个标签以来的 PR 和提交，生成分类草稿，发布前还能在网页上改。也可以手动指定 notes 文件：

```bash
gh release create v1.0.0 --notes-file RELEASE_NOTES.md
```

## 用 Actions 在打标签时自动发布

`.github/workflows/release.yml`：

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

`fetch-depth: 0` 是为了拿到完整历史，生成准确的 notes。这个工作流只监听 `v*` 标签，不会在普通 push 时触发。`contents: write` 是创建 Release 所需的最小权限。

## 标签的规则：发布后不要移动

标签指向某个提交，一旦推送到远程并被别人拉取，就当作不可变。不要：

```bash
# 错误示范：发布后把 v1.0.0 删了重打
git tag -d v1.0.0
git push origin :refs/tags/v1.0.0
git tag -a v1.0.0 -m "重打" <另一个提交>
git push origin v1.0.0
```

别人本地和 CI 缓存里的 `v1.0.0` 指向旧提交，你的是新提交，同一个版本号两套代码，构建结果不可复现。发现版本有问题，应该发 `v1.0.1` 修复，而不是改旧标签。

删除未发布的本地标签可以：

```bash
git tag -d v1.0.0-beta
git push origin :refs/tags/v1.0.0-beta   # 删除远程标签
```

但已公开发布的标签，除非团队明确决定，否则别动。

## 版本号怎么排

语义化版本 `MAJOR.MINOR.PATCH`：

- 不兼容改动升 `MAJOR`，如 `v2.0.0`。
- 向后兼容的新功能升 `MINOR`，如 `v1.1.0`。
- 修复升 `PATCH`，如 `v1.0.1`。
- 预发布用 `v1.1.0-rc.1`，Release 页面勾 pre-release。

标签名建议统一带 `v` 前缀（`v1.0.0`），不要一半 `1.0.0` 一半 `v1.0.0`，否则按标签排序和 Actions 匹配都会乱。

## 新手最容易翻车的地方

- **只打标签不写 Release**：用户看不到变更说明，只有开发者知道版本。
- **忘推标签**：本地 `git tag` 有，GitHub 上没有；`git push` 不带标签。
- **标签打错提交**：发布前 `git show v1.0.0 --stat` 确认；如果还没推，删了重打。
- **发布后移动标签**：破坏可复现性，别做。
- **把密码/内部信息写进 Release Notes**：Release 是公开的。
- **所有提交都堆在一个版本**：该发小版本的时候攒着，出问题无法定位是哪批改动。

## 两个常见问题

**为什么 `git push` 之后 GitHub 上没有标签？** 普通 push 不推标签，要 `git push origin v1.0.0`。确认 `git tag -n` 本地有，`git ls-remote --tags origin` 看远程有没有。

**Release 和 Tag 必须同时存在吗？** Release 可以基于已有 tag，也可以在发布时新建 tag；但没有 tag 就没有确定的提交，Release 也就没有意义。建议先打附注标签并推送，再创建 Release，这样本地、远程、Release 三处一致。

**附注标签和轻量标签到底差在哪？** 轻量标签只是一个引用，没有作者、日期、说明；附注标签是独立对象，`git show` 能看到打标签的人、时间和说明，还能签名。发布版本用附注标签，源码里临时标记可以用轻量标签。

## 最后一条建议

发布说明写给用户看，不是给 Git 看。先写「这个版本新增什么、修复什么、有什么不兼容」，再附升级步骤和已知问题。把提交列表原样贴上去没有意义，读者不关心内部提交。每次发布前确认 main 的 CI 是绿的、工作区是干净的、标签指向的提交和 Release 页面一致。

最后，Release 页面上的“Latest release”只会指向你勾选的那一个；预发布版本不要勾 latest，避免用户默认下载到测试版。发现说明写错可以编辑 Release，但不要动标签指向的提交。

发布后别急着关页面：确认 Release 里的源码包能下载、标签指向的提交能对上 CI 记录。如果用户反馈安装包有问题，先核对下载的是不是 latest，再决定发补丁版本。

## 记住这两件事

1. 发布用附注标签 `git tag -a vX.Y.Z -m "..."`，并显式 `git push origin vX.Y.Z`。
2. Release 是标签加说明和附件；发布的标签不可移动，出问题发新补丁版本。

## 下一章

[第 26 章：用 `gh` 在终端里把 Issue、PR、Actions、Release 串起来 →](26-github-cli.md)

**配套练习**：[练习 15：发布管理实战](../exercises/exercise-15-release-management.md)（本章学完即可做；练习 38 会训练 Actions 自动发布。）

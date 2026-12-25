# 大文件：一张 142 MB 的图，足够把你的仓库卡死

> **层次**：核心主线（必读） · 第 27 章 / 30 · 项目：`my-site`
>
> **这一章解决**：认识 Git LFS 的适用场景，学会追踪、提交、迁移大文件，避免仓库膨胀。
>
> **接着上一章**：v1.0 发布了。现在要给首页加一张高清封面图或一个演示视频，普通 Git 会直接拒绝。
>
> **上一篇**：[GitHub CLI (`gh`)：把网页上的操作搬回终端](26-github-cli.md)

先看真实报错。假如你把 `assets/hero.psd`（142 MB）直接 `git add` 并提交，推的时候会出现：

```
remote: Resolving deltas: 100% (1/1), done.
remote: error: Trace: 8f2c1a...
remote: error: See https://gh.io/lfs for more information.
remote: error: File assets/hero.psd is 142.00 MB; this exceeds GitHub's file size limit of 100.00 MB
remote: error: GH001: Large files detected. You may want to try Git Large File Storage - https://git-lfs.github.com
To github.com:你的用户名/my-site.git
 ! [remote rejected] main -> main (pre-receive hook declined)
error: failed to push some refs to 'git@github.com:你的用户名/my-site.git'
```

Git 会把每个版本的文件内容永久存进 `.git`。一个 100 MB 的文件改十次就是 1 GB，克隆的人每次都要下载全部历史。GitHub 单文件上限 100 MB，超过 50 MB 会警告，仓库长期太大也会被提醒。Git LFS（Large File Storage）的做法是：仓库里只存一个小小的指针文件，真正的大文件放到 LFS 存储，检出时再按需下载。

## 安装并启用

```bash
git lfs install
# Updated Git hooks.
# Git LFS initialized.
```

每台要用 LFS 的电脑执行一次即可。确认版本：

```bash
git lfs version
```

然后告诉 LFS 哪些文件要托管：

```bash
git lfs track "*.psd" "*.mp4" "assets/*.png"
```

它会在仓库根目录生成或修改 `.gitattributes`：

```
*.psd filter=lfs diff=lfs merge=lfs -text
*.mp4 filter=lfs diff=lfs merge=lfs -text
assets/*.png filter=lfs diff=lfs merge=lfs -text
```

**`.gitattributes` 必须一起提交**，否则别人克隆后不知道规则，会把大文件当普通文件处理。提交顺序：

```bash
git add .gitattributes
git add assets/hero.psd assets/demo.mp4
git commit -m "assets: add hero image and demo video via LFS"
git push
```

推送时你会看到 LFS 上传：

```
Uploading LFS objects: 100% (2/2), 152 MB | 12 MB/s, done.
```

查看哪些文件在 LFS 里：

```bash
git lfs ls-files
# 3e4f5a6b * assets/hero.psd
# 7c8d9e0f * assets/demo.mp4
```

打开被追踪的文件，看内容：

```bash
cat assets/hero.psd
# version https://git-lfs.github.com/spec/v1
# oid sha256:...
# size 148897792
```

这就是指针文件，只有一百多字节。真正的二进制在上面的 `oid` 对应的 LFS 对象里。

## 已经提交了大文件怎么办

如果大文件已经进了历史，单纯删除再提交没用，旧对象还在。需要重写历史：

```bash
git lfs migrate info
git lfs migrate import --include="*.psd,*.mp4" --everything
git push --force-with-lease
```

`--everything` 会处理所有分支和标签，`--force-with-lease` 覆盖远程。**这会改写历史**，团队仓库必须先和其他人约好，所有人重新克隆或重置，否则他们的本地历史和远程对不上。操作前备份，或者先在小分支上试。

如果已经被 GitHub 拒绝（还没推上去），那还简单：`git lfs migrate import --include="assets/hero.psd"` 把当前历史里的文件转成 LFS，再推。注意如果你在提交里已经 `git add` 了大文件但还没提交，直接 `git reset` 掉重加即可。

## 克隆和 CI 注意事项

别人克隆带 LFS 的仓库，需要本机装了 `git-lfs`；否则拿到的是指针文件（一百多字节的文本），不是真图。克隆后缺文件可以：

```bash
git lfs pull
git lfs fetch --all
```

CI 里用 `actions/checkout` 要加：

```yaml
- uses: actions/checkout@v7
  with:
    lfs: true
```

否则构建时拿到的是指针，图片处理会报 “not a valid PNG”。这也是为什么 `my-site` 如果只在 Pages 上展示图片，要确认 Pages 部署产物里是真文件——用 `actions/checkout` 的 `lfs: true`，或者干脆把展示用小图直接放普通 Git（几十 KB 的压缩图不需要 LFS）。

## 配额与替代方案

GitHub 免费账号的 LFS 存储和月流量有额度（写这篇文章时是 1 GB 存储 + 每月 1 GB 流量，超出需要购买数据包；以 GitHub 计费页为准）。一个 142 MB 的 PSD 加上几次修改很快就用完。所以先问：这个文件真的需要进版本控制吗？

常见替代：

- **Release 附件**：发布用的 zip、安装包、演示视频，放在 GitHub Release 的 Assets 里，不占 Git 历史，单文件上限 2 GB。
- **对象存储/CDN**：图片、视频放 S3、Cloudflare R2 等，仓库里只存 URL。
- **压缩和尺寸**：首页图压到 WebP，几百 KB 足够；照片不要直接放原图。
- **文档用链接**：设计源文件放网盘或设计工具，仓库里放导出图。

`my-site` 的经验：展示用图压缩到 200 KB 以内放普通 Git；设计源文件和视频不进仓库；如果确实需要，再上 LFS。

## 常见报错

**`git: 'lfs' is not a git command`**：没装 Git LFS。macOS `brew install git-lfs`，Ubuntu `sudo apt install git-lfs`，Windows 重新跑 Git 安装包或 `winget install GitHub.GitLFS`。

**`This repository is over its data quota`**：LFS 配额用完。删除不需要的大文件（`git lfs migrate` 重写历史）或购买数据包。

**`Encountered 1 file(s) that should have been tracked by Git LFS`**：`.gitattributes` 规则没生效或文件在规则加入前已暂存。`git add --renormalize .` 或重新 add。

**克隆后文件是指针文本**：没装 LFS，或克隆时没拉取对象。装好后 `git lfs pull`。

**CI 里报图片损坏**：checkout 时没开 `lfs: true`。

## 新手最容易翻车的地方

- **先提交再想 LFS**：历史里已经有了，要迁移并强推。先配 `.gitattributes` 再 add。
- **只提交了大文件，忘了提交 `.gitattributes`**：别人克隆拿不到 LFS 规则。
- **把 LFS 当网盘**：配额比想象小，视频和源文件更适合 Release 附件或外部存储。
- **强推改写历史不通知团队**：所有人的克隆都要重新同步，先沟通。
- **把 50 MB 的 PNG 直接放仓库**：虽然没到 100 MB，但克隆和 Pages 构建都会变慢。压缩。

## 两个常见问题

**怎么知道某个文件是不是 LFS 指针？** 打开文件看开头是不是 `version https://git-lfs.github.com/spec/v1`；或用 `git lfs ls-files` 列出当前仓库所有被追踪的文件。

**用了 LFS 后能改回普通 Git 吗？** 可以但麻烦：要 `git lfs migrate export` 重写历史，把指针还原成真实文件，并确认没有超过 GitHub 单文件限制。一般只在“文件其实很小、当初误追踪”时做。更大的可能是把文件移到 Release 附件或外部存储，再从历史中清掉。

## 最后一条建议

遇到大文件先判断它是否真的需要进版本控制：构建产物、视频、设计源文件通常不需要；需要展示的压缩图直接放普通 Git 更省事。LFS 只解决「必须版本化的大文件」，不是免费网盘。团队协作时把 `.gitattributes` 提交进仓库，并在 CONTRIBUTING 里写明克隆后要装 Git LFS，否则新人拿到一堆指针文件会一头雾水。

最后提醒：克隆带 LFS 的仓库前先装 Git LFS，CI 的 checkout 要加 `lfs: true`；发布到 Pages 前确认构建产物里是真文件而不是指针。把这三件事写进项目 README，比出问题再查快得多。

LFS 文件在网页上能预览，但下载源码包时可能只包含指针。对外发压缩包前，先用 `git lfs pull` 拉全，并检查压缩包里文件大小是否正常。

## 记住这两件事

1. 大文件用 `git lfs track` + 提交 `.gitattributes`；仓库里存指针，真文件在 LFS。
2. 展示图先压缩；设计源文件、视频优先放 Release 附件或外部存储，别把 LFS 配额当无限。

## 下一章

[第 28 章：安全与权限，别等密钥泄露才想起 `.gitignore` →](28-security-permissions.md)

**配套练习**：[练习 29：Git LFS 大文件管理实战](../exercises/exercise-29-git-lfs-workflow.md)（本章学完即可做，练习会走追踪、提交、克隆、迁移。）

# GitHub Pages：把 `my-site` 变成一个能发给朋友的网址

> **层次**：核心主线（必读） · 第 20 章 / 30 · 项目：`my-site`
>
> **这一章解决**：用 GitHub Pages 发布静态站点，并知道 404 时先查哪里。
>
> **接着上一章**：CI 已经会在每次提交时检查链接。现在把通过检查的站点发布到公网。
>
> **上一篇**：[GitHub Actions：让机器每次替你检查 `my-site`](19-github-actions.md)

GitHub Pages 会把你仓库里的静态文件当成网站托管。对 `my-site` 这种纯 HTML/CSS 项目，不需要服务器、不需要构建，推上去就能访问。地址的规则要记清：

- 仓库名是 `my-site`，属于项目站点，地址是 `https://你的用户名.github.io/my-site/`。
- 如果仓库名正好是 `你的用户名.github.io`，那是用户站点，地址是 `https://你的用户名.github.io/`。

本项目用第一种。注意地址末尾有 `/my-site/`，所以页面里的资源路径最好用相对路径（`style.css`），不要写成 `/style.css`，否则会去域名根目录找文件，样式直接 404。第 15 章的 README 里我们已经用相对路径，这一点现在能省事。

## 两种发布方式

**方式 A：从分支直接发布**，适合纯静态、没有构建步骤的小站：

1. 打开仓库 **Settings → Pages**。
2. **Build and deployment → Source** 选 **Deploy from a branch**。
3. **Branch** 选 `main`，目录选 `/ (root)`，点 Save。
4. 等 1–2 分钟，页面顶部会出现 `Your site is live at https://你的用户名.github.io/my-site/`。

**方式 B：用 GitHub Actions 发布**，更灵活，可以在部署前跑检查、构建：

在 `.github/workflows/pages.yml` 写：

```yaml
name: Deploy Pages

on:
  push:
    branches: [main]
  workflow_dispatch:

permissions:
  contents: read
  pages: write
  id-token: write

concurrency:
  group: pages
  cancel-in-progress: false

jobs:
  deploy:
    environment:
      name: github-pages
      url: ${{ steps.deployment.outputs.page_url }}
    runs-on: ubuntu-latest
    steps:
      - name: Checkout
        uses: actions/checkout@v7

      - name: Configure Pages
        uses: actions/configure-pages@v5

      - name: Upload artifact
        uses: actions/upload-pages-artifact@v3
        with:
          path: .

      - name: Deploy
        id: deployment
        uses: actions/deploy-pages@v4
```

然后在 **Settings → Pages → Source** 选 **GitHub Actions**。注意这种方式下 `pages: write` 和 `id-token: write` 是必须的；少了会报 `Get Pages site failed` 或 `Resource not accessible by integration`。如果仓库里有 `.nojekyll` 需求（文件名以下划线开头、不想走 Jekyll 处理），在根目录加一个空的 `.nojekyll` 文件。

个人学习建议：先试方式 A，两分钟看到网址，有成就感；等要加构建或“只有 CI 过了才部署”时，再切到方式 B。两套不要同时开，Source 只能选一种。

## 验证部署

部署完成后打开网址，确认：

- 首页标题、深色模式按钮、页脚都在；
- 点深色按钮刷新，主题还在（第 17 章的修复生效）；
- 手机宽度下不横向滚动；
- 查看页面源代码，确认 `style.css` 加载成功（Network 里 200，不是 404）。

Actions 方式可以在 Actions 页看 `Deploy Pages` 的运行记录，每次 push 到 main 会重新部署。`gh run watch` 能盯着日志。部署有延迟，刚变绿时刷不出来等半分钟，别急着改代码。

## 404 先查这五处

1. **地址对不对**：项目站点必须有 `/my-site/`，少一段就是 404。
2. **文件位置**：`index.html` 要在发布的根目录。如果你把网站放在 `docs/`，Source 要选 `/docs`，或者 upload 的 `path` 改成 `./docs`。
3. **资源路径**：页面里写 `/style.css` 会去域名根找，项目站点应写 `style.css` 或 `./style.css`。
4. **部署是否真的成功**：Actions 红了就点进去看日志；方式 A 看 Settings → Pages 顶部有没有报错。
5. **大小写**：Linux 服务器区分大小写，`Style.css` 和 `style.css` 不是同一个文件。

## 不要把不该公开的东西放上去

Pages 站点是公开可访问的。即使仓库是私有的，开启 Pages 后站点也取决于计划与设置，别把 `.env`、内部文档、未发布草稿放在发布目录。第 28 章会讲 secret scanning，但最基本的习惯是：**发布目录只放确定要给所有人看的东西**。

自定义域名可以在 Pages 设置里填，按提示在 DNS 加 CNAME；开启 **Enforce HTTPS**。学习阶段先用默认的 `github.io` 地址，等有域名需求再配。第 Q 章会讨论国内访问速度，Pages 在不同网络下差异较大，这是网络问题，不是站点坏了。

## 新手最容易翻车的地方

- **仓库名和网址对不上**：项目站点永远带仓库路径，别把 `username.github.io` 和 `username.github.io/repo` 混了。
- **发布根目录选错**：选了 `/` 但 `index.html` 在 `docs/`，首页 404。
- **绝对路径引用资源**：本地双击 `index.html` 正常，部署到子路径就丢样式。
- **Pages 设置没保存**：下拉选完要点 Save，不是选完就生效。
- **在 Pages 站点里放 API key**：前端代码和静态文件都是公开的，任何“藏在前端”的密钥都等于公开。
- **每次 push 都以为立刻更新**：CDN 有缓存和部署时间，等一会儿再判断。

## 自定义域名与发布时机

自定义域名在 Settings → Pages → Custom domain 填写，然后到 DNS 服务商加记录：根域名用 A/ALIAS 指向 GitHub Pages 的地址，`www` 子域名用 CNAME 指向 `用户名.github.io`。保存后等 DNS 生效（可能几十分钟），勾选 **Enforce HTTPS**。不要只改 DNS 不填 Custom domain，GitHub 不知道要签发哪个域名的证书。

Pages 有缓存，刚部署完看到的可能还是旧页面。可以用带查询参数的地址强制刷新，例如 `https://用户名.github.io/my-site/?v=2`；确认不是缓存问题后，再看 Actions 日志和 Settings 顶部的部署状态。每次发布都会生成新的 deployment，旧版本被替换，Pages 不提供“一键回滚到上一个部署”的按钮；要回滚就 `git revert` 后重新 push。

私有仓库能否使用 Pages 取决于 GitHub 计划。免费个人账号的私有仓库可以发布但站点会公开，敏感内容不要放进发布目录。组织项目还要检查组织级 Pages 策略是否允许公开站点。最后，Pages 只托管静态文件：前端代码、JSON、图片都是公开的，任何 API key、私有接口地址都不能放进 `index.html` 或脚本里。

## 两个常见问题

**Actions 部署成功，网页还是旧内容？** 先强制刷新/清缓存，再看 Actions 里部署的是哪个提交。Pages 有部署延迟和 CDN 缓存，通常几十秒到几分钟。确认 commit 正确后仍不更新，检查 Settings → Pages 的 Source 是否指向了正确的 workflow。

**能只发布 `docs/` 目录吗？** 可以。方式 A 在 Settings → Pages 里把 Branch 的目录选成 `/docs`；方式 B 把 `upload-pages-artifact` 的 `path` 改成 `./docs`。注意 `docs/` 里的相对链接和资源路径要按站点根目录来排。

## 最后一条建议

Pages 是静态托管，不是服务器：没有后端路由、没有环境变量、没有私有 API 代理。需要登录、数据库或服务端渲染的项目，Pages 只能托管前端，接口要放到别的平台。发布前在手机宽度、弱网下各看一次；页面里的绝对路径、大小写和缓存问题，往往部署后才暴露。

## 记住这两件事

1. 项目站点地址是 `https://用户名.github.io/仓库名/`，资源用相对路径。
2. Pages 发布的是静态文件，所有内容公开；秘密不要放进发布目录。

## 下一章

[第 21 章：用 GitHub Projects 把 v1.0 要做的事排成看板 →](21-github-projects.md)

**配套练习**：[练习 5：使用 GitHub Pages 部署网站](../exercises/exercise-5-github-pages.md)（本章学完就能做；练习 36 会加详情页和 Actions 部署验收。）

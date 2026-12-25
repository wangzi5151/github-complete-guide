# 练习 36：GitHub Pages 静态详情页公网验收

> **对应章节**：[GitHub Pages：把 `my-site` 变成一个能发给朋友的网址](../docs/20-github-pages.md) · **建议时机**：读完这一章再做

## 目标

创建一个带详情页的静态网站，通过 GitHub Actions 部署到 GitHub Pages，并使用公网 URL 验收部署结果。

## 你将完成

- 使用查询参数从列表页打开详情页
- 用 GitHub Actions 构建并部署静态文件
- 从 Actions 输出中读取 Pages URL
- 用 `curl` 验证公网页面返回 HTTP 200 和预期内容

## 前置条件

- 已安装 Git 和 GitHub CLI
- 已登录 GitHub CLI：`gh auth status`
- 仓库已启用 GitHub Pages，部署来源选择 **GitHub Actions**

## 1. 创建练习项目

```bash
mkdir pages-public-check
cd pages-public-check
git init -b main
mkdir -p .github/workflows
```

创建 `index.html`：

```html
<!doctype html>
<html lang="zh-CN">
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>产品目录</title>
<body>
  <main>
    <h1>产品目录</h1>
    <ul>
      <li><a href="detail.html?id=1">入门套件</a></li>
      <li><a href="detail.html?id=2">进阶套件</a></li>
    </ul>
  </main>
</body>
</html>
```

创建 `detail.html`：

```html
<!doctype html>
<html lang="zh-CN">
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>产品详情</title>
<body>
  <main>
    <a href="index.html">返回目录</a>
    <h1 id="title">产品详情</h1>
    <p id="description">正在加载……</p>
  </main>
  <script>
    const products = {
      "1": ["入门套件", "适合第一次练习 GitHub Pages。"],
      "2": ["进阶套件", "包含 Actions 和公网验收步骤。"]
    };
    const [title, description] = products[new URLSearchParams(location.search).get("id")] || products["1"];
    document.querySelector("#title").textContent = title;
    document.querySelector("#description").textContent = description;
  </script>
</body>
</html>
```

## 2. 添加 Pages 工作流

创建 `.github/workflows/pages.yml`：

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
  cancel-in-progress: true

jobs:
  deploy:
    environment:
      name: github-pages
      url: ${{ steps.deployment.outputs.page_url }}
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v7
      - uses: actions/configure-pages@v6
      - uses: actions/upload-pages-artifact@v5
        with:
          path: .
      - name: Deploy
        id: deployment
        uses: actions/deploy-pages@v5
```

## 3. 创建仓库并部署

把 `YOUR_USER` 替换成你的 GitHub 用户名：

```bash
git add .
git commit -m "Add public Pages acceptance practice"
gh repo create YOUR_USER/pages-public-check --public --source=. --remote=origin --push
gh run watch
```

如果仓库已经存在，也可以使用：

```bash
git remote add origin https://github.com/YOUR_USER/pages-public-check.git
git push -u origin main
```

## 4. 进行公网验收

查看部署任务和 Pages 地址：

```bash
gh run list --limit 1
gh api repos/YOUR_USER/pages-public-check/pages --jq .html_url
```

将输出的地址保存为 `PAGES_URL`，再检查首页和详情页：

```bash
curl -fsS -o /dev/null "$PAGES_URL/"
curl -fsS "$PAGES_URL/detail.html?id=2" | grep -q "产品详情"
```

两个命令都没有输出且退出码为 `0`，表示页面可从公网访问，并且详情页内容已发布。

## 5. 进阶验收：确认返回的真是这个详情页

状态码 200 不够——有些托管会把不存在的路径回退到首页，照样返回 200。再查三件事：H1 是不是这个详情页的标题、canonical 是不是等于你请求的地址、这个 URL 在不在站点地图里。

先补两处准备工作，不然下面的检查没法跑：

1. 在 `detail.html` 的 `<head>` 里加 canonical（把 `YOUR_USER` 和仓库名换成你自己的）：

```html
<link rel="canonical" href="https://YOUR_USER.github.io/pages-public-check/detail.html?id=1">
```

2. 在项目根目录加一个最小的 `sitemap.xml`：

```xml
<?xml version="1.0" encoding="UTF-8"?>
<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">
  <url><loc>https://YOUR_USER.github.io/pages-public-check/detail.html?id=1</loc></url>
</urlset>
```

改完重新提交、等部署完成，再跑这段检查（同样把 `YOUR_USER` 换成你的用户名）：

```bash
URL="https://YOUR_USER.github.io/pages-public-check/detail.html?id=1"
EXPECTED_H1="产品详情"
html=$(curl -fsS "$URL")
echo "$html" | grep -q "<h1[^>]*>$EXPECTED_H1</h1>" || { echo "H1 不符，可能是回退到了首页"; exit 1; }
echo "$html" | grep -q "rel=\"canonical\" href=\"$URL\"" || { echo "canonical 与请求地址不一致"; exit 1; }
curl -fsS "https://YOUR_USER.github.io/pages-public-check/sitemap.xml" | grep -qF "$URL" || { echo "URL 不在站点地图中"; exit 1; }
# 负例：不存在的路径不应冒充详情页
code=$(curl -s -o /dev/null -w '%{http_code}' "https://YOUR_USER.github.io/pages-public-check/no-such-page.html")
[ "$code" = "404" ] || echo "注意：不存在的路径返回 $code，检查托管是否回退到首页"
echo "公网验收通过"
```

注意：`curl` 拿到的是静态 HTML，不会执行 JavaScript，所以这里查的是写在 `detail.html` 里的静态 H1“产品详情”，而不是 JS 填进去的“入门套件”。首页的 H1 是“产品目录”，所以这个检查照样能分辨出回退到首页的情况。

再把验收输入换成一个不存在的子路径、其余预期不变，任务应该失败；如果它“通过”了，说明你的验收只是在看状态码。

## 排查问题

- `gh run watch` 失败：打开 `gh run view --log-failed` 查看失败步骤。
- Pages 地址返回 404：确认仓库 Settings → Pages 的来源为 **GitHub Actions**，并等待部署完成。
- `curl` 返回非 200：检查 Actions 部署任务、仓库是否为 public，以及 URL 是否包含正确的仓库名。

## 完成标准

- [ ] Actions 工作流成功完成
- [ ] 首页公网返回 HTTP 200
- [ ] `detail.html?id=2` 包含“产品详情”
- [ ] 能用 `gh run list` 和 `gh api` 找到部署记录与 Pages URL
- [ ] 进阶验收通过：H1、canonical、站点地图三项都对得上
- [ ] 不存在的路径不会冒充详情页（返回 404，或已确认托管的回退行为）

## 下一步

为详情页添加图片、样式和第三个产品，并在工作流中加入 HTML 链接检查。

---

<!-- ex-nav -->
**上一个练习**：[练习 35：GitHub 团队协作](exercise-35-github-team-collaboration.md) · **下一个练习**：[练习 37：配置 Dependabot 并安全合并补丁更新](exercise-37-dependabot-automerge.md)

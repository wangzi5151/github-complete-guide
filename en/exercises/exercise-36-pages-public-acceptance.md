# Exercise 36: Public Acceptance Testing for a GitHub Pages Detail Page

> **Related chapter**: [GitHub Pages: Turn `my-site` into a URL You Can Send Friends](../docs/20-github-pages.md) · **When to do it**: after that chapter

## Goal

Build a static site with a detail page, deploy it to GitHub Pages with GitHub Actions, and verify the public URL from the command line.

## What you will complete

- Open a detail page from a list using a query parameter
- Build and deploy static files with GitHub Actions
- Read the Pages URL from the deployment output
- Use `curl` to verify HTTP 200 and expected page content

## Prerequisites

- Git and GitHub CLI installed
- GitHub CLI authenticated: `gh auth status`
- GitHub Pages configured with **GitHub Actions** as the source

## 1. Create the practice project

```bash
mkdir pages-public-check
cd pages-public-check
git init -b main
mkdir -p .github/workflows
```

Create `index.html`:

```html
<!doctype html>
<html lang="en">
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Product Catalog</title>
<body>
  <main>
    <h1>Product Catalog</h1>
    <ul>
      <li><a href="detail.html?id=1">Starter Kit</a></li>
      <li><a href="detail.html?id=2">Advanced Kit</a></li>
    </ul>
  </main>
</body>
</html>
```

Create `detail.html`:

```html
<!doctype html>
<html lang="en">
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Product Detail</title>
<body>
  <main>
    <a href="index.html">Back to catalog</a>
    <h1 id="title">Product detail</h1>
    <p id="description">Loading...</p>
  </main>
  <script>
    const products = {
      "1": ["Starter Kit", "A first practice project for GitHub Pages."],
      "2": ["Advanced Kit", "Includes Actions and public acceptance checks."]
    };
    const [title, description] = products[new URLSearchParams(location.search).get("id")] || products["1"];
    document.querySelector("#title").textContent = title;
    document.querySelector("#description").textContent = description;
  </script>
</body>
</html>
```

## 2. Add the Pages workflow

Create `.github/workflows/pages.yml`:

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

## 3. Create the repository and deploy

Replace `YOUR_USER` with your GitHub username:

```bash
git add .
git commit -m "Add public Pages acceptance practice"
gh repo create YOUR_USER/pages-public-check --public --source=. --remote=origin --push
gh run watch
```

If the repository already exists:

```bash
git remote add origin https://github.com/YOUR_USER/pages-public-check.git
git push -u origin main
```

## 4. Perform public acceptance checks

Find the deployment and Pages URL:

```bash
gh run list --limit 1
gh api repos/YOUR_USER/pages-public-check/pages --jq .html_url
```

Save the returned URL as `PAGES_URL`, then check the home page and detail page:

```bash
curl -fsS -o /dev/null "$PAGES_URL/"
curl -fsS "$PAGES_URL/detail.html?id=2" | grep -q "Product detail"
```

Both commands should produce no output and exit with code `0`. This confirms that the site is public and the detail page was deployed.

## 5. Advanced acceptance: confirm the response is really this detail page

An HTTP 200 is not enough — some hosts fall back to the home page for paths that do not exist, and still return 200. Check three more things: whether the H1 is this detail page's title, whether the canonical URL equals the URL you requested, and whether this URL is in the sitemap.

Do two bits of preparation first, or the checks below have nothing to check against:

1. Add a canonical link to the `<head>` of `detail.html` (replace `YOUR_USER` and the repository name with your own):

```html
<link rel="canonical" href="https://YOUR_USER.github.io/pages-public-check/detail.html?id=1">
```

2. Add a minimal `sitemap.xml` at the project root:

```xml
<?xml version="1.0" encoding="UTF-8"?>
<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">
  <url><loc>https://YOUR_USER.github.io/pages-public-check/detail.html?id=1</loc></url>
</urlset>
```

Commit the changes, wait for the deployment to finish, then run this check (again replacing `YOUR_USER` with your username):

```bash
URL="https://YOUR_USER.github.io/pages-public-check/detail.html?id=1"
EXPECTED_H1="Product detail"
html=$(curl -fsS "$URL")
echo "$html" | grep -q "<h1[^>]*>$EXPECTED_H1</h1>" || { echo "H1 does not match; the response may have fallen back to the home page"; exit 1; }
echo "$html" | grep -q "rel=\"canonical\" href=\"$URL\"" || { echo "canonical does not match the requested URL"; exit 1; }
curl -fsS "https://YOUR_USER.github.io/pages-public-check/sitemap.xml" | grep -qF "$URL" || { echo "URL is not in the sitemap"; exit 1; }
# Negative test: a path that does not exist must not pretend to be the detail page
code=$(curl -s -o /dev/null -w '%{http_code}' "https://YOUR_USER.github.io/pages-public-check/no-such-page.html")
[ "$code" = "404" ] || echo "Note: a nonexistent path returned $code; check whether the host falls back to the home page"
echo "Public acceptance passed"
```

Note: `curl` receives static HTML and does not run JavaScript, so this checks the static H1 "Product detail" written in `detail.html`, not the "Starter Kit" filled in by JS. The home page's H1 is "Product Catalog", so the check still tells a fallback to the home page apart.

Then swap the acceptance input for a nonexistent sub-path, keeping everything else the same: the task should fail. If it "passes", your acceptance is only looking at the status code.

## Troubleshooting

- If `gh run watch` fails, run `gh run view --log-failed` to inspect the failed step.
- If Pages returns 404, confirm Settings → Pages uses **GitHub Actions** and wait for deployment to finish.
- If `curl` returns a non-200 response, check the Actions deployment, repository visibility, and repository name in the URL.

## Completion criteria

- [ ] The Actions workflow completes successfully
- [ ] The public home page returns HTTP 200
- [ ] `detail.html?id=2` contains “Product detail”
- [ ] `gh run list` and `gh api` show the deployment and Pages URL
- [ ] Advanced acceptance passes: the H1, canonical URL, and sitemap all match
- [ ] A nonexistent path cannot pretend to be the detail page (returns 404, or the host's fallback behavior is understood)

## Next step

Add images and styling to the detail page, add a third product, and add an HTML link check to the workflow.

---

<!-- ex-nav -->
**Previous exercise**: [Exercise 35: GitHub Team Collaboration](exercise-35-github-team-collaboration.md) · **Next exercise**: [Exercise 37: Dependabot Updates with Safe Auto-Merge](exercise-37-dependabot-automerge.md)

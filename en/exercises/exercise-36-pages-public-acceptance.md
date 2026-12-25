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

## Troubleshooting

- If `gh run watch` fails, run `gh run view --log-failed` to inspect the failed step.
- If Pages returns 404, confirm Settings → Pages uses **GitHub Actions** and wait for deployment to finish.
- If `curl` returns a non-200 response, check the Actions deployment, repository visibility, and repository name in the URL.

## Completion criteria

- [ ] The Actions workflow completes successfully
- [ ] The public home page returns HTTP 200
- [ ] `detail.html?id=2` contains “Product detail”
- [ ] `gh run list` and `gh api` show the deployment and Pages URL

## Next step

Add images and styling to the detail page, add a third product, and add an HTML link check to the workflow.

---

<!-- ex-nav -->
**Previous exercise**: [Exercise 35: GitHub Team Collaboration](exercise-35-github-team-collaboration.md) · **Next exercise**: [Exercise 37: Dependabot Updates with Safe Auto-Merge](exercise-37-dependabot-automerge.md)

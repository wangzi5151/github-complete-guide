# GitHub Pages: Turn `my-site` into a URL You Can Send Friends

> **Layer**: Core main line (required) · Chapter 20 / 30 · Project: `my-site`
>
> **What this solves**: Publish a static site with GitHub Pages, and know where to look when it 404s.
>
> **Continues from**: CI checks links on every push. Now publish the site that passed.
>
> **Previous**: [GitHub Actions: Let a Machine Check `my-site` Every Time](19-github-actions.md)

GitHub Pages hosts static files from your repo as a website. For a plain HTML/CSS project like `my-site`, no server or build step is required. URL rules:

- Repo named `my-site` is a project site: `https://YOUR_USERNAME.github.io/my-site/`.
- A repo named exactly `YOUR_USERNAME.github.io` is a user site: `https://YOUR_USERNAME.github.io/`.

This project uses the first form. The URL ends in `/my-site/`, so use relative asset paths (`style.css`), not `/style.css`; an absolute path looks at the domain root and the stylesheet 404s. Chapter 15's README used relative paths, which pays off now.

## Two publishing modes

**Option A: deploy from a branch** — good for static sites with no build step:

1. Open **Settings → Pages**.
2. **Build and deployment → Source**: choose **Deploy from a branch**.
3. Pick branch `main`, folder `/ (root)`, click Save.
4. Wait 1–2 minutes; the page shows `Your site is live at https://YOUR_USERNAME.github.io/my-site/`.

**Option B: deploy with GitHub Actions** — more flexible; run checks or a build before deploying:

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

Then set **Settings → Pages → Source** to **GitHub Actions**. In this mode `pages: write` and `id-token: write` are required; without them you get `Get Pages site failed` or `Resource not accessible by integration`. If you need `.nojekyll` (files starting with underscores, bypassing Jekyll), add an empty `.nojekyll` at the root.

Suggest learning with Option A first: a URL in two minutes. Switch to Option B when you add a build or want “deploy only if CI passes”. Do not enable both; Source accepts one.

## Verify the deployment

Open the URL and check:

- title, dark mode button, and footer are present;
- dark mode persists after refresh (Chapter 17 fix);
- no horizontal scroll on a phone-width viewport;
- `style.css` returns 200 in Network, not 404.

With Actions, the Actions tab shows `Deploy Pages` runs on every push to main; `gh run watch` follows the log. Deployments take a moment; if it just turned green, wait 30 seconds before changing code.

## Five places to check when it 404s

1. **URL**: project sites require `/my-site/`; missing segment is 404.
2. **File location**: `index.html` must be at the published root. If the site lives in `docs/`, set Source to `/docs` or upload `path: ./docs`.
3. **Asset paths**: `/style.css` looks at the domain root; use `style.css` or `./style.css` for project sites.
4. **Did deployment succeed?** Open the red Actions log, or check the error banner in Settings → Pages.
5. **Case**: Linux servers are case-sensitive; `Style.css` and `style.css` differ.

## Do not publish what should stay private

A Pages site is publicly reachable. Even with a private repo, Pages visibility depends on plan and settings; never place `.env`, internal docs, or unpublished drafts in the published folder. Chapter 28 covers secret scanning, but the basic habit: **only publish files meant for everyone**.

Custom domains go in Pages settings, with a CNAME record at your DNS provider; enable **Enforce HTTPS**. While learning, keep the default `github.io` URL. Chapter Q discusses access speed from mainland China; Pages latency varies by network, which is not a broken site.

## Where beginners get burned

- **Confusing repo and URL**: project sites always include the repo path.
- **Wrong publish root**: `/` selected while `index.html` lives in `docs/` — 404.
- **Absolute asset paths**: works when double-clicking locally, loses styles under a subpath.
- **Forgetting Save in Pages settings**: selecting a dropdown is not saving.
- **Putting an API key in the site**: all frontend code is public. A key hidden in JavaScript is public.
- **Expecting instant updates**: CDN caching and deploy time mean waiting a bit.

## Custom domains and timing

Set a custom domain in Settings → Pages → Custom domain, then add DNS records: an A/ALIAS for the apex to GitHub Pages, or a CNAME for `www` to `USERNAME.github.io`. Wait for DNS propagation (sometimes tens of minutes), then enable **Enforce HTTPS**. Filling DNS without setting Custom domain leaves GitHub unable to issue the certificate.

Pages caches content; a fresh deployment may still serve the old page. Bust cache with a query string like `https://USERNAME.github.io/my-site/?v=2`. Confirm it is not caching by reading Actions logs and the deployment status in Settings. Each publish replaces the deployment; Pages has no one-click rollback. To roll back, `git revert` and push again.

Private repos on Pages depend on plan. Free personal private repos can publish, but the site is public; keep sensitive content out of the publish folder. Organization projects may have org-level Pages policies blocking public sites. Finally, Pages serves static files only: frontend code, JSON, and images are public. Never put API keys or private endpoints in `index.html` or scripts.

## Two common questions

**Deployment succeeded but the page is old?** Force refresh/clear cache, then confirm which commit was deployed in Actions. Pages has deployment latency and CDN caching, usually seconds to minutes. If the commit is right and it still lags, check Settings → Pages Source matches your workflow.

**Can I publish only `docs/`?** Yes. Option A selects `/docs` as the branch folder in Settings → Pages; Option B sets `upload-pages-artifact` `path: ./docs`. Relative links and asset paths inside `docs/` must be arranged for the site root.

## One last piece of advice

Pages is static hosting, not a server: no backend routes, no environment variables, no private API proxy. Projects needing auth, databases, or server rendering can only host the frontend on Pages; the API lives elsewhere. Check phone width and slow networks before announcing; absolute paths, case, and caching problems usually surface only after deploy.

## Two things to remember

1. Project sites live at `https://username.github.io/repo/`; use relative asset paths.
2. Pages publishes static files publicly; secrets never enter the published folder.

## Next chapter

[Chapter 21: Plan v1.0 on a GitHub Projects board →](21-github-projects.md)

**Exercise**: [Exercise 5: Deploy a site with GitHub Pages](../exercises/exercise-5-github-pages.md) (Ready now; Exercise 36 adds a detail page and Actions deployment acceptance.)

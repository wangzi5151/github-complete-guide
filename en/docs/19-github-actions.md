# GitHub Actions: Let a Machine Check `my-site` Every Time

> **Layer**: Core main line (required) · Chapter 19 / 30 · Project: `my-site`
>
> **What this solves**: Write your first workflow that checks local links on every push and PR.
>
> **Continues from**: Human review misses things. Hand mechanical checks to Actions so people spend attention on judgment calls.
>
> **Previous**: [Code Review: Beyond "LGTM", Without Turning It into Nitpicking](18-code-review.md)

First write a zero-dependency checker. It scans relative `href` / `src` in `index.html` and verifies the target exists:

```javascript
// scripts/check-links.mjs
import { readFileSync, existsSync } from "node:fs";
import { resolve, dirname } from "node:path";

const file = "index.html";
const html = readFileSync(file, "utf8");
const pattern = /(?:href|src)="([^"]+)"/g;
let match;
let failures = 0;

while ((match = pattern.exec(html)) !== null) {
  const target = match[1];
  if (/^(https?:|mailto:|#|data:)/.test(target)) continue;
  const path = resolve(dirname(file), target.split("#")[0]);
  if (!existsSync(path)) {
    console.error(`Broken local link: ${target}`);
    failures += 1;
  }
}

if (failures > 0) {
  console.error(`${failures} broken link(s) in ${file}`);
  process.exit(1);
}
console.log(`All local links OK in ${file}`);
```

Run it locally:

```bash
node scripts/check-links.mjs
# All local links OK in index.html
```

Commit the script. The workflow goes at the repository root under `.github/workflows/ci.yml` (note the plural `workflows`):

```yaml
name: CI

on:
  push:
    branches: [main]
  pull_request:
  workflow_dispatch:

permissions:
  contents: read

jobs:
  links:
    runs-on: ubuntu-latest
    steps:
      - name: Checkout
        uses: actions/checkout@v7

      - name: Set up Node
        uses: actions/setup-node@v7
        with:
          node-version: 22

      - name: Check local links
        run: node scripts/check-links.mjs
```

Line by line:

- `on`: events. Pushes to `main`, PRs opened or updated, and manual runs via `workflow_dispatch`.
- `permissions: contents: read`: read-only token. Least privilege; Chapter 28 expands this.
- `jobs.links`: one job named `links`, running on GitHub's Ubuntu runner.
- `steps`: sequential. Checkout code, install Node 22, run the script.
- `uses: actions/checkout@v7`: pulls in a marketplace action. Pin a version, never `@main`.
- `run:`: shell on the runner.
- A failed step stops the job and marks it red.

## Commit and watch it in a PR

Try it on a branch:

```bash
git switch -c ci/link-check
git add scripts/check-links.mjs .github/workflows/ci.yml
git commit -m "ci: add local link checker workflow"
git push -u origin ci/link-check
```

Open a PR and look at **Checks** near the bottom. `CI / links` usually runs in 15–30 seconds. Logs show:

```
Run node scripts/check-links.mjs
All local links OK in index.html
```

Break a link in `index.html`, push again, and the check turns red with exit code 1; the PR says `Some checks were unsuccessful`. Fix, push, and the same branch turns green. After merge, the check also runs on every push to `main`.

## Workflow concepts you will keep using

- **Events**: `push`, `pull_request`, `schedule` (cron), `workflow_dispatch`, `release`.
- **Contexts**: `${{ github.ref }}`, `${{ github.event_name }}`, `${{ github.repository }}`. For example `echo "ref=${{ github.ref }}"`.
- **Env**: `env:` at workflow/job/step level; sensitive values come from `secrets`, never inline YAML.
- **Dependencies**: `needs: build` orders jobs; otherwise jobs run in parallel.
- **Matrix**: `strategy.matrix.node: [20, 22]` runs once per version; W9 expands this.
- **Cache**: `actions/setup-node` with `cache: npm` or `pnpm` saves install time.

## Common errors and traps

**`Invalid workflow file: .github/workflows/ci.yml`**: YAML indentation. Spaces, not tabs; `-` items in `steps` align. The reported line usually points at the problem.

**The workflow never runs**: file placed in `.github/workflow/` (missing s), not committed to the triggering branch, or Actions disabled under Settings. Try `workflow_dispatch` from the Actions tab.

**`Error: Cannot find file 'scripts/check-links.mjs'`**: forgot `actions/checkout`, or the script was not committed to that branch. Check `git ls-files scripts/`.

**`node: command not found`**: `setup-node` missing or wrong order. Confirm `node --version` prints.

**Secrets empty on fork PRs**: GitHub withholds repository secrets from fork PRs by design. Do not require secrets for fork PR checks, and be very careful with `pull_request_target` (never check out untrusted code and execute it with repo permissions).

**`Resource not accessible by integration`**: `GITHUB_TOKEN` lacks permission. Declare `permissions` explicitly, or check repo settings.

**A secret appears in logs**: revoke it immediately and delete the secret. GitHub tries to mask values; never rely on it.

## Security notes

Actions run arbitrary commands, so draw the boundary:

- **Pin action versions**: `@v7` beats `@main`; sensitive repos can pin to a commit SHA.
- **Least privilege**: default to `contents: read`; add `issues: write` or `pull-requests: write` only where needed.
- **Do not run PR code under `pull_request_target`**: that event grants repo permissions. Checking out untrusted branches there invites injection.
- **Never echo secrets**: `echo ${{ secrets.TOKEN }}` is a mistake. `::add-mask::` is a fallback, not a license.
- **Read the source of third-party actions**: especially steps that receive secrets.

## Where beginners get burned

- **Workflow at repo root**: must be `.github/workflows/*.yml`.
- **Only `push`, no `pull_request`**: checks appear after merge, too late.
- **Every PR triggers a full deployment**: gate deploy workflows by branch or tag; checks belong on every PR.
- **Works locally, fails in CI**: environment differences (Node version, path case, missing deps). Pin versions and install explicitly.
- **Committing `node_modules`**: CI should `npm ci`, not use committed dependencies.
- **Red checks still merge**: branch protection must require status checks (Chapter 28).

## Local reproduction, caching, and concurrency

Debugging does not require pushing every time:

```bash
# requires Docker and the act tool
act pull_request
```

More often, run the command from `run:` locally first: `node scripts/check-links.mjs`. If the script works, suspect YAML.

Caching dependencies cuts time. Node:

```yaml
- uses: actions/setup-node@v7
  with:
    node-version: 22
    cache: npm
```

`cache` expects a lockfile such as `package-lock.json`; without one it fails looking for the cache path. For pnpm use `cache: pnpm` and install pnpm first.

Repeated pushes to the same branch make old runs pointless. Cancel them:

```yaml
concurrency:
  group: ci-${{ github.ref }}
  cancel-in-progress: true
```

Do not blindly set `cancel-in-progress: true` on deployment workflows; cancelling mid-deploy leaves half-published state. Chapter 20 sets Pages to `false`.

Matrix for multiple versions:

```yaml
strategy:
  matrix:
    node: [20, 22]
steps:
  - uses: actions/setup-node@v7
    with:
      node-version: ${{ matrix.node }}
```

Matrices multiply job count. Public repos are free but still have total-time and concurrency limits; private repos consume Actions minutes.

## Two common questions

**Workflow is green but the script actually failed?** Check exit codes. A script that catches exceptions and exits 0 is a success to Actions. On failure call `process.exit(1)` or let the error throw.

**Why are Secrets missing in a fork PR?** GitHub withholds repository Secrets from fork PRs by default. Do not require them on fork PR checks; if `pull_request_target` is unavoidable, restrict permissions and never execute untrusted code.

## One last piece of advice

Workflow files are code: change them through branches and PRs, not directly on main. Start minimal — one event, one job, one check command — then add matrices, caching, and concurrency. Every addition should answer: if it fails, can it actually block the problem? Otherwise it is reassurance, not a check.

Actions logs are the first crime scene: do not stop at red or green. Open the failed job, expand the failed step, and read the last 20 lines. Dependency download failures often succeed on rerun; then check network and version pinning.

## Two things to remember

1. Workflows live in `.github/workflows/*.yml` with `on`, `jobs`, `steps`; checkout first, then run commands.
2. Read-only permissions, pinned action versions, no secrets in logs; check workflows listen to both push and pull_request.

## Next chapter

[Chapter 20: Publish `my-site` to GitHub Pages →](20-github-pages.md)

**Exercise**: [Exercise 7: Using GitHub Actions](../exercises/exercise-7-github-actions.md) (Ready now; Exercise 12 builds a fuller CI/CD pipeline.)

# GitHub Actions Automation

> GitHub Actions is GitHub's built-in CI/CD platform. Learn it once, and you gain "push code, build/test/deploy automatically" superpowers. This guide covers workflow authoring from scratch with copy-paste templates.

## What is GitHub Actions?

GitHub Actions is GitHub's CI/CD platform. You define automation flows in YAML files under `.github/workflows/`, and GitHub's servers (runners) execute them. Use it for:

| Scenario | Example |
|----------|---------|
| **Continuous Integration (CI)** | Run tests, lint, type checks on every push |
| **Continuous Deployment (CD)** | Deploy to servers / clouds / Pages after tests pass |
| **Scheduled tasks** | Daily data updates, dependency security checks |
| **Collaboration automation** | Auto-label, close stale issues, generate release notes |
| **AI / Security** | Code scanning, dependency audits, Copilot code review |

**Why it matters:** free for public repos (private repos get monthly free minutes), deeply integrated with GitHub, and a huge ecosystem (thousands of ready-made Actions on [Marketplace](https://github.com/marketplace?type=actions)).

## Core Concepts

| Concept | Description | Analogy |
|---------|-------------|---------|
| **Workflow** | One automation flow, one YAML file | A pipeline |
| **Event** | What triggers the flow (push, PR, schedule...) | The on-switch |
| **Job** | A group of steps on an isolated runner | A workstation |
| **Step** | A single task (run a command or call an Action) | One action |
| **Action** | A reusable unit (community or your own) | A standard part |
| **Runner** | The machine executing jobs (GitHub-hosted or self-hosted) | The worker |

```
Event (push) ──▶ Workflow ──▶ Job 1 ──▶ Step 1 → Step 2 → Step 3
                              └──▶ Job 2 (parallel) ──▶ Step 1 → Step 2
```

## Quick Start: Your First Workflow

### File Structure

```
your-repo/
└── .github/
    └── workflows/
        └── ci.yml      # any filename works; GitHub auto-discovers it
```

### Minimal Template

```yaml
name: CI                          # workflow name (optional)

on:                               # trigger events
  push:
    branches: [ main ]
  pull_request:
    branches: [ main ]

jobs:
  build:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v7     # fetch code (needed in almost every workflow)
      - run: echo "Hello Actions!"
```

Push it, then open the **Actions** tab to see the run.

### Anatomy

```yaml
name: CI

on: [push, pull_request]          # shorthand: both push and PR trigger

jobs:
  build:
    runs-on: ubuntu-latest        # also windows-latest / macos-latest
    steps:
      - uses: actions/checkout@v7   # Step 1: use an Action

      - name: Setup Node.js
        uses: actions/setup-node@v7
        with:
          node-version: '22'
          cache: 'npm'               # auto-cache dependencies

      - name: Install and test
        run: |                       # Step 2: run shell commands
          npm ci
          npm test
```

> **`uses` vs `run`**: `uses` calls an Action (someone else's reusable code), `run` executes shell commands directly. A step uses one or the other.

## Trigger Events

### Common Events

```yaml
on:
  push:
    branches: [main]
    tags: ['v*']                  # also trigger on v-prefixed tags
  pull_request:
    branches: [main]
  schedule:                       # cron (UTC time)
    - cron: '0 0 * * *'           # daily at midnight
  workflow_dispatch:              # manual trigger button
    inputs:
      environment:
        description: 'Deploy environment'
        required: true
        default: 'staging'
        type: choice
        options: [staging, production]
  workflow_call:                  # reusable by other workflows
```

### Path Filters

```yaml
on:
  push:
    branches: [main]
    paths-ignore:                 # skip CI for docs-only changes
      - 'docs/**'
      - '*.md'
  pull_request:
    paths:
      - 'src/**'
```

### Cron Cheat Sheet

| Expression | Meaning |
|------------|---------|
| `'0 0 * * *'` | Daily at midnight |
| `'0 */6 * * *'` | Every 6 hours |
| `'0 9 * * 1'` | Mondays at 09:00 |
| `'0 0 1 * *'` | First day of month |

## Jobs

### Multiple Jobs and Dependencies

```yaml
jobs:
  build:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v7
      - run: npm ci && npm run build

  test:
    needs: build                   # waits for build to succeed
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v7
      - run: npm test

  deploy:
    needs: test
    if: github.ref == 'refs/heads/main'   # only on main
    runs-on: ubuntu-latest
    steps:
      - run: ./deploy.sh
```

- Jobs without `needs` run in **parallel**; with `needs` they run **sequentially**.
- If an upstream job fails, downstream jobs are skipped by default.

### Matrix Strategy

```yaml
jobs:
  test:
    runs-on: ubuntu-latest
    strategy:
      matrix:
        node-version: [18, 20, 22]
        os: [ubuntu-latest, windows-latest]
    steps:
      - uses: actions/checkout@v7
      - uses: actions/setup-node@v7
        with:
          node-version: ${{ matrix.node-version }}
      - run: npm test
```

This expands to `3 × 2 = 6` parallel jobs. Use `fail-fast: false` to keep others running when one fails.

### Environment Variables

```yaml
jobs:
  build:
    runs-on: ubuntu-latest
    env:                          # job-level
      NODE_ENV: test
    steps:
      - name: Step-level env
        env:
          MY_VAR: hello           # step-level
        run: echo $MY_VAR $NODE_ENV
```

### Conditional Steps

```yaml
steps:
  - name: Only on main
    if: github.ref == 'refs/heads/main'
    run: ./deploy.sh

  - name: On failure
    if: failure()
    run: echo "Build failed, send notification"
```

Built-in functions: `success()` (default), `failure()`, `always()`, `cancelled()`.

## Secrets and Variables

### Add a Secret

Repo **Settings → Secrets and variables → Actions → New repository secret**, then reference it:

```yaml
- name: Deploy
  env:
    API_KEY: ${{ secrets.API_KEY }}     # masked in logs
  run: ./deploy.sh
```

### Variables (non-sensitive)

```yaml
env:
  REGION: ${{ vars.REGION }}
```

### Environment Secrets

```yaml
jobs:
  deploy-prod:
    runs-on: ubuntu-latest
    environment: production             # Settings → Environments
    env:
      API_KEY: ${{ secrets.API_KEY }}   # only the production secret
```

> **Security note**: secrets are not passed to workflows triggered by `pull_request` from forks, preventing malicious PRs from stealing them.

## Caching Dependencies

```yaml
- name: Cache dependencies
  uses: actions/cache@v6
  with:
    path: ~/.npm
    key: ${{ runner.os }}-npm-${{ hashFiles('**/package-lock.json') }}
    restore-keys: |
      ${{ runner.os }}-npm-
```

**Simpler**: official setup actions support a `cache` parameter:

```yaml
- uses: actions/setup-node@v7
  with:
    node-version: '22'
    cache: 'npm'
```

## Artifacts (Pass Files Between Jobs)

```yaml
jobs:
  build:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v7
      - run: npm run build
      - uses: actions/upload-artifact@v7
        with:
          name: dist
          path: dist/

  deploy:
    needs: build
    runs-on: ubuntu-latest
    steps:
      - uses: actions/download-artifact@v8
        with:
          name: dist
      - run: ls -la dist/
```

## Permissions (Least Privilege)

```yaml
permissions:
  contents: read
  issues: write
  pull-requests: write
```

Restrict the default `GITHUB_TOKEN` to only what you need, reducing security risk.

## Concurrency Control

```yaml
concurrency:
  group: deploy-${{ github.ref }}
  cancel-in-progress: true
```

Recommended for deploy workflows to avoid overlapping deployments.

## Reusable Workflows

**Called workflow (`.github/workflows/reusable.yml`):**

```yaml
name: Reusable CI

on:
  workflow_call:
    inputs:
      node-version:
        type: string
        required: true
    secrets:
      NPM_TOKEN:
        required: true

jobs:
  test:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v7
      - uses: actions/setup-node@v7
        with:
          node-version: ${{ inputs.node-version }}
      - run: npm ci && npm test
        env:
          NPM_TOKEN: ${{ secrets.NPM_TOKEN }}
```

**Caller:**

```yaml
jobs:
  call-ci:
    uses: your-org/shared-workflows/.github/workflows/reusable.yml@main
    with:
      node-version: '22'
    secrets:
      NPM_TOKEN: ${{ secrets.NPM_TOKEN }}
```

## Common Templates

### Node.js

```yaml
name: Node.js CI

on: [push, pull_request]

jobs:
  test:
    runs-on: ubuntu-latest
    strategy:
      matrix:
        node-version: [18, 20, 22]
    steps:
      - uses: actions/checkout@v7
      - uses: actions/setup-node@v7
        with:
          node-version: ${{ matrix.node-version }}
          cache: 'npm'
      - run: npm ci
      - run: npm run build --if-present
      - run: npm test
```

### Python

```yaml
name: Python CI

on: [push, pull_request]

jobs:
  test:
    runs-on: ubuntu-latest
    strategy:
      matrix:
        python-version: ['3.11', '3.12', '3.13']
    steps:
      - uses: actions/checkout@v7
      - uses: actions/setup-python@v7
        with:
          python-version: ${{ matrix.python-version }}
          cache: 'pip'
      - run: pip install -r requirements.txt
      - run: pytest
```

### Deploy to GitHub Pages

```yaml
name: Deploy to GitHub Pages

on:
  push:
    branches: [main]

permissions:
  contents: read
  pages: write
  id-token: write

concurrency:
  group: pages
  cancel-in-progress: false

jobs:
  deploy:
    runs-on: ubuntu-latest
    environment:
      name: github-pages
      url: ${{ steps.deployment.outputs.page_url }}
    steps:
      - uses: actions/checkout@v7
      - uses: actions/configure-pages@v6
      - name: Build
        run: npm run build
      - uses: actions/upload-pages-artifact@v5
        with:
          path: './dist'
      - name: Deploy
        id: deployment
        uses: actions/deploy-pages@v5
```

### Docker Build and Push

```yaml
name: Build and push Docker image

on:
  push:
    tags: ['v*']

jobs:
  docker:
    runs-on: ubuntu-latest
    permissions:
      contents: read
      packages: write
    steps:
      - uses: actions/checkout@v7
      - uses: docker/setup-buildx-action@v4
      - uses: docker/login-action@v4
        with:
          registry: ghcr.io
          username: ${{ github.actor }}
          password: ${{ secrets.GITHUB_TOKEN }}
      - uses: docker/metadata-action@v6
        id: meta
        with:
          images: ghcr.io/${{ github.repository }}
          tags: type=semver,pattern={{version}}
      - uses: docker/build-push-action@v7
        with:
          push: true
          tags: ${{ steps.meta.outputs.tags }}
```

## OIDC: Keyless Cloud Deployments

Traditionally you stored cloud AccessKeys as GitHub secrets — a leak risk. **OIDC (OpenID Connect)** lets Actions obtain short-lived tokens directly from the cloud provider, with no long-term keys:

```yaml
jobs:
  deploy:
    runs-on: ubuntu-latest
    permissions:
      id-token: write
      contents: read
    steps:
      - uses: aws-actions/configure-aws-credentials@v6
        with:
          role-to-assume: arn:aws:iam::123456789012:role/github-actions
          aws-region: us-east-1
      - run: aws s3 sync ./dist s3://my-bucket
```

> See [GitHub Actions Advanced](W9-actions-advanced.md) and [DevOps in Practice](W15-devops.md) for details.

## Self-Hosted Runners

GitHub-hosted machines (`ubuntu-latest`, etc.) are the default. For specific hardware, intranet access or longer free minutes, self-host:

```bash
mkdir actions-runner && cd actions-runner
curl -o actions-runner.tar.gz -L https://github.com/actions/runner/releases/download/vX.Y.Z/actions-runner-linux-x64-X.Y.Z.tar.gz
tar xzf actions-runner.tar.gz
./config.sh --url https://github.com/USER/REPO --token TOKEN
./run.sh
```

Then target it with a label:

```yaml
runs-on: [self-hosted, linux, x64]
```

## Local Debugging

- **Logs**: repo Actions tab → run → expand a step.
- **Re-run**: **Re-run jobs** button.
- **Local simulation**: install [act](https://github.com/nektos/act) (`brew install act` / `choco install act-cli`):

```bash
act                 # simulate push
act pull_request    # simulate PR
act -l              # list jobs
```

## Security Best Practices

1. **Pin versions**: use `@v7` not `@main`; pin critical Actions to full SHAs (`@a1b2c3d...`).
2. **Least privilege**: grant only necessary `permissions`.
3. **Vet third-party Actions**: prefer official `actions/*` and trusted vendors.
4. **Keep secrets out of logs**: `${{ secrets.X }}` is auto-masked, but `echo $API_KEY` still leaks — never print secrets.
5. **PR triggers have no secrets by default**: use `workflow_run` or `pull_request_target` (carefully — it has security risks) for tasks needing secrets.

## Next Steps

- [GitHub Actions Advanced →](W9-actions-advanced.md)
- [Docker + GitHub Actions →](W17-docker-actions.md)
- [Exercise 7: Use GitHub Actions →](../exercises/exercise-7-github-actions.md)
- [GitHub Pages →](20-github-pages.md)

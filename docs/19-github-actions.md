# GitHub Actions 自动化

> GitHub Actions 是 GitHub 内置的 CI/CD 平台。学会它，你就拥有了"代码一推送，构建、测试、部署全自动跑起来"的能力。本篇从零讲透 Workflow 的写法，并给出可直接复制使用的模板。

## 什么是 GitHub Actions？

GitHub Actions 是 GitHub 的 CI/CD（持续集成 / 持续交付）平台，用 YAML 文件在 `.github/workflows/` 目录下定义自动化流程，由 GitHub 的服务器（Runner）来执行。你可以用它做：

| 场景 | 例子 |
|------|------|
| **持续集成（CI）** | 每次推送自动跑测试、lint、类型检查 |
| **持续部署（CD）** | 测试通过后自动部署到服务器 / 云平台 / Pages |
| **定时任务** | 每天定时更新数据、检查依赖安全 |
| **自动化协作** | 自动打标签、关闭过期 Issue、生成发布说明 |
| **AI / 安全** | 代码扫描、依赖审计、Copilot 代码审查 |

**核心优势：** 免费（公共仓库完全免费，私有仓库每月有免费额度）、和 GitHub 深度集成、生态丰富（[Marketplace](https://github.com/marketplace?type=actions) 有上万个现成 Action）。

## 基本概念

| 概念 | 说明 | 类比 |
|------|------|------|
| **Workflow** | 一个自动化流程，一个 YAML 文件 | 一条流水线 |
| **Event** | 触发流程的事件（push、PR、定时…） | 流水线的开关 |
| **Job** | 一组步骤，在独立 Runner 上执行 | 流水线上的一个工位 |
| **Step** | 单个任务（跑命令或调用 Action） | 工位上的一个动作 |
| **Action** | 可复用的工作单元（社区或自己写） | 标准零件 |
| **Runner** | 执行 Job 的机器（GitHub 托管或自托管） | 干活的人 |

```
Event (push) ──▶ Workflow ──▶ Job 1 ──▶ Step 1 → Step 2 → Step 3
                              └──▶ Job 2（可并行）──▶ Step 1 → Step 2
```

## 快速上手：第一个 Workflow

### 文件结构

```
你的仓库/
└── .github/
    └── workflows/
        └── ci.yml      # 文件名随意，GitHub 会自动发现
```

### 最小模板

```yaml
name: CI                        # Workflow 名称（可选，默认取文件名）

on:                             # 触发事件
  push:
    branches: [ main ]          # 推送到 main 时触发
  pull_request:
    branches: [ main ]          # 针对 main 的 PR 时触发

jobs:
  build:                        # Job 名称
    runs-on: ubuntu-latest      # 运行环境
    steps:
      - uses: actions/checkout@v7     # 拉取代码（几乎每个 Workflow 都要）
      - run: echo "Hello Actions!"    # 执行 shell 命令
```

把上面文件推送到 GitHub 后，进入仓库 **Actions** 标签页即可看到运行结果。

### 一步步拆解

```yaml
name: CI

on: [push, pull_request]        # 简写：push 和 PR 都触发

jobs:
  build:
    runs-on: ubuntu-latest      # 也可选 windows-latest / macos-latest
    steps:
      # 步骤 1：用现成的 Action 拉取代码
      - uses: actions/checkout@v7

      # 步骤 2：设置语言环境（以 Node.js 为例）
      - name: Setup Node.js
        uses: actions/setup-node@v7
        with:
          node-version: '22'
          cache: 'npm'               # 自动缓存依赖

      # 步骤 3：跑命令（run 里的多条命令用 | 写多行）
      - name: Install and test
        run: |
          npm ci
          npm test
```

> **`uses` 与 `run` 的区别**：`uses` 调用一个 Action（复用别人的代码），`run` 直接在 Runner 上执行 shell 命令。一个 Step 只能二选一。

## 触发事件详解

### 常用事件

```yaml
on:
  push:                          # 推送
    branches: [main]             # 只监听 main 分支
    tags: ['v*']                 # 推 v 开头的标签也触发
  pull_request:                  # PR 的打开、推送、重新打开
    branches: [main]
  schedule:                      # 定时（UTC 时间，cron 语法）
    - cron: '0 0 * * *'          # 每天 0 点
  workflow_dispatch:             # 手动触发（网页上点按钮）
    inputs:                      # 手动触发时可传参数
      environment:
        description: '部署环境'
        required: true
        default: 'staging'
        type: choice
        options: [staging, production]
  workflow_call:                 # 被其他 Workflow 复用（见"可复用工作流"）
```

### 事件过滤

```yaml
on:
  push:
    branches: [main]
    # 忽略某些路径（文档改动不触发 CI）
    paths-ignore:
      - 'docs/**'
      - '*.md'
  pull_request:
    paths:                       # 只有这些路径改动才触发
      - 'src/**'
```

### 定时任务 cron 速查

| 表达式 | 含义 |
|--------|------|
| `'0 0 * * *'` | 每天 0 点 |
| `'0 */6 * * *'` | 每 6 小时 |
| `'0 9 * * 1'` | 每周一 9 点 |
| `'0 0 1 * *'` | 每月 1 号 |

## Job 配置

### 多个 Job 与依赖

```yaml
jobs:
  build:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v7
      - run: npm ci && npm run build

  test:
    needs: build                  # test 等 build 成功后才跑
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v7
      - run: npm test

  deploy:
    needs: test
    if: github.ref == 'refs/heads/main'   # 仅 main 分支部署
    runs-on: ubuntu-latest
    steps:
      - run: ./deploy.sh
```

- 没有 `needs` 的 Job **并行**执行；有 `needs` 的**串行**执行。
- 上游 Job 失败，下游 Job 默认跳过。

### Matrix 矩阵（一套配置多环境测试）

```yaml
jobs:
  test:
    runs-on: ubuntu-latest
    strategy:
      matrix:
        node-version: [18, 20, 22]       # 三个版本各跑一次
        os: [ubuntu-latest, windows-latest]
    steps:
      - uses: actions/checkout@v7
      - uses: actions/setup-node@v7
        with:
          node-version: ${{ matrix.node-version }}
      - run: npm test
```

上面会生成 `3 × 2 = 6` 个并行任务。`fail-fast: false` 可关闭"一个失败全部取消"。

### 环境变量

```yaml
jobs:
  build:
    runs-on: ubuntu-latest
    env:                           # Job 级环境变量
      NODE_ENV: test
    steps:
      - name: Step-level env
        env:
          MY_VAR: hello            # Step 级环境变量
        run: echo $MY_VAR $NODE_ENV
```

### 条件执行

```yaml
steps:
  - name: Only on main
    if: github.ref == 'refs/heads/main'
    run: ./deploy.sh

  - name: Skip on failure
    if: failure()
    run: echo "失败了，发通知"
```

内置函数：`success()`（默认）、`failure()`、`always()`、`cancelled()`。

## Secrets 与 Variables

### 添加密钥

仓库 **Settings → Secrets and variables → Actions → New repository secret**，添加后引用：

```yaml
- name: Deploy
  env:
    API_KEY: ${{ secrets.API_KEY }}     # 密钥：日志中会打码
  run: ./deploy.sh
```

### Variables（非敏感配置）

```yaml
env:
  REGION: ${{ vars.REGION }}            # 普通变量：日志可见
```

### 环境级密钥（Environment secrets）

生产环境密钥和开发环境分开：

```yaml
jobs:
  deploy-prod:
    runs-on: ubuntu-latest
    environment: production             # 对应 Settings → Environments
    env:
      API_KEY: ${{ secrets.API_KEY }}   # 只取 production 环境的密钥
```

> **安全提示**：密钥不会传给 PR 分支触发的工作流（`pull_request` 事件默认拿不到 secrets），防止恶意 PR 窃取密钥。

## 缓存依赖（大幅提速）

```yaml
- name: Cache dependencies
  uses: actions/cache@v6
  with:
    path: ~/.npm                       # 要缓存的目录
    key: ${{ runner.os }}-npm-${{ hashFiles('**/package-lock.json') }}
    restore-keys: |
      ${{ runner.os }}-npm-
```

- `key` 命中才复用缓存；否则用 `restore-keys` 找近似缓存。
- **更省事**：`setup-node` / `setup-python` 等官方 Action 直接支持 `cache` 参数：

```yaml
- uses: actions/setup-node@v7
  with:
    node-version: '22'
    cache: 'npm'                       # 自动缓存 node_modules 依赖
```

## Artifacts（在 Job 之间传文件）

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

## 权限控制（最小权限原则）

```yaml
permissions:
  contents: read          # 默认只读代码
  # 需要写 Issue/PR 时再单独放开
  issues: write
  pull-requests: write
```

GitHub 默认给 Workflow 的 `GITHUB_TOKEN` 较宽权限，建议在 Workflow 顶部显式收紧，降低安全风险。

## 并发控制

```yaml
concurrency:
  group: deploy-${{ github.ref }}   # 同一组只保留最新一个运行
  cancel-in-progress: true          # 取消正在运行的旧任务
```

部署类 Workflow 建议加上，避免同时部署互相覆盖。

## 可复用工作流（Workflow 复用）

把公共流程抽出来，其他仓库调用：

**被调用方（`.github/workflows/reusable.yml`）：**

```yaml
name: Reusable CI

on:
  workflow_call:                # 声明可被调用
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

**调用方：**

```yaml
jobs:
  call-ci:
    uses: your-org/shared-workflows/.github/workflows/reusable.yml@main
    with:
      node-version: '22'
    secrets:
      NPM_TOKEN: ${{ secrets.NPM_TOKEN }}
```

## 常见工作流模板

### Node.js 项目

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

### Python 项目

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

### 部署到 GitHub Pages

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

### Docker 镜像构建并推送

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

## OIDC：无密钥部署到云平台

传统方式要把云平台 AccessKey 存成 GitHub Secrets，有泄露风险。**OIDC（OpenID Connect）** 让 GitHub Actions 直接从云平台获取短期令牌，无需长期密钥：

```yaml
jobs:
  deploy:
    runs-on: ubuntu-latest
    permissions:
      id-token: write     # 关键：允许获取 OIDC 令牌
      contents: read
    steps:
      - uses: aws-actions/configure-aws-credentials@v6
        with:
          role-to-assume: arn:aws:iam::123456789012:role/github-actions
          aws-region: us-east-1
      - run: aws s3 sync ./dist s3://my-bucket
```

> 详细配置见 [GitHub Actions 高级用法](W9-actions-advanced.md) 与 [DevOps 实战](W15-devops.md)。

## 自托管 Runner

默认用 GitHub 托管机器（`ubuntu-latest` 等）。若需要特定硬件、内网访问或更长免费时长，可自托管：

```bash
# 在目标机器上安装 runner（仓库 Settings → Actions → Runners → New self-hosted runner）
mkdir actions-runner && cd actions-runner
curl -o actions-runner.tar.gz -L https://github.com/actions/runner/releases/download/vX.Y.Z/actions-runner-linux-x64-X.Y.Z.tar.gz
tar xzf actions-runner.tar.gz
./config.sh --url https://github.com/你的用户名/你的仓库 --token TOKEN
./run.sh
```

然后在 Workflow 中用标签指定：

```yaml
runs-on: [self-hosted, linux, x64]
```

## 本地调试

- **看日志**：仓库 Actions 标签页 → 某次运行 → 展开 Step，可看每条命令输出。
- **重新运行**：右上角 **Re-run jobs**。
- **本地模拟**：安装 [act](https://github.com/nektos/act)（`brew install act` / `choco install act-cli`），本地跑 Workflow：

```bash
act                 # 模拟 push 事件
act pull_request    # 模拟 PR 事件
act -l              # 列出所有 Job
```

## 安全最佳实践

1. **固定版本**：用 `@v7` 而非 `@main`，关键 Action 可固定到完整 SHA（`@a1b2c3d...`）防篡改。
2. **最小权限**：`permissions` 只给必要权限。
3. **第三方 Action 先审再用**：优先官方 `actions/*` 和知名厂商。
4. **密钥不入日志**：日志中 `${{ secrets.X }}` 会自动打码，但 `run` 里 `echo $API_KEY` 仍可能泄露——别打印密钥。
5. **PR 触发默认无密钥**：需要密钥的任务用 `workflow_run` 或 `pull_request_target`（慎用，有安全风险）。

## 下一步

- [GitHub Actions 高级用法 →](W9-actions-advanced.md)
- [Docker + GitHub Actions 容器化 →](W17-docker-actions.md)
- [练习 7：使用 GitHub Actions →](../exercises/exercise-7-github-actions.md)
- [GitHub Pages 静态网站 →](20-github-pages.md)

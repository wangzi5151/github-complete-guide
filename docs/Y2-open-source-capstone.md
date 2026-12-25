# 开源项目毕业设计：从零发布一个可维护的 RepoPulse

> **层次**：进阶支线（选读） · 读完主线相关章节再查
>
> **怎么读**：这一篇是查阅型内容，遇到问题按标题定位，不必从头读到尾。

> 学完 100 多篇教程后，真正拉开差距的不是“知道多少命令”，而是能否独立把一个想法做成别人愿意使用、愿意贡献、也敢放心依赖的开源项目。本篇是一条 7 天毕业设计路线：你将用 GitHub 完成需求收敛、代码实现、测试、CI、安全、文档、发布和运营，最终交付一个真正可安装、可验证、可持续维护的 v1.0.0。

## 为什么需要一个毕业项目

零散练习解决的是“这个功能怎么用”，毕业项目解决的是“这些功能如何协同”。一个可维护的开源项目至少同时满足四件事：

| 维度 | 要回答的问题 | 对应能力 |
|------|--------------|----------|
| 可用 | 别人能否在 5 分钟内安装并得到正确结果？ | 代码、测试、版本、发布 |
| 可信 | 项目是否透明、安全、可复现？ | CI、权限、依赖治理、安全策略 |
| 可参与 | 新贡献者能否知道从哪里开始？ | README、Issue、PR 模板、贡献指南 |
| 可持续 | 半年后是否还有人能接手？ | 变更记录、路线图、维护约定、复盘 |

毕业项目的目标不是做“大”，而是做“完整”。一个范围很小但闭环完整的仓库，比一个功能很多却无法安装、没有测试、发布靠手动上传压缩包的项目更有价值。

---

## 项目目标：RepoPulse

你要实现一个零第三方运行时依赖的 Python 命令行工具 **RepoPulse**，用于检查一个仓库是否具备最基本的开源健康度。

```bash
$ repo-pulse . --min-score 80
RepoPulse 仓库健康报告
路径: /home/dev/repo-pulse
--------------------------------------------------
[通过] README.md                15/15  项目说明
[通过] LICENSE                  15/15  开源许可证
[通过] CONTRIBUTING.md          10/10  贡献指南
[通过] CODE_OF_CONDUCT.md       10/10  行为准则
[通过] SECURITY.md              10/10  安全策略
[通过] .github/PULL_REQUEST_TEMPLATE.md  5/5   PR 模板
[通过] .github/ISSUE_TEMPLATE            5/5   Issue 模板
[通过] .github/workflows                 20/20 持续集成
[通过] tests                             10/10 自动化测试
--------------------------------------------------
总分: 100/100
```

选择这个题目有三个好处：

1. **范围可控**：不需要前端、数据库或云账号，一台电脑即可完成。
2. **覆盖面广**：会自然用到 Git 分支、Issue、PR、Actions、权限、测试、标签、Release 和安全策略。
3. **可公开展示**：产物是一个能安装、能运行、有测试和发布记录的真实项目，而不是一份“学习笔记”。

> 你不需要严格照抄本文的实现。可以换成 Markdown 链接检查器、许可证检查器、Commit 规范检查器等同类工具，但必须保持“小范围、可验证、可发布”的原则。

---

## 最终交付物：Definition of Done

只有下面清单全部满足，才算完成毕业设计：

- [ ] 一个公开 GitHub 仓库，默认分支为 `main`
- [ ] 可安装的 Python 包，命令行入口为 `repo-pulse`
- [ ] 至少 8 个有效的自动化测试，覆盖正常与异常路径
- [ ] CI 在 Python 3.10、3.11、3.12 上全部通过
- [ ] 开启 CodeQL 或等效的静态安全扫描
- [ ] 默认分支禁止直接推送，PR 必须通过 CI
- [ ] 完整的 README、LICENSE、CONTRIBUTING、CODE_OF_CONDUCT、SECURITY
- [ ] Issue 模板、PR 模板、至少 5 个带标签的 Issue
- [ ] 至少 3 个通过 PR 合并的功能变更，而不是全部直接提交到 `main`
- [ ] `v1.0.0` Release，包含构建产物和 SHA-256 校验文件
- [ ] 一份 CHANGELOG 和一份后续维护计划
- [ ] 一次公开复盘，说明取舍、问题和下一步

---

## 7 天路线

不必真的连续 7 天完成。建议每天投入 1 到 2 小时，并把“当天产物”作为一次可审查的提交。

| 天数 | 主题 | 当天产物 | 对应教程 |
|:----:|------|----------|----------|
| 第 1 天 | 收敛范围，建立仓库 | 问题陈述、范围清单、初始 Issue | [创建和管理仓库](14-create-repo.md)、[GitHub Projects](21-github-projects.md) |
| 第 2 天 | 完成最小可用版本 | 可运行的 CLI 与项目骨架 | [暂存与提交](08-add-commit.md)、[分支操作](10-branching.md) |
| 第 3 天 | 测试与代码审查 | 测试套件、第一个功能 PR | [Pull Request](17-pull-requests.md)、[Code Review](18-code-review.md) |
| 第 4 天 | CI 与安全基线 | 多版本 CI、CodeQL、依赖策略 | [GitHub Actions](19-github-actions.md)、[安全与权限](28-security-permissions.md) |
| 第 5 天 | 文档与社区入口 | 完整仓库文档、模板、路线图 | [README 与文档](15-readme-docs.md)、[开源协议](X7-open-source-licenses-guide.md) |
| 第 6 天 | 发布 v1.0.0 | 标签、Release、校验和 | [标签与发布](25-tags-releases.md) |
| 第 7 天 | 发布、复盘与维护 | 公开展示、复盘、维护计划 | [开源项目管理](Y1-open-source-project-management.md) |

时间紧时，可以把第 2 至 4 天合并，但不要删除测试、PR 和发布环节。它们正是毕业项目与“写完一段代码”之间的区别。

---

## 第 1 天：先定义问题，再创建仓库

### 1.1 写一份一句话问题陈述

在创建仓库前，先写清楚三句话：

```text
目标用户：想快速判断一个小型开源仓库是否值得参与的开发者。
核心痛点：健康度信息分散在多个文件中，逐项检查费时且容易遗漏。
成功标准：用户安装后运行一条命令，10 秒内得到 0-100 分和可操作的改进建议。
```

如果一句话说不清目标用户和成功标准，说明范围仍然太大。此时应删功能，而不是加功能。

### 1.2 明确“做什么”和“不做什么”

| 范围内（v1.0） | 范围外（以后再说） |
|----------------|--------------------|
| 检查固定的一组仓库文件 | 调用 GitHub API 远程扫描 |
| 输出终端文本和 JSON | 构建 Web 仪表盘 |
| 本地目录检查 | 自动修复缺失文件 |
| Python 3.10+ | 支持所有语言 |

“不做什么”不是能力不足，而是对交付负责。把所有想法先放进 Issue，不要塞进 v1.0。

### 1.3 创建仓库并保护默认分支

```bash
mkdir repo-pulse
cd repo-pulse
git init -b main

# 创建公开仓库，并把当前目录推送为 origin/main
gh repo create repo-pulse --public --source=. --remote=origin --push
```

然后在 GitHub 仓库的 **Settings → Rules → Rulesets** 中为 `main` 建立规则：

- 禁止删除默认分支
- 禁止强制推送
- 合并前必须创建 Pull Request
- 至少 1 人批准（个人项目可先要求 0 人，但必须要求 CI 通过）
- 合并后自动删除已合并分支

规则的意义是让“正确流程”成为默认路径。即使只有你一个人开发，也坚持通过 PR 合并，这样 Release 记录、审查意见和 CI 结果才可追溯。

### 1.4 把计划变成可追踪的 Issue

至少创建以下 Issue，并使用 `enhancement`、`documentation`、`testing`、`security` 等标签：

```bash
gh issue create --title "feat: 实现仓库文件检查与评分" \
  --body "按权重检查 README、LICENSE、贡献指南等文件，输出总分。" \
  --label enhancement

gh issue create --title "test: 覆盖空仓库与满分仓库" \
  --body "使用临时目录构造两种极端场景，验证评分边界。" \
  --label testing

gh issue create --title "docs: 编写安装、使用与贡献说明" \
  --body "让新用户能在 5 分钟内完成安装并运行第一条命令。" \
  --label documentation
```

Issue 不需要写得像合同，但必须让未来的你（或贡献者）知道“完成是什么样”。

---

## 第 2 天：实现最小可用版本

### 2.1 建立可安装的项目骨架

```text
repo-pulse/
├── .github/
│   ├── ISSUE_TEMPLATE/
│   ├── workflows/
│   └── PULL_REQUEST_TEMPLATE.md
├── repo_pulse/
│   ├── __init__.py
│   ├── __main__.py
│   ├── checks.py
│   └── cli.py
├── tests/
│   └── test_checks.py
├── CHANGELOG.md
├── CONTRIBUTING.md
├── LICENSE
├── README.md
├── SECURITY.md
└── pyproject.toml
```

先提交骨架，再实现逻辑。小步提交让每个 PR 都容易审查，也方便出问题时回退。

`pyproject.toml` 使用标准构建配置，不引入运行时依赖：

```toml
[build-system]
requires = ["setuptools>=69"]
build-backend = "setuptools.build_meta"

[project]
name = "repo-pulse"
version = "0.1.0"
description = "A tiny repository health checker for open source projects."
readme = "README.md"
requires-python = ">=3.10"
dependencies = []

[project.scripts]
repo-pulse = "repo_pulse.cli:main"

[tool.setuptools.packages.find]
include = ["repo_pulse*"]
```

### 2.2 把检查规则写成数据

`repo_pulse/checks.py`：

```python
from pathlib import Path

CHECKS = (
    ("README.md", "file", 15, "项目说明"),
    ("LICENSE", "file", 15, "开源许可证"),
    ("CONTRIBUTING.md", "file", 10, "贡献指南"),
    ("CODE_OF_CONDUCT.md", "file", 10, "行为准则"),
    ("SECURITY.md", "file", 10, "安全策略"),
    (".github/PULL_REQUEST_TEMPLATE.md", "file", 5, "PR 模板"),
    (".github/ISSUE_TEMPLATE", "dir", 5, "Issue 模板"),
    (".github/workflows", "dir", 20, "持续集成"),
    ("tests", "dir", 10, "自动化测试"),
)

def evaluate(root: Path) -> dict:
    """Return a deterministic repository health report."""
    if not root.exists() or not root.is_dir():
        raise ValueError(f"not a directory: {root}")

    checks = []
    for relative, kind, weight, label in CHECKS:
        target = root / relative
        passed = target.is_dir() if kind == "dir" else target.is_file()
        checks.append(
            {
                "path": relative,
                "label": label,
                "weight": weight,
                "passed": passed,
            }
        )

    score = sum(item["weight"] for item in checks if item["passed"])
    return {"root": str(root.resolve()), "score": score, "checks": checks}
```

这段代码刻意保持简单：规则可读、输出稳定、没有网络请求。复杂度应该来自真实需求，而不是为了炫技。

### 2.3 提供可脚本化的命令行接口

`repo_pulse/cli.py`：

```python
import argparse
import json
from pathlib import Path

from .checks import evaluate

def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(
        prog="repo-pulse",
        description="Check the health of a repository.",
    )
    parser.add_argument("path", nargs="?", default=".", help="repository path")
    parser.add_argument("--min-score", type=int, default=80)
    parser.add_argument("--json", action="store_true", help="print JSON")
    args = parser.parse_args(argv)

    report = evaluate(Path(args.path))

    if args.json:
        print(json.dumps(report, ensure_ascii=False, indent=2))
    else:
        print(f"RepoPulse 仓库健康报告\n路径: {report['root']}\n" + "-" * 50)
        for item in report["checks"]:
            status = "通过" if item["passed"] else "缺失"
            print(f"[{status}] {item['path']:<36} {item['weight']:>2}/"
                  f"{item['weight']:<2} {item['label']}")
        print("-" * 50)
        print(f"总分: {report['score']}/100")

    return 0 if report["score"] >= args.min_score else 1
```

`repo_pulse/__main__.py` 只需三行，让 `python -m repo_pulse` 也能运行：

```python
from .cli import main

raise SystemExit(main())
```

安装并验证：

```bash
python -m pip install -e .
repo-pulse . --min-score 40
python -m repo_pulse . --json
```

此时项目还不完整，CI 阈值可以先设为 40。随着文档补齐，再逐步提高到 80。阈值不是装饰品，它应该真实约束合并条件。

---

## 第 3 天：用测试定义“正确”，用 PR 管理变化

### 3.1 至少覆盖两个极端场景

`tests/test_checks.py`：

```python
import tempfile
import unittest
from pathlib import Path

from repo_pulse.checks import evaluate

class RepoPulseTest(unittest.TestCase):
    def test_empty_repository_scores_zero(self):
        with tempfile.TemporaryDirectory() as tmp:
            report = evaluate(Path(tmp))
            self.assertEqual(report["score"], 0)
            self.assertEqual(len(report["checks"]), 9)

    def test_complete_repository_scores_100(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            for name in ("README.md", "LICENSE", "CONTRIBUTING.md",
                         "CODE_OF_CONDUCT.md", "SECURITY.md"):
                (root / name).write_text("placeholder", encoding="utf-8")

            (root / ".github" / "ISSUE_TEMPLATE").mkdir(parents=True)
            (root / ".github" / "workflows").mkdir()
            (root / ".github" / "PULL_REQUEST_TEMPLATE.md").write_text(
                "placeholder", encoding="utf-8"
            )
            (root / "tests").mkdir()

            report = evaluate(root)
            self.assertEqual(report["score"], 100)
            self.assertTrue(all(item["passed"] for item in report["checks"]))

    def test_file_path_is_rejected(self):
        with tempfile.TemporaryDirectory() as tmp:
            file_path = Path(tmp) / "README.md"
            file_path.write_text("x", encoding="utf-8")
            with self.assertRaises(ValueError):
                evaluate(file_path)
```

继续补充测试：目录名大小写、缺少单个文件、JSON 字段稳定性、`--min-score` 的退出码。测试不是给老师看的，而是让你敢于重构。

### 3.2 从一个分支完成一个功能

```bash
git switch -c feat/repo-checks
git add repo_pulse tests pyproject.toml
git commit -m "feat: add repository health checks"

git push -u origin feat/repo-checks
gh pr create --fill
```

在 PR 描述中写清：

```markdown
## 改了什么
- 新增 9 项仓库健康检查
- 提供文本与 JSON 输出
- 增加空仓库、满分仓库和非法路径测试

## 怎么验证
python -m unittest discover -s tests -v
repo-pulse . --min-score 40

## 风险与取舍
- v1 只检查本地文件，不访问 GitHub API
- 评分为固定权重，后续可通过配置文件扩展

Closes #1
Closes #2
```

即使没有人审查，也请自己以审查者视角读一遍 diff。关注三件事：有没有泄露密钥、有没有无关的大规模格式化、失败路径是否有人处理。

---

## 第 4 天：让 CI 成为合并门槛

### 4.1 多版本测试

`.github/workflows/ci.yml`：

```yaml
name: CI

on:
  push:
    branches: [main]
  pull_request:

permissions:
  contents: read

concurrency:
  group: ci-${{ github.ref }}
  cancel-in-progress: true

jobs:
  test:
    runs-on: ubuntu-latest
    strategy:
      fail-fast: false
      matrix:
        python-version: ["3.10", "3.11", "3.12"]
    steps:
      - uses: actions/checkout@v7
      - uses: actions/setup-python@v7
        with:
          python-version: ${{ matrix.python-version }}
          cache: pip
      - name: Install package
        run: python -m pip install -e .
      - name: Run tests
        run: python -m unittest discover -s tests -v
      - name: Dogfood the checker
        run: repo-pulse . --min-score 40  # 第 5 天文档补齐后提高到 80
```

注意 `permissions: contents: read`。大多数测试工作流只需要读取代码；默认令牌权限越少，被利用的空间越小。

### 4.2 加入静态安全扫描

`.github/workflows/codeql.yml`：

```yaml
name: CodeQL

on:
  push:
    branches: [main]
  pull_request:
  schedule:
    - cron: "23 4 * * 1"

permissions:
  actions: read
  contents: read
  security-events: write

jobs:
  analyze:
    runs-on: ubuntu-latest
    strategy:
      matrix:
        language: ["python"]
    steps:
      - uses: actions/checkout@v7
      - uses: github/codeql-action/init@v3
        with:
          languages: ${{ matrix.language }}
      - uses: github/codeql-action/analyze@v3
```

如果仓库启用了 CodeQL 默认设置，就不必重复添加工作流。关键不是“多一个 YAML”，而是合并前能在 Security 页面看到扫描结果。

### 4.3 管理依赖与供应链

即使当前零依赖，也要为未来做准备：

- 开启 Dependabot alerts 与 security updates
- 开启 Dependabot version updates，按月检查 GitHub Actions
- 对 PR 使用 dependency review，阻止高风险依赖进入
- 固定 Actions 到可信版本；高安全要求项目可固定到完整 commit SHA

`.github/dependabot.yml`：

```yaml
version: 2
updates:
  - package-ecosystem: "github-actions"
    directory: "/"
    schedule:
      interval: "monthly"
    groups:
      actions:
        patterns: ["*"]
  - package-ecosystem: "pip"
    directory: "/"
    schedule:
      interval: "monthly"
```

依赖自动更新不是“无脑合并”。补丁更新也要等 CI 变绿，并确认变更范围符合预期。

---

## 第 5 天：把“能运行”变成“别人能用”

### 5.1 README 的首屏决定别人是否继续

一个合格的项目首页应在首屏回答五个问题：

1. 这是什么？
2. 解决什么问题？
3. 如何安装？
4. 如何运行一条最小示例？
5. 从哪里贡献或提问？

推荐结构：

```markdown
# RepoPulse

一句话说明：检查开源仓库的健康度，并给出可执行的改进建议。

[安装](#安装) · [使用](#使用) · [贡献](CONTRIBUTING.md) · [安全策略](SECURITY.md)

## 安装
...

## 使用
...

## 评分规则
...

## 贡献
...

## 许可证
MIT
```

不要在 README 里写未经测试的“未来功能”。Roadmap 放在单独章节或 Issue 中，并明确标注“计划中”。

### 5.2 社区文件不是形式主义

| 文件 | 作用 | 最小内容 |
|------|------|----------|
| `CONTRIBUTING.md` | 告诉贡献者如何准备环境和提交 PR | 开发命令、测试命令、提交规范、审查预期 |
| `CODE_OF_CONDUCT.md` | 说明可接受与不可接受的行为 | 联系渠道、处理方式 |
| `SECURITY.md` | 告诉研究者如何私下报告漏洞 | 支持版本、报告方式、响应时间 |
| `CHANGELOG.md` | 告诉用户每个版本变了什么 | 按版本记录新增、修复、破坏性变更 |
| `LICENSE` | 明确他人可以如何使用代码 | 推荐 MIT、Apache-2.0 等标准许可证 |

模板可以直接参考 [Issue/PR 模板指南](W3-issue-pr-templates.md) 与 [开源协议完全指南](X7-open-source-licenses-guide.md)。不要复制一堆自己都不理解的条款；先选择标准文本，再补项目特有说明。

文档补齐后，把 CI 中的 `repo-pulse . --min-score 40` 提高到 `80`，并提交一个单独 PR。阈值的变化本身就是一条可审查的项目成熟度记录。

### 5.3 设计“第一个贡献”

给新手准备 3 个真正可完成的 `good first issue`：

- 为 `--json` 输出增加一个字段说明
- 为 Windows 路径补一条测试
- 改进一条错误提示并补充截图

每个 Issue 应包含：背景、期望行为、涉及文件、验证命令、完成标准。不要让新手靠猜。

---

## 第 6 天：发布一个可验证的 v1.0.0

### 6.1 版本号表达兼容性

遵循语义化版本：

- `MAJOR`：不兼容的 CLI 参数或 JSON 结构变更
- `MINOR`：向后兼容的新检查项或新参数
- `PATCH`：向后兼容的修复

v1.0.0 的含义不是“功能全了”，而是“你愿意为当前公开接口承担兼容责任”。

### 6.2 用标签触发 Release

`.github/workflows/release.yml`：

```yaml
name: Release

on:
  push:
    tags: ["v*.*.*"]

permissions:
  contents: write

jobs:
  release:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v7
        with:
          fetch-depth: 0
      - uses: actions/setup-python@v7
        with:
          python-version: "3.12"
      - name: Build distributions
        run: |
          python -m pip install --upgrade build
          python -m build
          cd dist
          sha256sum * > SHA256SUMS.txt
      - name: Publish GitHub Release
        env:
          GH_TOKEN: ${{ github.token }}
          GH_REPO: ${{ github.repository }}
        run: gh release create "$GITHUB_REF_NAME" dist/* --generate-notes --verify-tag
```

发布前执行：

```bash
git switch main
git pull --ff-only
git tag -a v1.0.0 -m "RepoPulse v1.0.0"
git push origin v1.0.0
```

发布后必须做一次消费者验证，而不是只看 Actions 是绿色：

```bash
python -m venv /tmp/repopulse-check
source /tmp/repopulse-check/bin/activate
pip install https://github.com/OWNER/repo-pulse/releases/download/v1.0.0/repo_pulse-1.0.0-py3-none-any.whl
repo-pulse --help
repo-pulse . --json | python -m json.tool
```

把实际安装命令写进 README。发布不是“上传完就结束”，而是“陌生用户能按文档复现”。

### 6.3 发布说明要面向用户

Release Notes 至少包含：

```markdown
## 新增
- 支持 9 项仓库健康检查
- 支持 `--json` 输出

## 修复
- 修复非法路径导致的 traceback

## 升级说明
- 从 v0.x 升级无需修改命令
```

内部重构细节可以放，但不要只写“refactor code”。用户关心的是行为和兼容性。

---

## 第 7 天：发布、复盘与长期维护

### 7.1 做一次“陌生人测试”

把仓库链接发给一个不了解项目的朋友，只给 README，不给口头提示，观察他能否完成：

1. 找到安装命令
2. 成功运行一次
3. 理解评分含义
4. 知道如何报告问题

卡在哪一步，就改哪里。这比继续加功能更有价值。

### 7.2 复盘模板

```markdown
## 原计划
用 7 天完成 RepoPulse v1.0.0。

## 实际结果
延后 2 天，主要卡在 Release 工作流的文件通配符。

## 做对了什么
- 先收敛范围，没有被 Web 仪表盘分散注意力
- 用测试固定评分边界
- 每个功能都通过 PR 合并

## 做得不好
- README 一开始只写了开发者视角
- CI 权限最初给了 write，后来才收紧
- 没有提前设计 JSON 结构，导致一次不兼容变更

## 下一步
- 增加配置文件支持
- 为 Windows 增加 CI
- 邀请 2 位早期用户试用
```

公开复盘不是暴露缺点，而是展示你如何判断、修正和迭代。对开源项目而言，这种透明度本身就是可信度。

### 7.3 维护约定

- 每月检查一次 Dependabot 与安全告警
- 每季度回顾 Issue，关闭无法复现或不再计划的事项
- 在 README 或 `GOVERNANCE.md` 中写清维护者、响应预期与决策方式
- 破坏性变更提前一个 MINOR 版本预告
- 长期不维护时，明确归档或寻找接任者，不要留下“看起来活跃但无人响应”的仓库

---

## 验收评分表

| 项目 | 合格（60） | 良好（80） | 优秀（100） |
|------|------------|------------|-------------|
| 范围 | 能运行 | 有明确非目标 | 有版本边界与后续计划 |
| 代码 | 单文件能跑 | 模块清晰、有类型提示 | 可安装、可扩展、错误可读 |
| 测试 | 1 至 2 个 | 覆盖主要路径 | 覆盖边界、异常与 CLI 退出码 |
| CI | 能跑测试 | 多版本矩阵 | 最小权限、并发控制、安全扫描 |
| 文档 | 有 README | 安装使用完整 | 新手可独立完成首次运行 |
| 协作 | 有 Issue | 有 PR 与模板 | 有首个贡献路径与审查记录 |
| 发布 | 有标签 | 有 Release 与说明 | 有产物、校验和与消费者验证 |
| 运营 | 有许可证 | 有安全与行为准则 | 有维护约定、复盘与路线图 |

60 分表示“做出来了”，80 分表示“别人能用”，100 分表示“别人敢依赖，也愿意参与”。

---

## 常见失败模式

| 失败模式 | 表现 | 修正方式 |
|----------|------|----------|
| 范围膨胀 | 同时想做 CLI、网页、插件、云服务 | 只保留一条用户路径，其余全部放入 Backlog |
| 直接推 main | 没有 PR、没有审查、CI 形同虚设 | 开启 Ruleset，从下一个改动开始走 PR |
| 测试只测快乐路径 | 全部输入都合法 | 增加空目录、非法路径、权限失败等案例 |
| 权限过大 | `permissions: write-all` | 默认只读，按 job 精确授权 |
| 文档与行为脱节 | README 的命令无法运行 | 每次发布前按文档从零验证 |
| Release 只有源码 | 用户不知道怎么装 | 上传 wheel/sdist 与 SHA256SUMS |
| 把 Star 当目标 | 功能追热点，Issue 不回复 | 关注首次成功使用、复访与贡献转化 |

---

## 延伸挑战

完成 v1.0.0 后，选择一个方向继续，而不是同时开五个坑：

1. **配置化**：支持 `.repopulse.toml` 自定义权重
2. **远程检查**：通过 GitHub REST API 检查公开仓库
3. **可复用工作流**：把 CI 抽成组织级 reusable workflow
4. **可信发布**：使用 PyPI Trusted Publishing（OIDC），避免长期令牌
5. **生态集成**：发布一个 GitHub Action，在别人的 PR 中自动评论健康报告

每个方向都应先开 Issue、写验收标准，再写代码。毕业设计的终点不是“功能停止增长”，而是“你已经拥有一套可持续迭代的方法”。

---

## 自测题

1. 为什么个人项目也建议禁止直接推送 `main`？
2. `permissions: contents: read` 能降低哪类风险？
3. 为什么发布后还要在干净虚拟环境中安装一次？
4. 一个检查工具的评分规则发生变化，应该发布哪种版本号？
5. 如果只能保留三个仓库文件，你会保留哪三个？为什么？

参考答案不唯一。判断标准是：你的选择是否能降低陌生人的使用成本、维护成本和信任成本。

---

## 下一步

- 打开配套练习：[练习 39：完成 RepoPulse 开源毕业项目](../exercises/exercise-39-open-source-capstone.md)
- 回顾学习路线：[GitHub 新手学习路线](../BEGINNER.md)
- 深入项目管理：[GitHub 开源项目管理完全指南](Y1-open-source-project-management.md)
- 检查发布流程：[标签与发布](25-tags-releases.md)
- 加固供应链：[供应链安全（SLSA/SBOM）](W13-supply-chain-security.md)

---

<!-- side-nav -->
**上一篇**：[GitHub 开源项目管理完全指南](Y1-open-source-project-management.md) · [返回主线目录](../README.md)

---

<!-- nav-extra -->
**下一篇**：[返回主线目录](../README.md)

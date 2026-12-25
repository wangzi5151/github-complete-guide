# Open Source Capstone: Ship a Maintainable RepoPulse from Scratch

> **Layer**: Advanced branch (optional) · read after the related main-line chapter
>
> **How to read**: lookup material — jump by heading when you need it; no need to read end to end.

> After reading more than 100 tutorials, the real differentiator is not how many commands you know. It is whether you can turn an idea into a project that other people can use, contribute to, and safely depend on. This 7-day capstone takes you through scope control, implementation, testing, CI, security, documentation, release, and maintenance. The final deliverable is a genuinely installable and verifiable v1.0.0.

## Why a capstone is necessary

Isolated exercises answer "how do I use this feature?" A capstone answers "how do these features work together?" A maintainable open source project must satisfy four concerns at the same time:

| Dimension | Question it answers | Related skills |
|-----------|---------------------|----------------|
| Usable | Can someone install it in five minutes and get the right result? | Code, tests, versioning, release |
| Trustworthy | Is the project transparent, secure, and reproducible? | CI, permissions, dependency governance, security policy |
| Contributable | Can a newcomer find a place to start? | README, issues, PR template, contribution guide |
| Sustainable | Can someone take over six months from now? | Changelog, roadmap, maintenance policy, retrospective |

The goal is not to build something large. It is to build something complete. A small repository with a full delivery loop is more valuable than a feature-rich repository that cannot be installed, has no tests, and ships through manually uploaded ZIP files.

---

## The project: RepoPulse

You will build **RepoPulse**, a Python command-line tool with no third-party runtime dependencies. It checks whether a repository meets a basic set of open source health expectations.

```bash
$ repo-pulse . --min-score 80
RepoPulse repository health report
Path: /home/dev/repo-pulse
--------------------------------------------------
[PASS] README.md                15/15  Project overview
[PASS] LICENSE                  15/15  Open source license
[PASS] CONTRIBUTING.md          10/10  Contribution guide
[PASS] CODE_OF_CONDUCT.md       10/10  Code of conduct
[PASS] SECURITY.md              10/10  Security policy
[PASS] .github/PULL_REQUEST_TEMPLATE.md  5/5   PR template
[PASS] .github/ISSUE_TEMPLATE            5/5   Issue templates
[PASS] .github/workflows                 20/20 Continuous integration
[PASS] tests                             10/10 Automated tests
--------------------------------------------------
Score: 100/100
```

This project is a good capstone because:

1. **The scope is controllable.** It needs no frontend, database, or cloud account.
2. **It exercises the whole platform.** You will naturally use branches, issues, PRs, Actions, permissions, tests, tags, releases, and security settings.
3. **It can be shown publicly.** The result is an installable project with tests and release history, not a private study note.

> You do not have to copy this implementation exactly. You can build a Markdown link checker, a license checker, or a commit-message linter instead. Keep the same principle: small scope, verifiable behavior, real release.

---

## Definition of Done

The capstone is complete only when every item below is true:

- [ ] A public GitHub repository with `main` as the default branch
- [ ] An installable Python package with a `repo-pulse` command
- [ ] At least eight automated tests covering normal and failure paths
- [ ] CI passing on Python 3.10, 3.11, and 3.12
- [ ] CodeQL or an equivalent static security scan enabled
- [ ] Direct pushes to the default branch disabled; PRs must pass CI
- [ ] Complete README, LICENSE, CONTRIBUTING, CODE_OF_CONDUCT, and SECURITY files
- [ ] Issue templates, a PR template, and at least five labeled issues
- [ ] At least three changes merged through pull requests
- [ ] A `v1.0.0` release with build artifacts and SHA-256 checksums
- [ ] A CHANGELOG and a maintenance plan
- [ ] A public retrospective covering trade-offs, problems, and next steps

---

## The 7-day plan

You do not need to finish on seven consecutive days. Aim for one to two hours per day, and make each day's output a reviewable commit.

| Day | Theme | Output | Related tutorial |
|:---:|-------|--------|------------------|
| 1 | Narrow scope and create the repository | Problem statement, scope list, initial issues | [Create and manage repositories](14-create-repo.md), [GitHub Projects](21-github-projects.md) |
| 2 | Build the minimum viable version | Working CLI and project skeleton | [Stage and commit](08-add-commit.md), [Branching](10-branching.md) |
| 3 | Test and review | Test suite and first feature PR | [Pull requests](17-pull-requests.md), [Code review](18-code-review.md) |
| 4 | Add CI and a security baseline | Multi-version CI, CodeQL, dependency policy | [GitHub Actions](19-github-actions.md), [Security and permissions](28-security-permissions.md) |
| 5 | Make it usable by strangers | Complete docs, templates, roadmap | [README and documentation](15-readme-docs.md), [Open source licenses](X7-open-source-licenses-guide.md) |
| 6 | Release v1.0.0 | Tag, release, checksums | [Tags and releases](25-tags-releases.md) |
| 7 | Launch, review, and maintain | Public demo, retrospective, maintenance plan | [Open source project management](Y1-open-source-project-management.md) |

If time is tight, you may combine days 2 through 4, but do not remove testing, PRs, or the release step. Those are what separate a capstone from "I wrote some code."

---

## Day 1: Define the problem before creating the repository

### 1.1 Write a one-paragraph problem statement

Before creating the repository, write three sentences:

```text
Target user: developers who want to judge quickly whether a small open source repository is worth joining.
Core pain: health signals are spread across many files, so checking them is slow and easy to forget.
Success criterion: after installation, one command returns a 0-100 score and actionable suggestions within ten seconds.
```

If you cannot state the target user and success criterion clearly, the scope is still too large. Remove features rather than adding them.

### 1.2 Separate "in scope" from "out of scope"

| In scope for v1.0 | Out of scope for now |
|-------------------|----------------------|
| Check a fixed set of repository files | Scan remote repositories through the GitHub API |
| Print terminal text and JSON | Build a web dashboard |
| Inspect a local directory | Automatically fix missing files |
| Python 3.10+ | Support every language |

"Out of scope" is not a lack of ambition. It is accountability for delivery. Put every new idea into an issue instead of forcing it into v1.0.

### 1.3 Create the repository and protect the default branch

```bash
mkdir repo-pulse
cd repo-pulse
git init -b main

# Create a public repository and push the current directory as origin/main
gh repo create repo-pulse --public --source=. --remote=origin --push
```

Then open **Settings → Rules → Rulesets** and add a ruleset for `main`:

- Prevent branch deletion
- Block force pushes
- Require a pull request before merging
- Require at least one approval (for a solo project, you may start with zero approvals but require CI)
- Automatically delete merged branches

The point is to make the correct workflow the default path. Even when you work alone, merging through PRs keeps review notes, CI results, and release history traceable.

### 1.4 Turn the plan into issues

Create at least the following issues and apply labels such as `enhancement`, `documentation`, `testing`, and `security`:

```bash
gh issue create --title "feat: implement repository checks and scoring" \
  --body "Check README, LICENSE, contribution guide, and other files with weights; print a total score." \
  --label enhancement

gh issue create --title "test: cover empty and complete repositories" \
  --body "Use temporary directories to verify both scoring boundaries." \
  --label testing

gh issue create --title "docs: write installation, usage, and contribution instructions" \
  --body "A new user should install and run the first command within five minutes." \
  --label documentation
```

An issue does not need to read like a contract, but it must tell your future self or a contributor what "done" looks like.

---

## Day 2: Build the minimum viable version

### 2.1 Create an installable project skeleton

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

Commit the skeleton before implementing the logic. Small commits make each PR easy to review and easy to revert.

Use standard packaging configuration with no runtime dependencies:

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

### 2.2 Encode the rules as data

`repo_pulse/checks.py`:

```python
from pathlib import Path

CHECKS = (
    ("README.md", "file", 15, "Project overview"),
    ("LICENSE", "file", 15, "Open source license"),
    ("CONTRIBUTING.md", "file", 10, "Contribution guide"),
    ("CODE_OF_CONDUCT.md", "file", 10, "Code of conduct"),
    ("SECURITY.md", "file", 10, "Security policy"),
    (".github/PULL_REQUEST_TEMPLATE.md", "file", 5, "PR template"),
    (".github/ISSUE_TEMPLATE", "dir", 5, "Issue templates"),
    (".github/workflows", "dir", 20, "Continuous integration"),
    ("tests", "dir", 10, "Automated tests"),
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

The implementation is intentionally simple: readable rules, stable output, no network requests. Complexity should come from real requirements, not from showing off.

### 2.3 Provide a scriptable command-line interface

`repo_pulse/cli.py`:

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
        print(f"RepoPulse repository health report\nPath: {report['root']}\n" + "-" * 50)
        for item in report["checks"]:
            status = "PASS" if item["passed"] else "MISS"
            print(f"[{status}] {item['path']:<36} {item['weight']:>2}/"
                  f"{item['weight']:<2} {item['label']}")
        print("-" * 50)
        print(f"Score: {report['score']}/100")

    return 0 if report["score"] >= args.min_score else 1
```

`repo_pulse/__main__.py` only needs three lines so that `python -m repo_pulse` also works:

```python
from .cli import main

raise SystemExit(main())
```

Install and verify:

```bash
python -m pip install -e .
repo-pulse . --min-score 40
python -m repo_pulse . --json
```

The project is not complete yet, so start with a CI threshold of 40 and raise it to 80 as the documentation improves. A threshold is not decoration; it must actually constrain merges.

---

## Day 3: Use tests to define correctness and PRs to manage change

### 3.1 Cover at least the two extremes

`tests/test_checks.py`:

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

Add more cases: path case sensitivity, one missing file, JSON field stability, and the exit code produced by `--min-score`. Tests are not for an imaginary grader; they let you refactor without fear.

### 3.2 Build one feature on one branch

```bash
git switch -c feat/repo-checks
git add repo_pulse tests pyproject.toml
git commit -m "feat: add repository health checks"

git push -u origin feat/repo-checks
gh pr create --fill
```

Use a PR description like this:

```markdown
## What changed
- Added nine repository health checks
- Added text and JSON output
- Added tests for empty, complete, and invalid paths

## How to verify
python -m unittest discover -s tests -v
repo-pulse . --min-score 40

## Risks and trade-offs
- v1 checks local files only; it does not call the GitHub API
- Scores use fixed weights; configuration can come later

Closes #1
Closes #2
```

Even with no human reviewer, reread the diff as a reviewer. Check three things: no leaked secrets, no unrelated mass reformatting, and no unhandled failure path.

---

## Day 4: Make CI a merge gate

### 4.1 Test across Python versions

`.github/workflows/ci.yml`:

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
        run: repo-pulse . --min-score 40  # Raise to 80 after the Day 5 docs are complete
```

Note `permissions: contents: read`. Most test workflows only need to read code. The fewer permissions the default token has, the smaller the attack surface.

### 4.2 Add static security scanning

`.github/workflows/codeql.yml`:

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

If CodeQL default setup is enabled, you do not need a duplicate workflow. The point is not "one more YAML file"; it is seeing scan results in the Security tab before merging.

### 4.3 Manage dependencies and supply chain risk

Even with zero dependencies today, prepare for tomorrow:

- Enable Dependabot alerts and security updates
- Enable Dependabot version updates for GitHub Actions on a monthly schedule
- Use dependency review on pull requests to block risky dependencies
- Pin actions to trusted versions; high-security projects may pin to a full commit SHA

`.github/dependabot.yml`:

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

Automated dependency updates are not "merge blindly." Even patch updates should wait for green CI and a check that the change matches expectations.

---

## Day 5: Turn "it runs" into "others can use it"

### 5.1 The first screen of the README decides whether people stay

A good project page answers five questions above the fold:

1. What is this?
2. What problem does it solve?
3. How do I install it?
4. How do I run the smallest useful example?
5. Where do I contribute or ask questions?

Recommended structure:

```markdown
# RepoPulse

One sentence: check the health of an open source repository and get actionable improvements.

[Install](#install) · [Usage](#usage) · [Contributing](CONTRIBUTING.md) · [Security](SECURITY.md)

## Install
...

## Usage
...

## Scoring rules
...

## Contributing
...

## License
MIT
```

Do not advertise untested "future features" in the README. Put plans in a roadmap section or issues, clearly marked as planned.

### 5.2 Community files are not paperwork

| File | Purpose | Minimum content |
|------|---------|-----------------|
| `CONTRIBUTING.md` | Tell contributors how to set up and submit a PR | Development commands, tests, commit rules, review expectations |
| `CODE_OF_CONDUCT.md` | Define acceptable and unacceptable behavior | Contact channel, enforcement approach |
| `SECURITY.md` | Tell researchers how to report vulnerabilities privately | Supported versions, reporting method, response target |
| `CHANGELOG.md` | Tell users what changed in each release | Added, fixed, and breaking changes by version |
| `LICENSE` | Clarify how others may use the code | A standard license such as MIT or Apache-2.0 |

Use the [Issue/PR template guide](W3-issue-pr-templates.md) and [open source license guide](X7-open-source-licenses-guide.md) as references. Do not copy clauses you do not understand. Start with standard text and add project-specific notes.

After the docs are complete, raise `repo-pulse . --min-score 40` in CI to `80` in a separate pull request. The threshold change itself becomes a reviewable record of the project's maturity.

### 5.3 Design a real first contribution

Create three genuinely completable `good first issue` items:

- Document a field in the `--json` output
- Add a test for Windows path handling
- Improve an error message and include a screenshot

Each issue should include background, expected behavior, files involved, verification command, and completion criteria. Do not make newcomers guess.

---

## Day 6: Publish a verifiable v1.0.0

### 6.1 Version numbers communicate compatibility

Follow semantic versioning:

- `MAJOR`: incompatible CLI argument or JSON shape changes
- `MINOR`: backward-compatible new checks or flags
- `PATCH`: backward-compatible fixes

v1.0.0 does not mean "all features are finished." It means "you accept compatibility responsibility for the current public interface."

### 6.2 Trigger the release from a tag

`.github/workflows/release.yml`:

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

Before releasing:

```bash
git switch main
git pull --ff-only
git tag -a v1.0.0 -m "RepoPulse v1.0.0"
git push origin v1.0.0
```

After releasing, validate as a consumer instead of only checking that Actions is green:

```bash
python -m venv /tmp/repopulse-check
source /tmp/repopulse-check/bin/activate
pip install https://github.com/OWNER/repo-pulse/releases/download/v1.0.0/repo_pulse-1.0.0-py3-none-any.whl
repo-pulse --help
repo-pulse . --json | python -m json.tool
```

Put the actual install command in the README. A release is not finished when the upload completes; it is finished when a stranger can reproduce the result from the documentation.

### 6.3 Write release notes for users

Release notes should include at least:

```markdown
## Added
- Nine repository health checks
- `--json` output

## Fixed
- Removed a traceback on invalid paths

## Upgrade notes
- No command changes when upgrading from v0.x
```

Internal refactoring details are fine, but do not publish only "refactor code." Users care about behavior and compatibility.

---

## Day 7: Launch, review, and maintain

### 7.1 Run a stranger test

Send the repository link to someone who knows nothing about the project. Give them only the README, with no verbal hints, and see whether they can:

1. Find the install command
2. Run it successfully
3. Understand what the score means
4. Know how to report a problem

Fix the first place they get stuck. This is more valuable than adding another feature.

### 7.2 Retrospective template

```markdown
## Original plan
Ship RepoPulse v1.0.0 in seven days.

## Actual result
Two days late; most of the delay came from file globbing in the release workflow.

## What went well
- Scope stayed small; the web dashboard did not distract me
- Tests fixed the scoring boundaries
- Every feature merged through a pull request

## What did not go well
- The first README was written only from a developer's perspective
- CI initially had write permissions and was tightened later
- The JSON shape was not designed up front, causing one incompatible change

## Next steps
- Add configuration file support
- Add Windows CI
- Ask two early users to try it
```

A public retrospective is not an admission of failure. It shows how you judge, correct, and iterate. In open source, that transparency is part of trustworthiness.

### 7.3 Maintenance policy

- Review Dependabot and security alerts monthly
- Revisit issues quarterly; close what cannot be reproduced or is no longer planned
- Document maintainers, response expectations, and decision-making in the README or `GOVERNANCE.md`
- Announce breaking changes one MINOR release ahead
- If maintenance stops, archive the project or find a successor; do not leave a repository that looks active but has no one responding

---

## Acceptance rubric

| Area | Passing (60) | Good (80) | Excellent (100) |
|------|--------------|-----------|-----------------|
| Scope | It runs | Explicit non-goals | Version boundaries and a follow-up plan |
| Code | One file works | Clear modules and type hints | Installable, extensible, readable errors |
| Tests | One or two tests | Main paths covered | Boundaries, failures, and CLI exit codes |
| CI | Tests run | Multi-version matrix | Least privilege, concurrency, security scanning |
| Docs | README exists | Install and usage complete | A newcomer can finish the first run alone |
| Collaboration | Issues exist | PRs and templates | First-contribution path and review history |
| Release | Tag exists | Release and notes | Artifacts, checksums, consumer verification |
| Operations | License exists | Security and conduct policies | Maintenance policy, retrospective, roadmap |

A score of 60 means "it exists." 80 means "others can use it." 100 means "others can depend on it and want to contribute."

---

## Common failure modes

| Failure | Symptom | Fix |
|---------|---------|-----|
| Scope creep | CLI, website, plugin, and cloud service at once | Keep one user path; move everything else to the backlog |
| Pushing to main | No PRs, no review, CI ignored | Enable a ruleset and use PRs from the next change onward |
| Happy-path tests | Every input is valid | Add empty directories, invalid paths, and permission failures |
| Excessive permissions | `permissions: write-all` | Default to read and grant per job |
| Docs drift | README commands no longer work | Follow the docs from scratch before every release |
| Source-only release | Users cannot install it | Upload wheel/sdist and SHA256SUMS |
| Chasing stars | Trendy features, unanswered issues | Optimize for first successful use, return visits, and contributions |

---

## Stretch challenges

After v1.0.0, pick one direction instead of opening five:

1. **Configuration**: support custom weights through `.repopulse.toml`
2. **Remote checks**: inspect public repositories through the GitHub REST API
3. **Reusable workflows**: extract CI into an organization-level reusable workflow
4. **Trusted publishing**: use PyPI Trusted Publishing (OIDC) instead of long-lived tokens
5. **Ecosystem integration**: publish a GitHub Action that comments a health report on pull requests

For each direction, open an issue, write acceptance criteria, then code. The endpoint of the capstone is not "features stop growing." It is "you now have a repeatable method for iterating."

---

## Self-check questions

1. Why protect `main` even on a personal project?
2. What class of risk does `permissions: contents: read` reduce?
3. Why install the release again in a clean virtual environment?
4. Which version number should change when a scoring rule changes incompatibly?
5. If you could keep only three repository files, which three would they be and why?

There is no single correct answer. Judge your choices by whether they reduce the cost of use, maintenance, and trust for a stranger.

---

## Next steps

- Start the companion exercise: [Exercise 39: Complete the RepoPulse open source capstone](../exercises/exercise-39-open-source-capstone.md)
- Review the learning path: [GitHub beginner learning path](../BEGINNER.md)
- Go deeper on project management: [Open source project management guide](Y1-open-source-project-management.md)
- Review releases: [Tags and releases](25-tags-releases.md)
- Harden the supply chain: [Supply chain security (SLSA/SBOM)](W13-supply-chain-security.md)

---

<!-- side-nav -->
**Previous**: [Complete Guide to Managing Open Source Projects on GitHub](Y1-open-source-project-management.md) · [Back to main README](../README.md)

---

<!-- nav-extra -->
**Next**: [Back to main README](../README.md)

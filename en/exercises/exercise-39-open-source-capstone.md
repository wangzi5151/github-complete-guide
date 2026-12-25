# Exercise 39: Complete the RepoPulse Open Source Capstone

> **Related chapter**: [Open Source Capstone: Ship a Maintainable RepoPulse from Scratch](../docs/Y2-open-source-capstone.md) · **When to do it**: after that chapter

> This is the final exercise in the guide. You will independently deliver a small open source project that can be installed, tested, released, and maintained, with issues, pull requests, CI, and a release as evidence. Read [Open Source Capstone: Ship a Maintainable RepoPulse](../docs/Y2-open-source-capstone.md) first, then start building.

## Goal

Build **RepoPulse**, a Python command-line tool that inspects a directory for basic open source project files, calculates a score from 0 to 100, and prints a text or JSON report.

When you finish, you should be able to answer:

- How do I narrow a vague idea into a deliverable version scope?
- How do I use tests to define correct behavior?
- How do I make CI a real merge gate?
- How do I publish a version that a stranger can install and verify?
- How do I show contributors where to start?

## Audience and time

| Item | Recommendation |
|------|----------------|
| Prerequisites | Complete Levels 1 through 5; know Git branches, PRs, and Actions basics |
| Recommended time | 6 to 10 hours, optionally split across 7 days |
| Difficulty | Intermediate |
| Server required | No |
| Paid account required | No; public repositories can use free GitHub features |

## Final deliverables

- [ ] Public repository named `repo-pulse`, default branch `main`
- [ ] Python package installable with `pip install -e .`
- [ ] Working command: `repo-pulse . --min-score 80`
- [ ] At least eight tests covering empty, complete, invalid path, and exit-code cases
- [ ] CI passing on Python 3.10, 3.11, and 3.12
- [ ] At least five issues and three changes merged through pull requests
- [ ] `main` protected from direct pushes and requiring CI
- [ ] README, LICENSE, CONTRIBUTING, CODE_OF_CONDUCT, SECURITY, and CHANGELOG
- [ ] Issue templates and a PR template
- [ ] CodeQL or an equivalent security scan enabled
- [ ] `v1.0.0` release with wheel/sdist and `SHA256SUMS.txt`
- [ ] One stranger test record and one public retrospective

---

## Step 0: Prepare the environment

Confirm the tools are available:

```bash
git --version
python --version
gh --version
gh auth status
```

Use Python 3.10 or newer. If `gh auth status` is not logged in, run `gh auth login`, choose GitHub.com and HTTPS.

Create a working directory:

```bash
mkdir -p ~/projects
cd ~/projects
```

Do not complete the exercise inside this guide repository. The capstone should be its own repository.

---

## Step 1: Write the scope and create the repository

Answer these questions on paper or in a temporary note:

```text
Target user:
Core pain:
Success criterion:
Three must-have features for v1.0:
Three explicit non-goals for v1.0:
```

Acceptance requirement: the answers must be specific enough to judge as true or false. "Help developers" fails. "After installation, one command returns a 0-100 report" passes.

Create the repository:

```bash
mkdir repo-pulse
cd repo-pulse
git init -b main

# Create a README first so the repository is not empty
printf '# RepoPulse\n\nA tiny repository health checker.\n' > README.md
git add README.md
git commit -m "docs: initialize repository"

gh repo create repo-pulse --public --source=. --remote=origin --push
```

Open **Settings → Rules → Rulesets** and add a ruleset for `main`:

1. Prevent deletion
2. Block force pushes
3. Require a pull request
4. Require status checks after CI exists

Create at least five issues, for example:

- `feat: implement repository checks`
- `feat: add JSON output`
- `test: cover empty and complete repositories`
- `docs: write installation and usage`
- `ci: add multi-version test workflow`
- `security: enable CodeQL and Dependabot`

Every issue should include background, expected outcome, and completion criteria. Link issues to pull requests instead of closing them by hand.

---

## Step 2: Build the minimum viable version

Create this structure:

```text
repo-pulse/
├── repo_pulse/
│   ├── __init__.py
│   ├── __main__.py
│   ├── checks.py
│   └── cli.py
├── tests/
│   └── test_checks.py
├── pyproject.toml
└── README.md
```

Implementation requirements:

1. Fixed checks and weights that add up to exactly 100
2. `evaluate(root)` accepts a `Path` and returns a dict with `score` and `checks`
3. A file path or missing directory raises `ValueError`
4. CLI supports positional `path`, `--min-score`, and `--json`
5. Exit code is 1 when the score is below the threshold, otherwise 0

See [Day 2 of the capstone guide](../docs/Y2-open-source-capstone.md#day-2-build-the-minimum-viable-version) for a reference implementation. Do not only copy it. Make at least one improvement of your own:

- Add a `--quiet` option
- Move weights into a readable mapping
- Add a remediation suggestion for every check
- Give a different message when `pyproject.toml` is missing

Run:

```bash
python -m pip install -e .
repo-pulse . --min-score 40
repo-pulse . --json
```

Acceptance: the command runs and the JSON parses with `python -m json.tool`.

---

## Step 3: Write tests and merge through pull requests

Cover at least these scenarios:

| Scenario | Expected behavior |
|----------|-------------------|
| Empty directory | Score 0; correct number of checks |
| Complete directory | Score 100; all checks pass |
| File path passed as root | Raises `ValueError` |
| One file missing | Only the matching weight is deducted |
| `--min-score` above score | CLI returns 1 |
| `--min-score` below score | CLI returns 0 |
| `--json` | Output parses and fields are stable |
| Path case differs | Behavior matches your documentation |

Create a feature branch:

```bash
git switch -c feat/repo-checks
```

After implementing the code and tests:

```bash
python -m unittest discover -s tests -v
git add .
git commit -m "feat: add repository health checks"
git push -u origin feat/repo-checks
gh pr create --fill
```

In the PR, state what changed, how to verify, risks and trade-offs, and which issues it closes. Wait for CI before merging. Never push directly to `main`.

Repeat the "small branch → PR → CI → merge" loop at least three times. You can split the checks, JSON output, and exit codes into separate changes.

---

## Step 4: Establish CI and a security baseline

Add `.github/workflows/ci.yml` with:

- Trigger on pushes to `main` and every pull request
- `permissions: contents: read`
- Python 3.10, 3.11, and 3.12 matrix
- Install, test, and run `repo-pulse . --min-score 40` (raise to 80 after the docs are complete)
- Concurrency that cancels older runs on the same branch

Add `.github/workflows/codeql.yml` or enable CodeQL default setup.

Add `.github/dependabot.yml` covering at least `github-actions` and `pip`.

Acceptance:

- Intentionally push a failing test and confirm the PR is blocked
- Fix it and confirm CI is green
- Confirm CodeQL or Dependabot status is visible on the Security page
- Confirm no workflow uses `write-all`

---

## Step 5: Complete documentation and community entry points

Create these files, and make sure they match real behavior:

| File | Questions it must answer |
|------|--------------------------|
| `README.md` | What is it, how to install, how to use, how to contribute, license |
| `CONTRIBUTING.md` | Environment, development commands, tests, PR rules |
| `CODE_OF_CONDUCT.md` | Community expectations, unacceptable behavior, reporting channel |
| `SECURITY.md` | Supported versions, vulnerability reporting, response expectations |
| `CHANGELOG.md` | Changes in v0.1.0 and v1.0.0 |
| `LICENSE` | Which license applies |

Add:

- `.github/ISSUE_TEMPLATE/bug_report.yml`
- `.github/ISSUE_TEMPLATE/feature_request.yml`
- `.github/PULL_REQUEST_TEMPLATE.md`

Create three `good first issue` items. Each must include background, files involved, verification command, and completion criteria.

The README must contain a real, executable install command. Before publishing, follow the README from a clean directory and record every blocker.

---

## Step 6: Release v1.0.0

Update the version and CHANGELOG, then merge the final PR:

```bash
git switch main
git pull --ff-only
git tag -a v1.0.0 -m "RepoPulse v1.0.0"
git push origin v1.0.0
```

The release workflow should build a wheel and sdist, plus `SHA256SUMS.txt`. If you publish manually, upload those files too.

Verify the checksum after downloading:

```bash
sha256sum --check SHA256SUMS.txt
```

Install and run in a clean virtual environment:

```bash
python -m venv /tmp/repopulse-acceptance
source /tmp/repopulse-acceptance/bin/activate
pip install /path/to/repo_pulse-1.0.0-py3-none-any.whl
repo-pulse --help
repo-pulse /path/to/repo-pulse --min-score 80
```

Acceptance: installation does not depend on the current working directory, undocumented environment variables, or packages already installed on your machine.

---

## Step 7: Run a stranger test and write a retrospective

Ask someone unfamiliar with the project to use only the repository link, with no verbal hints, and:

1. Find the installation method
2. Run it once
3. Explain what the score means
4. Find the issue submission entry point

Record whether each step succeeded, where they paused, and what you changed.

Finally, write `RETROSPECTIVE.md` or a Discussion covering:

- Original plan versus actual result
- What went well
- What did not go well
- One feature you cut and why
- Three priorities for the next iteration
- The feedback you want

---

## Acceptance rubric

| Area | Points | Passing standard |
|------|:------:|------------------|
| Installability | 15 | README installation works in a clean environment |
| Correctness | 15 | Checks, scoring, JSON, and exit codes match the docs |
| Tests | 15 | At least eight tests, including failure paths |
| CI | 15 | Multi-version matrix passes; a PR was genuinely blocked once |
| Collaboration | 10 | At least three PRs; issues linked correctly |
| Documentation | 10 | Community files complete and accurate |
| Release | 10 | v1.0.0 has artifacts and checksums; consumer verification passes |
| Security | 5 | Least privilege, scanning, Dependabot |
| Retrospective | 5 | Evidence, trade-offs, and next steps |

Total: 100. Below 60 is not complete; 60-79 is passing; 80-89 is good; 90 or above is excellent.

---

## Showcase template

Use this in an issue, Discussion, or social post:

```markdown
## RepoPulse v1.0.0

One sentence: a CLI that checks open source repository health and suggests improvements.

- Repository: https://github.com/OWNER/repo-pulse
- Release: https://github.com/OWNER/repo-pulse/releases/tag/v1.0.0
- Install: pip install ...
- Tests: 8 automated tests; CI passes on Python 3.10-3.12
- Security: CodeQL + Dependabot + least-privilege workflows
- Lesson: narrow the scope first, then protect changes with tests and CI
- Next: configuration file and remote repository checks
```

Do not show only a star count. Problems, trade-offs, verification evidence, and next steps are more convincing than a result alone.

---

## Retrospective questions

1. Which feature was easiest to cut, and why did it stay out of v1.0?
2. Which test found the first real bug?
3. If CI could never access the network, how would you protect local quality?
4. Why did you choose the current license?
5. Where is a new contributor most likely to get stuck, and how did you lower that barrier?
6. What process must you change before the next release?

---

## FAQ

**Q: Does a PR matter when there is no second reviewer?**

Yes. A PR forces you to write a change description, inspect the full diff, wait for CI, and leave a traceable record. Use a self-review checklist in place of human approval.

**Q: Must I use Python?**

No. Any language works if the result is installable, testable, automatically buildable, and releasable. Adjust CI and artifacts if you choose another language.

**Q: The release workflow keeps failing. What should I check?**

Run the build locally first and confirm artifact names and paths. Then check that `permissions` includes `contents: write` and the tag matches `v*.*.*`. Never hardcode a token in a script.

**Q: Can AI write it for me?**

AI can help, but you must be able to explain every line of code, every permission, and every command. Do not merge or release anything you cannot explain.

---

## Next steps

- Return to the guide: [Open Source Capstone](../docs/Y2-open-source-capstone.md)
- Review the learning path: [GitHub beginner learning path](../BEGINNER.md)
- Go deeper on maintenance: [Open source project management guide](../docs/Y1-open-source-project-management.md)
- Strengthen security: [Supply chain security (SLSA/SBOM)](../docs/W13-supply-chain-security.md)

---

<!-- ex-nav -->
**Previous exercise**: [Exercise 38: Automate GitHub Releases with Actions](exercise-38-release-automation.md)

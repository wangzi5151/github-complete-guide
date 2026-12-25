# Team Collaboration: Permissions, Branch Protection, and CODEOWNERS

> **Layer**: Core main line (required) · Chapter 23 / 30 · Project: `my-site`
>
> **What this solves**: Turn "only I can push" into "several people can collaborate without breaking each other".
>
> **Continues from**: Forking let you PR someone else's project. Back to `my-site`: suppose a friend will help maintain it.
>
> **Previous**: [Fork and Contribute: A PR to Someone Else's Project That Gets Accepted](22-fork-contribute.md)

Collaboration is not just inviting people. You need three answers: **who can do what**, **how changes enter main**, and **who to ask**.

## Add people, then talk permissions

In **Settings → Collaborators and teams → Add people**, enter their username and choose a role. Five repository roles matter:

| Role | Can do | Suits |
|---|---|---|
| Read | read code, open issues | watchers |
| Triage | manage issues/PRs, labels | community moderators |
| Write | push branches, merge PRs | day-to-day developers |
| Maintain | manage repo settings, not delete/transfer | core maintainers |
| Admin | everything, including delete and add people | owners, as few as possible |

Give a friend **Write** first. Do not hand out Admin for convenience: a stolen account can delete or transfer the repo. In organizations, Teams inherit permissions on join and lose them on leave, which beats per-person grants.

Principle: **least privilege, add on demand**. Read-only people do not need Write; people who merge do not need Admin.

## Protect main: changes must go through PRs

`main` is the release branch; direct pushes should stop. Use **Rulesets** (or classic branch protection):

**Settings → Rules → Rulesets → New ruleset → New branch ruleset**

Enable at least:

- **Restrict deletions**.
- **Require a pull request before merging**.
- **Require approvals**: at least 1 (solo projects can set 0 or allow admin bypass).
- **Require status checks to pass**: mark the `links` check from Chapter 19 as required.
- **Require conversation resolution**.
- **Block force pushes**.

After saving, a direct push prints:

```
remote: error: GH006: Protected branch update failed for refs/heads/main.
remote: error: Changes must be made through a pull request.
```

That is protection working, not a broken repo. Branch, push, open a PR.

Warning: a single maintainer with "require 1 approval" locks themselves out. Either allow admin bypass or skip approvals on solo projects and require only CI.

## CODEOWNERS: call the right reviewer

`.github/CODEOWNERS`:

```text
# default owner
*                       @YOUR_USERNAME

# style changes go to the design-minded teammate
/style.css              @designer-username

# CI config must be seen by maintainers
/.github/workflows/      @YOUR_USERNAME @co-maintainer
```

When a PR touches those paths, GitHub requests their review automatically, provided "Require review from Code Owners" is enabled and they have write access. Paths use gitignore-style matching; the last matching rule wins.

CODEOWNERS is not a permission system. It decides who gets asked. Whether merging is allowed is still branch protection and roles.

## Templates, labels, and process

Teams fail when everyone writes differently. Put conventions in the repo:

- **Issue templates**: `.github/ISSUE_TEMPLATE/bug_report.yml` forces environment and reproduction steps.
- **PR template**: `.github/PULL_REQUEST_TEMPLATE.md` reminds authors to link issues and list verification.
- **Labels**: `bug`, `enhancement`, `documentation`, `good first issue`, `help wanted`, plus priority.
- **CONTRIBUTING.md**: local setup, commit format, branch naming, review rules.
- **Discussions**: open-ended "how should we do this" belongs there, not in issues.

Do not write everything at once. Start with a PR template and three lines in CONTRIBUTING; add as problems appear.

## Review and communication rhythm

- **Do not let PRs sit**: small PRs get reviewed same day. After two days, a polite ping is fine; hourly reminders are not.
- **Response SLAs**: teams can agree on a first response within one business day; say so when you cannot.
- **Write decisions back**: conclusions from chat go into the Issue/PR or newcomers never see them.
- **Merge queue**: busy repos enable it so PRs queue after checks instead of breaking each other on merge.
- **Weekly cleanup**: close stale issues, merge or delete old branches, align the board.

## Actions permission boundaries

- Fork PRs cannot read Secrets by design; do not attach secret-using jobs directly to fork PRs.
- Give `GITHUB_TOKEN` minimal permissions (`issues: write` rather than `contents: write`).
- Environments can require approval for production deploys and expose Secrets only there. Chapter 28 expands deployment environments.

## Common errors

**`GH006: Protected branch update failed`**: direct push to a protected branch. Use a PR.

**`Required status check "links" is expected`**: CI still running, or the check name differs from the rule. Wait, or check Actions to see whether it triggered.

**`At least 1 approving review is required`**: nobody approved. Ask a teammate; GitHub does not let you approve your own PR.

**CODEOWNERS does nothing**: wrong path (must be `.github/CODEOWNERS`, root `CODEOWNERS`, or `docs/CODEOWNERS`), owner lacks write access, or "Require review from Code Owners" is off.

**A member cannot see the repo**: invitation not accepted, or access granted to a Team they are not in.

## Where beginners get burned

- **Admin for everyone**: convenient now, risky later. Grant by role.
- **Enabling protection before teaching the flow**: members hit GH006 daily. Explain first.
- **Requiring approval on a solo repo**: locked out of main, then disabling rules in a hurry.
- **CODEOWNERS naming nonexistent users**: no error, no notification.
- **Sending Secrets in chat**: use repository or environment Secrets.
- **No CONTRIBUTING**: newcomers guess; maintainers answer the same question weekly.

## Two common questions

**Why can I not push main directly?** Branch protection is active (GH006). Branch, push, open a PR, and let checks plus review pass before merging.

**How do we let one maintainer bypass rules temporarily?** Rulesets can list bypass actors (such as repository admin), but keep the list tiny and document why. Do not make bypass the daily workflow, or protection is decorative.

## One last piece of advice

Many team problems are not tool problems: clear rules, timely review, least privilege, and communication. Give newcomers a CONTRIBUTING file and one "start with this Issue" pointer instead of adding them to ten group chats. Removing permissions matters as much as granting them; handle departures and transfers the same day.

## Two things to remember

1. Least privilege; protect main with required PRs and CI; keep admins few.
2. CODEOWNERS requests reviewers; templates and CONTRIBUTING standardize the process.

## Next chapter

[Chapter 24: Workflows are chosen by team size, not memorized →](24-git-workflow.md)

**Exercise**: [Exercise 35: GitHub team collaboration](../exercises/exercise-35-github-team-collaboration.md) (Ready now; Exercise 18 configures enterprise policies.)

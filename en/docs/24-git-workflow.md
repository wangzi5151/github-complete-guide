# Git Workflows: Do Not Copy a Big Company, Choose for Your Team

> **Layer**: Core main line (required) · Chapter 24 / 30 · Project: `my-site`
>
> **What this solves**: Who GitHub Flow, Git Flow, GitLab Flow, and trunk-based development suit, and how `my-site` should run.
>
> **Continues from**: Permissions and branch protection are set. Now define the path from "edit code" to "live" that everyone understands.
>
> **Previous**: [Team Collaboration: Permissions, Branch Protection, and CODEOWNERS](23-team-collaboration.md)

Workflow complexity is not professionalism. Three people building a website and copying Git Flow's `develop`, `release`, and `hotfix` branches will spend half their day merging. Fifty people shipping a desktop app on a monthly train without release branches will freeze main before every ship. Choose by three variables: **release cadence**, **team size**, and **rollback/audit needs**.

## Five workflows at a glance

| Workflow | Branch model | Suits | Cost |
|---|---|---|---|
| Centralized | main only, direct commits | 1–2 person projects, teaching | conflicts, no review parallelism |
| GitHub Flow | main + short feature branches + PR | continuously deployed web apps | needs CI and fast rollback |
| Git Flow | main + develop + feature/release/hotfix | fixed release cadence | many branches, heavy merging |
| GitLab Flow | main + environment or release branches | staged environments / maintained versions | branch direction must be explicit |
| Trunk-based | trunk + very short branches + flags | mature teams, strong automation | demands tests and flag hygiene |

## GitHub Flow: one mainline, short branches, PRs

The flow GitHub recommends and most SaaS teams use:

1. `main` is always deployable.
2. For each task, branch from `main` with an intent-revealing name (`fix/remember-theme`).
3. Commit in small steps and push.
4. Open a PR: what, why, how verified, linked Issue.
5. CI runs checks; at least one review.
6. Merge (squash or merge commit) and deploy.
7. Delete the branch and sync main locally.

`my-site` has followed this since Chapter 14: `fix/remember-theme` for the dark-mode bug, `ci/link-check` for CI. No `develop`, no long-lived `release`. Two rules: **main must not break**, **branches live short**.

## Git Flow: when releases are scheduled

Two long-lived branches:

- `main`: only released versions, every release tagged.
- `develop`: daily integration.

Three short-lived kinds:

- `feature/*`: from develop, merged back to develop.
- `release/*`: cut from develop before release, bug fixes only; merges into main (tagged) and back into develop.
- `hotfix/*`: from main for production emergencies, merged into main and develop.

This fits versioned products with old releases to maintain: desktop apps, SDKs, compliance-gated software. It fits badly with many daily deploys: `develop` lags production, release branches and trunk keep merging into each other. Vincent Driessen, who popularized it, later added a note: for continuous delivery and simple needs, consider GitHub Flow instead.

## GitLab Flow: separate environments from versions

GitLab Flow adds "where does this deploy" on top of GitHub Flow, in two common shapes:

- **Environment branches**: after merging to `main`, deploy to staging; a PR from `main` to `production` triggers production deploy. Rollback production by reverting the production branch.
- **Release branches**: cut `release/1.0` from `main`; fixes merge to main first, then cherry-pick to the release branch.

It suits teams that validate in staging before production or maintain multiple customer versions. The key is **one-way flow**: code moves from main to environment/release branches; fixes do not sneak back into main.

## Trunk-based development: branches live under a day

Trunk-based development merges to trunk at least daily, with branches living less than a day. Unfinished work hides behind Feature Flags, so code ships dark. Merge conflicts collapse; this requires solid automated tests and fast rollback.

The cost is real:

- Weak CI means trunk is red and everyone is blocked.
- Feature flags need cleanup, or code fills with `if (flag)`.
- Reviews must be fast; small PRs get same-day attention.

Small teams do not need to force it. GitHub Flow's short branches are close; move toward trunk-based when PR queues and merge conflicts become the main pain.

## Branch naming and commit conventions

After choosing a flow, write naming into CONTRIBUTING:

- Branches: `feat/`, `fix/`, `docs/`, `refactor/`, `chore/` plus a short slug, e.g. `fix/mobile-nav-overlap`.
- Commits: Conventional Commits, `type(scope): subject`, body explains why. Common types: `feat`, `fix`, `docs`, `style`, `refactor`, `test`, `chore`.
- One PR, one purpose; keep the PR title and merge message aligned. When squashing, the PR title becomes the commit subject.

Conventions are not decoration: they make `git log` searchable and feed automated Release Notes (Chapter 25).

## Versioning and release strategy

Semantic Versioning `MAJOR.MINOR.PATCH`:

- `MAJOR`: incompatible change.
- `MINOR`: backwards-compatible feature.
- `PATCH`: backwards-compatible fix.

After `my-site` v1.0.0, a new feature is v1.1.0; a bug fix is v1.0.1. Use annotated tags (Chapter 25). Align tagging with the branch model: GitHub Flow tags main; Git Flow tags from `release/*` or main; GitLab Flow tags the environment/release branch. Avoid "code on develop, tag on main, production runs release" — three versions of the truth.

## Preventing conflicts: habits outside the diagram

- Sync main at the start of each day; do not leave a branch for weeks.
- Keep PRs within a few hundred lines; split big refactors into add-new, switch-callers, delete-old.
- Separate formatting commits from logic commits.
- Announce changes to shared files (route table, dependency manifest, config) in an Issue first.
- Let CI decide, not "it works on my machine".

Conflict mechanics are Chapter 12; the point here: **most conflicts are process problems, not Git problems**.

## The workflow `my-site` actually uses

- **Trunk**: only `main`, protected, PR + CI required.
- **Branches**: `feat/*`, `fix/*`, `docs/*`, `ci/*`, deleted after merge.
- **Merge**: Squash and merge; main stays linear, one feature per commit.
- **Release**: tag `v1.0.0` on main; GitHub Release with notes (next chapter).
- **Hotfix**: branch `fix/*` from main, PR, tag `v1.0.1`.
- **Not used**: `develop`, long-lived `release`, special `hotfix` branch (ordinary `fix` works).

When the project later needs staging and production, add environment branches per GitLab Flow. When old versions need support, cut `release/1.x` from main. **Process grows; it is not laid out on day one.**

## Where beginners get burned

- **Git Flow for a small team**: more branches than features, `develop` never finishes merging, people start bypassing it.
- **Branching without merging**: two weeks old, hundreds of conflict lines. Short branches are the core.
- **Bidirectional release merges**: merging release into main and cherry-picking back duplicates commits.
- **Commit types ignored**: everything is `fix:` or `update`; generated release notes are useless.
- **Rules only in docs, not in CI**: discipline alone decays. Put key rules in branch protection and CI (Chapters 19, 23).
- **Copying a big company**: they have platform teams for tooling; you have three people. Match complexity to size.

## Two things to remember

1. Continuously deployed web apps prefer GitHub Flow: deployable main + short branches + PR + automated checks. Git Flow is for scheduled releases and maintained versions.
2. Short branches, small PRs, green CI beat any diagram.

## Next chapter

[Chapter 25: Tag it, write release notes, ship `my-site v1.0.0` →](25-tags-releases.md)

**Exercise**: [Exercise 10: Interactive rebase in practice](../exercises/exercise-10-interactive-rebase.md) (History cleanup pairs with the short-branch habit.)

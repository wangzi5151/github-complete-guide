# GitHub Projects: Lay Out v1.0 on One Board

> **Layer**: Core main line (required) · Chapter 21 / 30 · Project: `my-site`
>
> **What this solves**: Create a project board linked to the repo and organize Issues by status and priority.
>
> **Continues from**: `my-site` is live. The question is no longer "does it run" but "what comes next".
>
> **Previous**: [GitHub Pages: Turn `my-site` into a URL You Can Send Friends](20-github-pages.md)

v1.0 still needs: an About section (Issue #2), a 404 page, a mobile check, a release. A list in your head leaks. GitHub Projects is a board with custom fields and views, wired directly to Issues and PRs, so you do not maintain a second task list.

## Create a project and link the repo

Open the repo's **Projects** tab and click **New project** (or create from your profile). Pick the **Board** or **Table** template and name it `my-site v1.0`.

Key step: under **... → Settings → Manage access / Linked repositories**, link `my-site`. Only linked repos feed new Issues and PRs into the project automatically; otherwise you add every item by hand and miss some.

Projects can belong to a repo (travels with it) or to a user/org (cross-repo). For a solo practice project, repo-level is simplest; teams with many repos use org-level. Visibility is Public or Private; public projects are readable by anyone.

## Fields: keep it small

The default Board has Todo, In Progress, Done — driven by a single-select field called **Status**. Add at most two more:

- **Priority**: P0 / P1 / P2, decides order.
- **Size**: S / M / L, rough effort, not hours.

Add fields under **... → Settings → Fields**. Do not start with a dozen fields; filling them becomes its own job. Two or three that help you sort are enough.

Drag cards between columns to change Status. Click a card to edit Status, Priority, Assignees, and Milestone in the sidebar.

## Put Issues on the board

Create Issue `#3`: `feat: custom 404 page`, label `enhancement`, Milestone `v1.0` (create it under Issues → Milestones if missing). If the repo is linked and auto-add is on, it appears in Todo. Otherwise click **Add item** and search `#3`.

Add `#2` (About section) and `#4` (mobile check). The board looks like:

```
Todo              In Progress        Done
#2 about section   #1 dark mode fix   ...
#3 404 page
#4 mobile check
```

(`#1` is closed and either appears in Done or is hidden by the view.)

## Automation: let status move itself

Built-in workflows live under **... → Workflows**:

- **Item added to project → Status: Todo**: new items enter Todo.
- **Item closed → Status: Done**: closing an Issue/PR marks it Done.
- **Pull request merged → Status: Done**: merged PRs complete items.

Now you rarely drag by hand. Link the PR with `Closes #2`; merging closes the Issue and the card moves to Done.

More complex automation uses Actions or the GraphQL API; do not overbuild a small project.

## Views: same data, different lenses

A project can have multiple views:

- **Board**: columns by Status, daily driving view.
- **Table**: spreadsheet-like, good for bulk edits and sorting.
- **Roadmap**: dates and Milestones.

Each view supports filters and grouping:

```
is:open label:bug
```

or group by Priority. Syntax resembles GitHub search: `assignee:@me`, `label:`, `is:issue`. Whether a view is per-user or shared depends on project permissions; pin the important views for the team.

## Milestones vs Projects

They are easy to confuse:

| | Milestone | Project |
|---|---|---|
| Purpose | version/time goal such as `v1.0` | workflow and board |
| Cardinality | an Issue belongs to one Milestone | an Issue can join several Projects |
| Display | grouped issue list, progress bar | custom fields, multiple views |
| Good for | "what ships in this release" | "where is it and who has it" |

`my-site` v1.0 can use both: Issues carry the `v1.0` Milestone, the Project tracks status.

## CLI and API

`gh project list` and `gh project item-add` script simple operations; finer control goes through GraphQL (Chapter 29). Learn the web UI first; Exercise 20 builds a full board.

## Where beginners get burned

- **Repo not linked**: new Issues do not show and the board looks broken. Check Linked repositories.
- **Stale board**: cards sit in Todo forever and the board loses meaning. Move them, or enable built-in workflows.
- **Too many fields**: Priority, Size, Estimate, Start, End, Sprint... filling them costs more than coding. Start with two.
- **Using Projects as chat**: discuss in Issue comments; the board only holds state.
- **Public project leaking internals**: titles and items are visible to all. Use private for sensitive work.
- **Projects replacing Milestones**: releases belong in Milestones; the board tracks progress.

## Iterations, view access, and automation

Teams on two-week cycles add an **Iteration** field with auto-generated periods and drag issues in. Iterations are fuller on organization projects; personal projects do better with Milestones or date fields.

Share different views by role: a Board grouped by Priority for maintainers, a Table filtered to `good first issue` for external contributors. Do not put customer names, internal roadmaps, or undisclosed security issues on a public project.

When built-ins fall short, GitHub Actions with `gh project` or GraphQL can auto-add cards and move status. Ask first: does this save ten minutes a week? If it is only "looks cool", maintenance costs more than it returns. Three fields, two views, three automation rules are plenty for small projects.

## Two common questions

**Why does a new Issue not appear on the board?** The repo is not linked, or the built-in "Auto-add to project" workflow is off. Check project Settings → Workflows, or add the item manually.

**Why is the card status out of sync with the Issue?** Card Status is a project field, not open/closed. Enable "Item closed → Done" and "PR merged → Done", or drag manually.

## One last piece of advice

A board exists to make "where are we" visible at a glance, not to record every detail. Start card titles with verbs ("fix mobile nav", "add 404 page"), one card per Issue or PR; discussion, logs, and designs stay in the Issue. Five minutes a week cleaning Done and stale cards beats ten custom fields.

## Two things to remember

1. Link the repo first; the Status field drives board columns.
2. The board holds status and a little priority; Milestones hold release goals. Use both.

## Next chapter

[Chapter 22: Fork someone's project and open a PR that gets accepted →](22-fork-contribute.md)

**Exercise**: [Exercise 20: GitHub Projects board management](../exercises/exercise-20-project-board.md) (Ready now; lay out `my-site` v1.0 on a board.)

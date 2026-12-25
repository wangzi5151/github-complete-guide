# Issues: Turn "The Page Is Broken" into Work Someone Can Do

> **Layer**: Core main line (required) · Chapter 16 / 30 · Project: `my-site`
>
> **What this solves**: Open a clear Issue that can be reproduced, assigned, and closed.
>
> **Continues from**: README explains what the project is. Now someone used `my-site` and found a problem; it needs a place to live.
>
> **Previous**: [README and Docs: Make `my-site` Understandable in 30 Seconds](15-readme-docs.md)

Here is the real situation: you open `my-site` on your phone, tap "Toggle dark", refresh — and it is light again. If you only type "dark mode is broken" in a group chat, three days later nobody remembers the reproduction steps or whether it was fixed. An Issue turns that sentence into a numbered, trackable task linked to commits.

## Open an Issue

In the repo, click **Issues → New issue**. Title and body like this:

**Title**: name the symptom and trigger, not "a bug".

- Bad: `dark mode broken`
- Good: `Dark mode choice is lost after refresh; should remember last selection`

**Body**: a small template is enough:

```markdown
## Symptom

After clicking "Toggle dark", the page turns dark, but refreshing returns it to light.

## Steps to reproduce

1. Open https://YOUR_USERNAME.github.io/my-site/ (or local `index.html`)
2. Click "Toggle dark"
3. Press F5

## Expected

The page stays dark after refresh, matching the last choice.

## Actual

It returns to light and the button label does not reflect the state.

## Environment

- Chrome 131 / macOS 15
- Also reproduces at 375px width
```

The sidebar sets:

- **Labels**: `bug`, `enhancement`, `good first issue`, etc.
- **Assignees**: who works on it. Assign yourself while practicing.
- **Projects / Milestone**: the board from Chapter 21 or the v1.0 milestone.
- **Type**: newer GitHub has Bug/Feature/Task.

Click **Submit new issue**. You get a number such as `#1`. That number is the address used in commits, PRs, and comments.

Open a second one, `#2`: `feat: add an about section`, type Feature, with the desired copy and placement. Chapter 17 fixes `#1` first.

## Issue lifecycle

- **Open**: waiting.
- **Closed**: fixed, cancelled, or duplicate.
- **Comments**: extra details, screenshots, @ mentions.
- **Linked commits / PRs**: `Closes #1` in a PR or commit closes it on merge; a bare `#1` becomes a link.
- **Reference without closing**: `Refs #1` or `Related to #1`.
- **Reopen**: if the problem persists, reopen and keep the discussion.

Closing keywords include `close`, `closes`, `closed`, `fix`, `fixes`, `fixed`, `resolve`, `resolves`, `resolved`, case-insensitive. Do not put them in unrelated commits, or merging a PR closes the issue by surprise.

For sensitive reports (security bugs, leaked tokens), **do not open a public Issue**. Use **Security → Report a vulnerability**; Chapter 28 covers it.

## Templates: make the format reusable

Teams write issues differently, which drives maintainers crazy. Add `.github/ISSUE_TEMPLATE/`:

```text
.github/ISSUE_TEMPLATE/
├── bug_report.yml
└── feature_request.yml
```

GitHub offers templates when clicking New issue; forms force reproduction steps and environment fields. Exercise 24 builds Issue Forms, and W3 has full YAML. Small projects can start with Markdown templates (`.md`); forms are optional.

You can also add a **Config** to disable blank issues or put security and discussion links in the sidebar.

## Labels and boards

When issues pile up, scrolling the list fails. Start with a few labels:

| Label | Meaning |
|---|---|
| `bug` | behavior differs from expectation |
| `enhancement` | new feature or improvement |
| `documentation` | docs issue |
| `good first issue` | suitable for a first contributor |
| `help wanted` | maintainers want someone to pick it up |
| `question` | usage question, not a bug |

Chapter 21 drags issues into a GitHub Projects board with Todo / In Progress / Done. Labels say *what it is*; the board says *where it is*.

## From the command line

With `gh`:

```bash
gh issue create --title "Dark mode choice is lost after refresh" --label bug --body "See steps..."
gh issue list --label bug
gh issue view 1
```

Chapter 26 expands this. The web UI is fine for now.

## Where beginners get burned

- **Vague titles**: "doesn't work", "broken", "optimize this". Maintainers cannot sort or search.
- **No reproduction steps**: state the result but not how to trigger it. Include browser, viewport, and sequence.
- **Five problems in one Issue**: discussion forks and closing it is ambiguous. One verifiable problem per issue.
- **Using issues as chat**: extra info is fine, but conclusions belong in the body or a summary comment, not buried in 30 replies.
- **Pasting tokens, passwords, or personal data into a public issue**: redact or use the private channel.
- **Duplicates**: search first; reference the original and close the duplicate.

## Searchable and manageable

When issues pile up, search syntax beats paging:

```
is:open label:bug assignee:@me
is:issue created:>2026-12-01
label:enhancement no:assignee
```

Type into the Issues search box; `sort:updated-desc` also works. Bulk-select issues to relabel, assign, or close together. From the sidebar you can convert an issue to a Discussion (for open-ended talk). "Create a branch" next to an issue creates a linked branch and puts the issue number in the branch name.

Linking is not only `Closes`: the Development section on a PR links issues manually, and after merge the issue timeline shows "closed this as completed in #PR". If an issue was closed by mistake, reopen it; no need to create another.

## Two common questions

**Why do Issues and PRs share numbers?** They share one numbering space, so `#3` may be either. Check the page type before linking; do not point `Closes #3` at a PR.

**Why did my PR not close the Issue?** The keyword must appear in the PR description or a commit message, in English, as `Closes #1`; a bare `#1` only links. The Issue must be in the same repo.

## One last piece of advice

An Issue is not disposable chat: it should be searchable, referenceable, and closable. After writing, search using keywords from the title; if it cannot be found, the title is too vague. Put logs, screenshots, and reproduction commands in the body instead of adding "still broken" ten times in comments. When closing, add a one-line conclusion for future readers.

## Two things to remember

1. A good Issue = specific title + reproduction + expected/actual + environment.
2. Write `Closes #N` in a PR or commit; merging closes the Issue automatically.

## Next chapter

[Chapter 17: Fix #1 with a Pull Request and complete a real collaboration →](17-pull-requests.md)

**Exercise**: [Exercise 24: Create issue forms and PR templates](../exercises/exercise-24-issue-forms.md) (Skim it now; do the forms after Chapter 23.)

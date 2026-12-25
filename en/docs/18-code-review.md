# Code Review: Beyond "LGTM", Without Turning It into Nitpicking

> **Layer**: Core main line (required) · Chapter 18 / 30 · Project: `my-site`
>
> **What this solves**: What to look for when reviewing a PR, how to comment, and when to Approve or Request changes.
>
> **Continues from**: You just merged your first PR. Now switch to the reviewer's chair.
>
> **Previous**: [Pull Requests: Fix #1 and Land the Change Safely](17-pull-requests.md)

Suppose a friend (or your second account) opens PR #2 on `my-site`: add an About section and wrap the heading in `<h1>`. Open **Files changed** and resist clicking Approve immediately.

## Three things before reading code

1. **PR description and linked Issue**: what problem is being solved? If it says "update page", ask before guessing.
2. **Scope**: any file that should not be there — `.env`, `node_modules`, unrelated lockfile churn? Larger scope means more suspicion.
3. **CI status**: are checks green? If red, read the failure log before hunting in the diff.

Then run it locally:

```bash
gh pr checkout 2
# or git fetch origin pull/2/head:pr-2 && git switch pr-2
```

Open the page, including a phone-width viewport. Review is not only reading characters; run it when you can.

## What to look at, in order

| Priority | Look for | Typical issues |
|---|---|---|
| 1 | Correctness | logic errors, edge cases, async races, state lost on refresh |
| 2 | Security | user input into HTML, secrets committed, over-broad permissions |
| 3 | Maintainability | duplication, unclear names, one function doing three jobs |
| 4 | Tests | coverage for new behavior; manual verification steps |
| 5 | Accessibility / performance | semantic tags, keyboard access, huge images |
| 6 | Style | indentation, quotes, naming — usually automated |

Style is last because tools fix it. Reviewer time belongs in the earlier rows. If the repo has Prettier/ESLint, let CI handle it instead of hand-checking spaces.

## Comments that actually help

**Bad**:

- "This is bad."
- "Rewrite it."
- "Why did you write it this way?"
- "LGTM" on a PR with a security hole.

**Good** — conclusion, reason, and a direction:

- `blocker:` "`innerHTML` with user input is an XSS risk. Use `textContent`, or escape before inserting."
- `question:` "State is lost on refresh — shouldn't the localStorage read happen during initialization? Right now it only writes on click."
- `nit:` "`d` is not obvious; `isDark` reads better. Not blocking."
- `suggestion:` GitHub lets you propose a code block the author applies in one click.

Prefixes are optional but useful: `blocker` means must fix, `nit` means preference, `question` means genuine confusion rather than accusation. Teams can document conventions in CONTRIBUTING.

## A real review of PR #2

Say PR #2 adds:

```html
<section id="about">
  <h2>About</h2>
  <p>The first site I built.</p>
</section>
```

and replaces the dark-mode `<button>` with a styled `<div onclick=...>`. Three comments:

1. `blocker:` A `div` is not keyboard-focusable and does not respond to Enter. Keep `<button type="button">` and style it with CSS; do not trade semantics for looks.
2. `nit:` Wrapping the About section in `<main>` would give the primary content one container, useful when navigation arrives later.
3. `question:` "The first site I built" will age poorly; maybe "This site is my Git and GitHub practice project" is more stable?

After the author pushes fixes, click **Resolve conversation**, then **Review changes → Approve**. For larger problems choose **Request changes**; the author re-requests review when ready.

## Approve, Request changes, or Comment

- **Approve**: you stand behind the merged result. A few `nit`s do not block.
- **Request changes**: correctness, security, or design direction must change first.
- **Comment**: questions or extra info, not blocking. If the question could overturn the approach, Request changes is clearer.

Review is not a vote; one careful reader beats five LGTMs. Teams can require one approval through branch protection (Chapters 23 and 28).

## How authors respond

- **Do not get defensive**: comments target code, not you. Restate the concern to confirm you understood it.
- **Answer each point**: "fixed in abc1234" or explain why not. Resolve conversations only after responding.
- **Do not add ten unrelated files**: the reviewer just finished reading; a pile of formatting makes comments lose their anchors.
- **Be careful force-pushing after review**: it detaches comment positions. Explain in the thread if you must.

## Where beginners get burned

- **Approving without reading the diff**: that is not review.
- **Treating nits as blockers**: personal preference stalls the PR and makes people afraid to open one.
- **"This is bad" with no fix**: the author has to guess. Give reason and direction.
- **Raising major issues after merge**: review before, or open a follow-up Issue. Do not retroactively reject the work.
- **Reviewing code you never ran**: for deployment, config, and data changes, run it locally.
- **Using review to haze newcomers**: how you raise an issue matters more than how many you find.

## A copyable review checklist

Scan a PR in this order and you rarely miss the big issues:

- [ ] Does the description match the linked Issue? Is the scope larger than described?
- [ ] Error handling, edge cases, nulls, async ordering covered?
- [ ] User input into HTML / SQL / shell? Permissions widened?
- [ ] Tests or reproducible manual verification for new behavior?
- [ ] Naming, duplication, single responsibility? Style via formatter.
- [ ] Accessibility: semantic tags, keyboard use, contrast, alt text.
- [ ] Any `.env`, large files, unrelated formatting, or lockfile churn?

To verify locally, run `gh pr checkout NUMBER` and execute the project. Include command, error, and browser/OS version in comments so the author can reproduce.

## Two things to remember

1. Review in order: correctness, security, maintainability, tests, accessibility, style. Comments give conclusion, reason, and fix.
2. Approve means you stand behind the result; Request changes for blockers. LGTM is not a courtesy.

## Next chapter

[Chapter 19: Let GitHub Actions check `my-site` for you →](19-github-actions.md)

**Exercise**: [Exercise 3: Pull Request workflow](../exercises/exercise-3-pull-request.md) (Includes a review step; run it with this checklist.)

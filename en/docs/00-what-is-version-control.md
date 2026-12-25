# From a Pile of "Final" Files: What Version Control Actually Solves

> **Layer**: Core main line (required) · Chapter 00 / 30 · Project: `my-site`
>
> **What this solves**: Why you need version control, and what Git and GitHub each do.
>
> **Continues from**: This is the starting point. The next 29 chapters build the same project, `my-site`, from an empty folder to a release.
>
> **Previous**: [Preface](00-preface.md)

Start with a folder most of us have seen:

```
thesis_draft.docx
thesis_revision_1.docx
thesis_revision_2.docx
thesis_final.docx
thesis_final_really_final.docx
thesis_advisor_wants_more_changes.docx
```

You want "the introduction from last Wednesday, before it got broken" and your only tool is guessing from filenames. Two people editing the same chapter means emailing files back and forth until nobody knows whose copy won. Version control exists for exactly this: every change leaves a snapshot with a message, you can jump back to any snapshot, and several people can work in parallel.

## A commit is a save point

A Git commit is more than the current file contents. It stores a snapshot plus four pieces of context:

- who made it (name and email)
- when it was made
- a message (for example `fix: keep mobile navigation from covering content`)
- which commit came before it (the parent)

Those commits form a history. `git log` shows it, and you can return to any point. Think of save points in a game — except Git also gives you branches, so you can try a risky change on a separate timeline, delete it if it goes badly, and leave the main timeline untouched.

Version control has gone through three rough generations: local-only systems such as RCS, centralized systems such as SVN and CVS where everyone depends on one server, and distributed systems where every clone has the full history and works offline. Git belongs to the third generation. Linus Torvalds wrote it in 2005 to manage the Linux kernel, and it later became the default.

## Git and GitHub are not the same thing

The names look alike, but the jobs differ:

| | Git | GitHub |
|---|---|---|
| What it is | Version control software installed on your computer | A hosting and collaboration platform for Git repositories |
| Responsibility | Commits, branches, merges, undo | Remote repositories, Issues, PRs, Actions, permissions |
| Works offline? | Yes, almost everything is local | No, it needs a network |
| Who makes it | Maintained as open source | A company owned by Microsoft |

You can use Git alone for years without touching GitHub. The reverse does not work: repositories on GitHub are Git underneath. One way to picture it: Git is the memory card in your camera, GitHub is the shared album where you and other people edit together. Changes on your laptop do not appear on GitHub by themselves — you need `git add`, `git commit`, and then `git push`. Pulling other people's work requires `git pull`. We will walk that path in Chapters 07, 08, and 14.

## The project we will build: `my-site`

Starting in the next chapter we build one small project: a static personal homepage called `my-site`. It is small enough that business logic never gets in the way, but complete enough to exercise the GitHub workflow you will actually use. By the end it looks roughly like this:

```
my-site/
├── index.html
├── style.css
├── README.md
├── scripts/check-links.mjs
└── .github/workflows/ci.yml
```

The route through the main line:

1. Chapters 00–05: concepts, account, local setup.
2. Chapters 06–13: build `my-site` locally; commit, branch, merge, resolve a conflict, undo.
3. Chapters 14–18: push to GitHub; use an Issue and a Pull Request for one real change.
4. Chapters 19–25: add CI, turn on Pages, create a project board, publish v1.0.0.
5. Chapters 26–29: day-to-day tooling, large files, security, and the API.

Each chapter solves one problem and continues from the previous chapter's result. You do not need to read everything first — type along. Every chapter ends with where to go next and which exercise checks the skill.

## Why cloud drives and chat logs are not enough

People ask: if I sync a folder to a cloud drive, doesn't it keep history too? Cloud-drive history usually snapshots whole files by time; it cannot answer "who changed this line and why". Chat logs are worse: five versions fly past, you cannot tell which is final, and you cannot see the difference between two edits.

Version control adds exactly what collaboration needs:

- **Commits with messages**: every change carries a reason; `git log --grep` finds it.
- **Comparable diffs**: `git diff` works line by line, not "these two files differ".
- **Parallel branches**: two people work separately and merge later instead of waiting.

Another common mistake is "we will adopt version control when the project gets big". The opposite is true. While the project is small, history is simple and committing after each small task is easiest; by the time ten people edit at once, retrofitting history is too late.

## Three things not to misread

1. **Git is not automatic backup**: if you never commit, it records nothing. A dead disk still takes the local repo with it.
2. **Commit is not upload**: `git commit` writes local history; `git push` syncs to GitHub.
3. **A branch is not a folder copy**: it is a pointer to a commit. Creating and deleting are cheap; do not fear branching.

## How to judge commit size

A practical rule: if reverting the commit leaves the project buildable, the page openable, and tests passing, the commit is small enough. If it mixes "style change" and "login fix", it is too big. Smaller is not always better; each commit should be explainable and revertible on its own. Chapter 08 shows how to split a change on `my-site` into meaningful commits.

## Two things to remember

1. Version control is not just backup; it is history that has messages, can be revisited, and can branch.
2. Git manages history locally; GitHub hosts it and adds collaboration. `push` and `pull` connect the two.

## Next chapter

[Chapter 01: What GitHub is and what you do on it →](01-what-is-github.md)

**Exercise**: [Exercise 1: Create your first repository](../exercises/exercise-1-create-repo.md) (Bookmark it. Do it after Chapter 14, when the local repository exists.)

# Preface: How to Read This Guide

> **Layer**: Book guide (read first) · then go to Chapter 00

This project has 110 tutorials and 39 exercises. You do not need to read all of them in order. Understand the three layers first and you save a lot of time.

## Three layers: main line, reference, advanced branch

| Layer | Contains | How to use |
|---|---|---|
| **Core main line (required)** | Chapters 00–29, 30 chapters | Read in order, typing along |
| **Reference (lookup)** | Letter series A–V and Z, plus the 00-* stage guides | Jump by heading when needed; no need to read through |
| **Advanced branch (optional)** | W, X, and Y series | After the main line or when work requires it |

The main line is not 30 unrelated manuals. From Chapter 00 to 29 we build one project: **`my-site`**, a static personal homepage. You will create a local repo, commit, branch, merge, resolve a conflict, undo, push to GitHub, write a README, open an Issue, submit a PR, review code, configure Actions, enable Pages, set up a Projects board, contribute to open source, configure team permissions, choose a workflow, tag and publish v1.0.0, use `gh`, handle large files, configure security, and call the API. Each chapter continues from the previous result.

Each chapter opens with two things: what problem it solves and how it relates to the previous chapter. Each ends with the next chapter and a matching exercise. If you cannot tell within 30 seconds where a page sits in the main line, the navigation failed — open an Issue.

## Why this book exists

Chinese-language Git and GitHub material is plentiful, with three common flaws: commands without scenarios; outdated UI and pricing; or a translated official manual that still leaves you unable to work. This guide tries "problem first, solution second", with real error messages, real command output, and places beginners get burned. Where pricing, Actions versions, or UI paths are involved, it notes "at time of writing"; check the current GitHub page.

## Who this is for

- Complete beginners to Git and GitHub;
- Developers who know basic commands but never ran a full PR / Actions / release flow;
- Maintainers writing team conventions and documentation;
- Anyone who wants to contribute to open source but does not know how to open a first PR.

If you already have experience, read the two opening lines and the "two things to remember" at the end of each chapter, then decide whether to read the middle. Use the reference material by lookup, not cover to cover.

## Companion resources

- [Learning roadmap (BEGINNER.md)](../BEGINNER.md): 30 chapters in five levels aligned with the main line.
- [39 exercises](../exercises/): each says which chapter it belongs to and when to do it.
- [Full directory (README.md)](../README.md): everything listed by layer.
- Online: [GitHub Complete Guide](https://wangzi5151.github.io/github-complete-guide/) with search and reading progress.

## One suggestion

Do not only read. Each chapter takes ten-odd minutes; open a terminal and type along. Encountering an error, read `git status` first, then the "where beginners get burned" section. Still stuck? Open an Issue with reproduction steps — that itself is the skill from Chapter 16.

## Next chapter

[Chapter 00: From a pile of "final" files — what version control actually solves →](00-what-is-version-control.md)

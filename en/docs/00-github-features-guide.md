# Stage Guide: GitHub Feature Map

> **Layer**: Reference (lookup) · stage overview, not part of the numbered main line
>
> **How to read**: learn what problem each feature solves, then open the chapter when you need it.

GitHub has many features; the main line uses the core ring. Ordered from "code" to "live":

| Feature | Problem it solves | Main-line chapter |
|---|---|---|
| Repo / Code | store code, inspect commits, switch branches | [Chapter 14](14-create-repo.md) |
| README / docs | make a project understandable in 30 seconds | [Chapter 15](15-readme-docs.md) |
| Issues | record bugs, requests, tasks | [Chapter 16](16-issues.md) |
| Pull Requests | request merge, review, discuss | [Chapter 17](17-pull-requests.md) |
| Code Review | check correctness, security, maintainability | [Chapter 18](18-code-review.md) |
| Actions | automated checks, builds, deploys | [Chapter 19](19-github-actions.md) |
| Pages | static site hosting | [Chapter 20](20-github-pages.md) |
| Projects | boards and task status | [Chapter 21](21-github-projects.md) |
| Releases | version publishing and notes | [Chapter 25](25-tags-releases.md) |

## When to look at peripheral features

- **Discussions**: community Q&A and polls; open when a user community exists. See [I](I-github-discussions.md).
- **Packages**: when publishing npm/Docker packages. See [J](J-github-packages.md).
- **Copilot**: AI assistant while coding. See [H](H-github-copilot.md) and [W7](W7-copilot-advanced.md).
- **Projects advanced use**: multi-repo, automation, Roadmap. See [W27](W27-project-management.md).
- **Enterprise**: orgs, audit, SSO, compliance. See [W16](W16-github-enterprise.md).

## One counterintuitive point

Issues and PRs are not forums. They are **task records that commits and merges close**. `Closes #1` binds code changes to a problem — that is the core of GitHub collaboration. Do not use them as chat.

---

<!-- stage-nav -->
**Previous**: [Stage Guide: Git Command Map](00-git-basics-guide.md) · **Next**: [Stage Guide: Collaboration and Open Source Map](00-team-collaboration-guide.md) · [Back to main README](../README.md)

# Stage Guide: Collaboration and Open Source Map

> **Layer**: Reference (lookup) · stage overview, not part of the numbered main line
>
> **How to read**: this page shows where "working with other people" is covered; operations live in [Chapters 22–24](22-fork-contribute.md).

One person needs only Git. Two or more need answers: who can change what, how changes are proposed, who reviews, and when things ship. The main line splits this into three chapters:

| Question | Chapter | Key concepts |
|---|---|---|
| No write access — how do I contribute? | [Chapter 22 Fork and open source](22-fork-contribute.md) | fork, upstream, PR from fork, CLA/DCO |
| How do several maintainers avoid breaking things? | [Chapter 23 Team collaboration](23-team-collaboration.md) | roles, branch protection, CODEOWNERS, templates |
| What cadence do we merge and release on? | [Chapter 24 Git workflows](24-git-workflow.md) | GitHub Flow, Git Flow, GitLab Flow, trunk-based |

## Three separate responsibilities

- **Permissions** decide "can you" (Chapter 23).
- **Process** decides "how should you" (Chapter 24).
- **Review** decides "is it good" (Chapter 18).

All three are needed: permission without process is chaos; process without permission is blocked; process without review accumulates bugs.

## Minimum team launch checklist

- [ ] `main` protected: PR required, CI required, force push blocked.
- [ ] At least one reviewer; CODEOWNERS covers workflows and release scripts.
- [ ] PR/Issue templates and CONTRIBUTING document commit format, branch naming, local setup.
- [ ] Least-privilege roles; remove access when people leave.
- [ ] Agree on review response time and release cadence in writing, not verbally.

## Further reading

- Detailed team conventions: [W26](W26-team-collaboration.md), [W27](W27-project-management.md).
- Open source operations: [Y1](Y1-open-source-project-management.md), [Y2 capstone](Y2-open-source-capstone.md).
- Enterprise governance: [W16](W16-github-enterprise.md), [W25](W25-enterprise-governance.md).

---

<!-- stage-nav -->
**Previous**: [Stage Guide: GitHub Feature Map](00-github-features-guide.md) · **Next**: [Stage Guide: Security and Automation Map](00-security-devops-guide.md) · [Back to main README](../README.md)

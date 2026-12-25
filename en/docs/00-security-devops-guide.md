# Stage Guide: Security and Automation Map

> **Layer**: Reference (lookup) · stage overview, not part of the numbered main line
>
> **How to read**: security and automation are not separate silos; they intersect in Actions, dependencies, permissions, and releases. Skim the map, then open chapters as needed.

## Where they sit in the main line

- **Automation**: [Chapter 19 Actions](19-github-actions.md) builds the first workflow; [Chapter 20 Pages](20-github-pages.md) deploys; [Chapter 25 Releases](25-tags-releases.md) publishes.
- **Security**: [Chapter 28 Security and permissions](28-security-permissions.md) covers account, repo, Actions, and dependency layers, plus leak response order.
- **Permissions**: branch protection and roles in [Chapter 23](23-team-collaboration.md) are the foundation.

## Checklist ordered by risk

| Risk | Minimum action | Where |
|---|---|---|
| Account takeover | 2FA, offline recovery codes, clean sessions | Chapter 03 |
| Token leak | fine-grained PAT with expiry; revoke before cleaning history | Chapter 28 |
| Secret committed | `.gitignore` + Secret Scanning + Push Protection | Chapters 08, 28 |
| Over-privileged Actions | default `contents: read`, per-job grants | Chapters 19, 28 |
| Vulnerable dependency | Dependabot alerts + security updates + lockfiles | Chapter 28 |
| Accidental production deploy | Environment approvals, protected branches, OIDC | Chapters 23, 28 |
| Repo bloated by large files | Git LFS or Release assets | Chapter 27 |

## Automation is not free

Every workflow adds maintenance cost and attack surface. Ask three questions:

1. Does it replace repeated human work?
2. Will failure actually block merging? If not, a green check is decoration.
3. What permissions does it need? Grant the minimum and keep secrets in Environments.

## Further reading

- Docker, K8s, Terraform, database CI/CD: [W17](W17-docker-actions.md), [X5](X5-kubernetes-github-actions.md), [X6](X6-terraform-iac-github.md), [W19](W19-database-cicd.md).
- Supply chain: [W13](W13-supply-chain-security.md), [W10](W10-advanced-security.md).
- Security best practices summary: [O-security-best-practices.md](O-security-best-practices.md).

---

<!-- stage-nav -->
**Previous**: [Stage Guide: Collaboration and Open Source Map](00-team-collaboration-guide.md) · **Next**: [Stage Guide: Choosing an Advanced Branch](00-advanced-features-guide.md) · [Back to main README](../README.md)

# Security and Permissions: Deleting the File Is Too Late

> **Layer**: Core main line (required) · Chapter 28 / 30 · Project: `my-site`
>
> **What this solves**: Manage account, repository, Actions, and dependency permissions — and know what to do first when a secret leaks.
>
> **Continues from**: The project deploys and handles large files. Now add the layer that is easiest to ignore and most expensive to get wrong: security.
>
> **Previous**: [Large Files: One 142 MB Image Is Enough to Choke Your Repo](27-git-lfs.md)

One baseline: **once a secret enters a public repo, treat it as leaked**. Deleting the file, editing the commit, or removing the branch does not make clones and crawlers forget. The first step is always revoke, then clean history.

## Account layer: lock the entrance

- **Two-factor authentication**: enabled in Chapter 03; keep recovery codes offline. Add a passkey or security key if possible.
- **Sessions and SSH keys**: periodically remove devices you do not recognize under Settings → Sessions and SSH keys. Selling an old laptop starts with deleting its key.
- **Personal Access Tokens (PAT)**: avoid them; prefer `gh auth login` or a GitHub App. When unavoidable, use a **fine-grained token** limited to the needed repo and permissions, with an expiry. Classic tokens with broad `repo` scope are too much.
- **Never show tokens in chat or screenshots**: strings starting `gho_` or `ghp_` are passwords. If one leaks, revoke under Settings → Developer settings immediately.

## Repository layer: keep secrets out and contained

`.gitignore` is the first gate (Chapter 08), but humans forget. GitHub's scanners are the second:

- **Secret scanning**: on by default for public repos; private repos need Advanced Security on some plans.
- **Push protection**: blocks commits containing secrets before they leave your machine:

  ```
  remote: - Push cannot contain secrets
  remote:
  remote:   —— GitHub Personal Access Token ——————————————————
  remote:   locations:
  remote:     - commit: 1a2b3c4
  remote:       path: config/.env:3
  remote:
  remote:   To push, remove the secret or follow the link to allow it.
  ```

  Do not click "allow secret" unless it is a fake test value with no access anywhere.

- **Dependabot alerts**: flags vulnerable dependencies. Enable alerts and security updates under Settings → Code security.
- **CodeQL / code scanning**: static analysis for injection, path traversal, and similar issues; free on public repos.
- **Private vulnerability reporting**: lets researchers report privately instead of opening a public Issue.

`my-site` is static with few dependencies, but still enable secret scanning and push protection. Once npm dependencies appear, Dependabot matters.

## Actions layer: automation is attack surface

Workflows run arbitrary commands; broad permissions are a backdoor. Hard rules:

1. **Read-only by default**:

   ```yaml
   permissions:
     contents: read
   ```

   Add write permissions only where needed, preferably per job:

   ```yaml
   jobs:
     release:
       permissions:
         contents: write
   ```

2. **Tiered secrets**: repository Secrets are available to every workflow. Sensitive deploys belong in **Environment** Secrets with required reviewers, and only protected branches can deploy.
3. **Pin action versions**: `@v7` at minimum; sensitive repos pin to a commit SHA. Never `@main`.
4. **Do not abuse `pull_request_target`**: it has write permissions. If it also checks out the PR branch's code, an attacker can alter scripts and steal Secrets. Bots that comment on PRs need special care.
5. **No long-lived cloud keys**: use OIDC to obtain short-lived cloud credentials instead of storing AWS/Azure keys in Secrets.
6. **Mask logs**: never echo `${{ secrets.X }}`. `::add-mask::` is a fallback; best not to print.

## Branch and release permissions

Recap of Chapter 23:

- `main`: PR required, CI required, no force push, no deletion.
- At least one approval (GitHub forbids approving your own PR).
- CODEOWNERS for critical paths (`.github/workflows/`, release scripts).
- Production deploys behind Environment approvals, only maintainers.
- Contributors get least privilege; remove access when people leave.

## Dependencies and supply chain

- Commit lockfiles (`package-lock.json`, `pnpm-lock.yaml`) and install with `npm ci`.
- Dependabot can open upgrade PRs, but they still need CI and review; do not auto-merge every major bump.

`.github/dependabot.yml`:

```yaml
version: 2
updates:
  - package-ecosystem: "npm"
    directory: "/"
    schedule:
      interval: "weekly"
  - package-ecosystem: "github-actions"
    directory: "/"
    schedule:
      interval: "weekly"
```

The second entry keeps Actions versions from going stale.

## When a secret actually leaks

In order, not starting with deleting the file:

1. **Revoke/rotate**: cancel the GitHub token in Settings; disable the cloud key in its console; change the database password.
2. **Investigate usage**: audit log, Actions runs, cloud access logs — was it used?
3. **Clean history**: `git filter-repo --path leaked-file --invert-paths`, force push, tell collaborators to re-clone. This reduces spread; it does not recall clones.
4. **Prevent repeats**: enable push protection, fix `.gitignore`, add pre-commit scanning (gitleaks).
5. **Postmortem**: why was it committed? Process or tooling gap? Fix it.

For an open source project, consider a security advisory to notify downstream users.

## Where beginners get burned

- **Deleting the file without revoking**: history still contains it and attackers may already have it. Revoke first.
- **Committing `.env`, then `git rm` and committing again**: history keeps it. Use `git filter-repo`, and assume it leaked.
- **Giving Actions full `write` permissions**: one compromised dependency can change code or publish releases. Grant per job.
- **Classic PATs that never expire**: one leak is valid forever. Fine-grained + expiry.
- **Running secret-using deploys on fork PRs**: Secrets are unavailable; forcing `pull_request_target` introduces injection risk.
- **Real user data or logs in public repos**: even "test data" may violate privacy rules.

## Two common questions

**Secret Scanning alerts on a token in history even though the file was deleted?** It scans history, not the working tree. Revoke the token first, then decide whether to rewrite history with `git filter-repo`. If the repo is public and the token was valid, treat it as leaked and inspect usage logs.

**Why can Actions not read repository Secrets?** Fork PRs do not receive Secrets by default. On an ordinary PR, check the Secret name spelling, environment scoping, and whether the job runs in the right environment.

## One last piece of advice

Security is a habit, not a one-time setup: enable 2FA, Secret Scanning, and branch protection for new repos; write least-privilege workflows; watch Dependabot for new dependencies; remove access promptly. On a leak, revoke, investigate, then clean history — wrong order enlarges the damage. Put this on the team checklist instead of learning after an incident.

## Two things to remember

1. A leaked secret: revoke first, then clean history. `.gitignore` cannot stop what is already committed; push protection and secret scanning are the second gate.
2. Actions default read-only, permissions per job; sensitive deploys use protected Environments, not long-lived cloud keys.

## Next chapter

[Chapter 29: Connect `my-site` to the outside world with APIs and Webhooks →](29-api-webhooks.md)

**Exercise**: [Exercise 14: Security scanning in practice](../exercises/exercise-14-security-scan.md) (Ready now; Exercise 34 builds a fuller security baseline.)

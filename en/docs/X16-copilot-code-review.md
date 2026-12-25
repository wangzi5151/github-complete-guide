# GitHub Copilot Code Review Guide

> **Layer**: Advanced branch (optional) · read after the related main-line chapter
>
> **How to read**: lookup material — jump by heading when you need it; no need to read end to end.

> AI code review has become a default practice. Copilot can review PRs automatically, catch vulnerabilities and give consistent suggestions. This guide covers two approaches: native web review and Actions-based automated review.

## Why Use AI Code Review?

- **Instant, always on**: review the moment a PR opens, no waiting for teammates.
- **Broad coverage**: common bugs, security issues and style problems are caught more thoroughly by a machine.
- **Lower barrier**: small teams and solo projects get formal code review too.
- **Assistant, not replacement**: AI is the first pass; humans still decide on architecture and business logic.

## Approach 1: Native Copilot Review on the Web

On the GitHub web UI, you can ask Copilot to review a PR:

1. Open a Pull Request
2. Find the Copilot entry in the **Reviewers** section on the right
3. Request a review from Copilot (or click the Copilot icon)
4. Copilot posts inline comments under **Files changed** plus an overall summary

```
┌─────────────────────────────────────────────┐
│  Reviewers                                   │
│  ┌─────────────────────────────────────┐    │
│  │  👤 Alice (approved)                 │    │
│  │  🤖 Copilot   [Request review]       │    │
│  └─────────────────────────────────────┘    │
│                                             │
│  Copilot review:                            │
│  • 3 suggestions (1 high, 2 medium)         │
│  • Line 42: potential null-pointer risk     │
└─────────────────────────────────────────────┘
```

**Availability:** Copilot Business / Enterprise and other paid plans (check the official docs).

## Approach 2: Automated Review with Actions

Use `github/copilot-code-review-action` to trigger AI review on every PR automatically:

```yaml
name: Copilot Code Review

on:
  pull_request:
    types: [opened, synchronize, reopened]

permissions:
  contents: read
  pull-requests: write

jobs:
  review:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v7
      - name: AI Code Review
        uses: github/copilot-code-review-action@v1
        with:
          token: ${{ secrets.GITHUB_TOKEN }}
```

**Sample review output:**

```markdown
## Copilot Code Review Summary

### 🔴 High
- `src/auth.js:42` — password is not hashed, plaintext storage risk

### 🟡 Medium
- `src/api.js:15` — no API timeout handling
- `src/utils.js:88` — duplicated code, extract a shared function

### 🟢 Suggestions
- Add unit tests for the login failure path
```

## Comparing the Three Approaches

| Approach | Trigger | Result location | Best for |
|----------|---------|-----------------|----------|
| Native web Copilot | Manual request | Inline PR comments | On-demand review, deep questions |
| Actions automated | Every PR | PR comment summary | Continuous guard, always on |
| Human review | Manual | Inline PR comments | Key decisions, architecture |

## What AI Is Good At

| Strength | Examples |
|----------|----------|
| Security vulnerabilities | SQL injection, XSS, leaked secrets, plaintext passwords |
| Null pointers / unhandled errors | Missing null checks, uncaught exceptions |
| Performance issues | N+1 queries, IO inside loops |
| Code style | Naming, formatting, best practices |
| Dependency risks | Outdated or vulnerable dependencies |

## Best Practices

1. **AI + human combined**: let AI scan first, humans focus on architecture and business logic.
2. **Give context**: write a clear PR description, the review gets more accurate.
3. **Treat as suggestions**: AI can be wrong — judge each item.
4. **Pair with Rulesets**: require reviews before merging (see [GitHub Rulesets](W5-github-rulesets.md)).
5. **Control the scope**: enable automated review only on key repos to reduce noise.
6. **Layered security**: Copilot review + CodeQL/Dependabot (see [Security Best Practices](O-security-best-practices.md)).

## Limitations

- **No runtime view**: static analysis only; cannot catch concurrency/runtime issues.
- **False positives**: less accurate than humans on complex business logic.
- **Limited context**: very large PRs may not be fully covered.
- **Paid feature**: some capabilities require paid plans.

## Related Resources

- [GitHub Copilot Introduction →](H-github-copilot.md)
- [GitHub Copilot Complete Guide →](X1-github-copilot-complete-guide.md)
- [Code Review →](18-code-review.md)
- [GitHub Security Best Practices →](O-security-best-practices.md)

---

<!-- side-nav -->
**Previous**: [GitHub MCP: Let AI Operate Your Repositories](X15-mcp-github.md) · **Next**: [Complete Guide to Managing Open Source Projects on GitHub](Y1-open-source-project-management.md) · [Back to main README](../README.md)

# GitHub Copilot Introduction

> **Layer**: Reference (lookup) · outside the 00–29 main line
>
> **How to read**: lookup material — jump by heading when you need it; no need to read end to end.

> GitHub Copilot has evolved from a "code completion tool" into an **AI coding agent**: completion, chat, multi-file edits, automatic bug fixing, running commands — covering nearly the whole development loop. This guide gives you the big picture.

## What is GitHub Copilot?

GitHub Copilot is GitHub's AI coding assistant, built on large language models and deeply integrated into editors, the command line and GitHub's web UI. It accelerates every step of development:

```
Open issue → Analyze requirements → Write code → Generate tests → Fix vulnerabilities → Review → Merge PR
    └──────────────────────── Copilot at every step ────────────────────────┘
```

## Core Capabilities

| Capability | Description |
|------------|-------------|
| **Code Completion** | Inline suggestions as you type, accept with `Tab` |
| **Copilot Chat** | In-editor conversation: explain code, write functions, answer questions |
| **Coding Agent** | Given a task, it reads code, edits multiple files, runs tests and iterates until done |
| **Copilot CLI** | Natural-language commands and error troubleshooting in the terminal |
| **Copilot Autofix** | Auto-generates patches for discovered vulnerabilities |
| **PR Review / Summary** | Summarizes PR changes and suggests review comments |
| **Multi-model** | Choose from GPT, Claude, Gemini and more |
| **Multi-language / multi-IDE** | Dozens of languages; VS Code, JetBrains, Visual Studio, Neovim, etc. |

## Installation and Usage

### VS Code

1. Install the **GitHub Copilot** extension
2. Install **GitHub Copilot Chat** (merged in recent versions)
3. Sign in with your GitHub account
4. Start coding — Copilot suggests automatically

> Official plugins exist for JetBrains, Visual Studio, Xcode, Neovim and more. See the [Copilot docs](https://docs.github.com/copilot).

### Basic Usage

```javascript
// Type a comment, Copilot generates the code
// Calculate the sum of two numbers
function add(a, b) {
    // Copilot auto-completes
}

// Type a function name, Copilot generates the implementation
function fibonacci(n) {
    // Copilot auto-generates
}
```

### Accepting Suggestions

| Operation | Shortcut |
|-----------|----------|
| Accept | `Tab` |
| Reject | `Esc` |
| Next suggestion | `Alt+]` / `Option+]` |
| Previous suggestion | `Alt+[` / `Option+[` |
| Inline chat | `Ctrl+I` / `Cmd+I` |

## Copilot Chat

### Common Prompts

```
Write a function that calculates the average of an array
Explain what this code does
Write unit tests for this function
Optimize this code for performance
Find the bug in this code
/explain   Explain the selected code
/fix       Fix the selected code
/tests     Generate tests for the selected code
```

## Coding Agent

Copilot's most important current form: give it a task, and it reads code, edits multiple files, runs commands and fixes errors until done.

**Enable in VS Code:** switch the Chat panel mode from "Ask" to "Agent".

```
You: Add user login to this project, including a DB table and API endpoint

The agent will:
1. Read the project structure
2. Make a plan
3. Implement file by file
4. Run tests and fix failures
5. Report back
```

> Deep dive: [GitHub Copilot Complete Guide](X1-github-copilot-complete-guide.md) and [Copilot Workspace and AI Agents](X14-github-copilot-workspace-agents.md).

## Copilot CLI

```bash
# Via gh (GitHub CLI)
gh copilot suggest "how do I find files larger than 100MB recursively"

# Standalone Copilot CLI
copilot "explain this error: Error: Cannot find module 'express'"
```

Install: `brew install copilot` (macOS) or `npm install -g @github/copilot`.

## Usage Tips

### 1. Write Good Comments

```python
# Good comment — Copilot understands your intent
def calculate_bmi(weight, height):
    """Calculate BMI. weight in kg, height in m."""
    # Copilot generates a correct implementation

# Vague comment
def calc(x, y):
    # Copilot may not understand your intent
```

### 2. Use Meaningful Function Names

```javascript
function formatDateToYYYYMMDD(date) {
    // Copilot generates date formatting code
}

function fmt(d) {   // ❌ hard to guess intent
}
```

### 3. Provide Context

```typescript
interface User {
    id: number;
    name: string;
    email: string;
}

// Copilot generates an implementation matching the User interface
function createUser(name: string, email: string): User {
    // ...
}
```

### 4. Custom Instructions

Create `.github/copilot-instructions.md` in the repo root to constrain Copilot globally:

```markdown
- Use TypeScript strict mode, no any
- Unit tests with vitest
- Comments and commit messages in English
```

## Pricing (subject to change — check the official page)

| Plan | Price | Description |
|------|-------|-------------|
| **Copilot Free** | Free | Limited completions + chat/agent requests per month |
| **Copilot Pro** | $10/month | Individuals, unlimited completions + full features |
| **Copilot Pro+** | $39/month | Individuals, premium models and more quota |
| **Copilot Business** | $19/user/month | Teams, org-level management |
| **Copilot Enterprise** | $39/user/month | Enterprise, knowledge bases, custom models |

> Students, teachers and open-source maintainers get Copilot Pro **free** — see [GitHub Education](https://education.github.com/). Latest pricing: [official plans page](https://github.com/features/copilot/plans).

## Privacy and Security

- Paid plans (Pro/Business/Enterprise): your code is **not** used for model training.
- Enterprise can disable snippet sharing and has audit logs.
- Secrets (API keys, etc.) should still follow security rules — never hardcode them.

## Limitations

1. **Not perfect**: suggestions may be wrong; review is mandatory.
2. **Security risk**: may generate vulnerable code; pair with code scanning.
3. **Copyright**: generated code may carry licensing risk.
4. **Context-dependent**: complex business logic needs more guidance.

## Best Practices

1. **Always review**: Copilot is the copilot, you keep the wheel.
2. **Understand the code**: know every line you accept.
3. **Test the code**: generated code must pass CI too.
4. **Layered security**: Copilot Autofix + CodeQL.
5. **Keep learning**: Copilot accelerates, it doesn't replace you.

## Related Resources

- [GitHub Copilot](https://github.com/features/copilot)
- [Copilot Documentation](https://docs.github.com/copilot)
- [GitHub Copilot Complete Guide →](X1-github-copilot-complete-guide.md)
- [Copilot Advanced →](W7-copilot-advanced.md)
- [Copilot Workspace and AI Agents →](X14-github-copilot-workspace-agents.md)

---

<!-- side-nav -->
**Previous**: [Git Visualization Guide (Illustrated)](G-visual-guide.md) · **Next**: [GitHub Discussions Introduction](I-github-discussions.md) · [Back to main README](../README.md)

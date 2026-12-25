# GitHub MCP: Let AI Operate Your Repositories

> **Layer**: Advanced branch (optional) · read after the related main-line chapter
>
> **How to read**: lookup material — jump by heading when you need it; no need to read end to end.

> MCP (Model Context Protocol) lets AI assistants connect to external tools and data. GitHub's official MCP Server turns natural language into real repository operations — issues, PRs, Actions and more.

## What is MCP?

**MCP (Model Context Protocol)** is an open standard, originally introduced by Anthropic and now widely adopted across the industry. It solves one core problem:

```
Before: AI could only chat, with no access to your real data
After:  AI connects to GitHub, databases, filesystems... through MCP,
        like plugging in external devices
```

A MCP Server gives an AI model "hands and eyes". With the GitHub MCP Server connected, AI can actually read repositories, create issues and run Actions instead of pretending to.

## What is the GitHub MCP Server?

[github/github-mcp-server](https://github.com/github/github-mcp-server) is GitHub's official MCP Server (30k+ stars). It exposes GitHub capabilities to AI tools in two forms:

| Form | Description | Best for |
|------|-------------|----------|
| **Remote (hosted)** | GitHub-hosted service at `https://api.githubcopilot.com/mcp/` | Easiest, default choice |
| **Local (self-run)** | Run it yourself with Docker or a binary | Intranet, GHES, fine-grained control |

### What it can do

| Area | Examples |
|------|----------|
| **Repository management** | Browse code, search files, analyze commits, understand structure |
| **Issue/PR automation** | Create/update/manage issues and PRs; triage bugs, review code |
| **CI/CD intelligence** | Monitor Actions runs, analyze failures, manage releases |
| **Code analysis** | View security findings, Dependabot alerts, code patterns |
| **Team collaboration** | Access discussions, manage notifications, analyze activity |

## Quick Start: VS Code Remote Mode

Prerequisites: VS Code 1.101+, signed in to GitHub Copilot.

### Option 1: One-click install

Open the [github-mcp-server repo](https://github.com/github/github-mcp-server) and click the **"Install Server"** button in the README. Then switch Copilot Chat to **Agent mode** — the server starts automatically.

### Option 2: Manual configuration

Add to your VS Code MCP config (OAuth sign-in):

```json
{
  "servers": {
    "github": {
      "type": "http",
      "url": "https://api.githubcopilot.com/mcp/"
    }
  }
}
```

With a PAT (Personal Access Token):

```json
{
  "servers": {
    "github": {
      "type": "http",
      "url": "https://api.githubcopilot.com/mcp/",
      "headers": {
        "Authorization": "Bearer ${input:github_mcp_pat}"
      }
    }
  },
  "inputs": [
    {
      "type": "promptString",
      "id": "github_mcp_pat",
      "description": "GitHub Personal Access Token",
      "password": true
    }
  ]
}
```

### Example prompts (Agent mode)

```
Look at this repo's recent failed Actions runs, analyze the cause and fix it.

Split issue #42 into two sub-tasks and open a PR that closes it.

Summarize what this PR changed and flag any risks.
```

## Running Locally (Docker)

```bash
# Run the official image (OAuth callback on port 8085)
docker run -i --rm -p 127.0.0.1:8085:8085 \
  -e GITHUB_OAUTH_CALLBACK_PORT=8085 \
  ghcr.io/github/github-mcp-server
```

With PAT auth:

```bash
docker run -i --rm \
  -e GITHUB_PERSONAL_ACCESS_TOKEN=ghp_xxx \
  ghcr.io/github/github-mcp-server
```

Then configure it as a `stdio` or local HTTP server in your MCP host.

## Supported MCP Hosts

| Host | Notes |
|------|-------|
| **VS Code** (1.101+) | Official integration, works out of the box in Agent mode |
| **GitHub Copilot CLI** | Use MCP from the terminal |
| **JetBrains / Visual Studio / Xcode** | Via Copilot plugins |
| **Claude Desktop / Claude Code** | Anthropic ecosystem |
| **Cursor / Windsurf / Zed / Codex** | Mainstream AI editors |

## Security Notes

1. **Least privilege**: give the PAT only the scopes the AI truly needs.
2. **Prefer OAuth**: remote mode keeps tokens in memory only.
3. **Enterprise**: GitHub Enterprise Server does not support remote hosting — use local mode.
4. **Review AI actions**: confirm critical operations (merge, delete) before they run.
5. **Policies**: the remote server supports toolset policies for enterprises (see the repo's `docs/policies-and-governance.md`).

## FAQ

**Q: How is MCP different from Copilot's built-in abilities?**
A: Copilot natively sees only the files open in your project. With GitHub MCP, AI can access issues, PRs, Actions, security alerts — full repository context — and work across tools.

**Q: Do I need Docker?**
A: No for remote mode; local mode also supports running a compiled binary directly.

## Related Resources

- [github-mcp-server repository](https://github.com/github/github-mcp-server)
- [Model Context Protocol](https://modelcontextprotocol.io)
- [Copilot Workspace and AI Agents →](X14-github-copilot-workspace-agents.md)
- [GitHub Models →](W11-github-models.md)

---

<!-- side-nav -->
**Previous**: [GitHub Copilot Workspace and AI Agent Development](X14-github-copilot-workspace-agents.md) · **Next**: [GitHub Copilot Code Review Guide](X16-copilot-code-review.md) · [Back to main README](../README.md)

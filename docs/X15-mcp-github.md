# GitHub MCP：让 AI 直接操作你的仓库

> **层次**：进阶支线（选读） · 读完主线相关章节再查
>
> **怎么读**：这一篇是查阅型内容，遇到问题按标题定位，不必从头读到尾。

> MCP（Model Context Protocol）是 2024 年底兴起、2025 年全面爆发的开放协议，让 AI 助手能"接入"外部工具和数据。GitHub 官方 MCP Server 让你用自然语言管理 Issue、PR、Actions——本篇从零讲清楚。

## 什么是 MCP？

**MCP（Model Context Protocol，模型上下文协议）** 是一个开放标准，最初由 Anthropic 提出，已被 OpenAI、Google、Microsoft 等广泛采纳。它解决的核心问题：

```
以前：AI 只能聊天，无法访问你的真实数据
现在：AI 通过 MCP 连接 GitHub、数据库、文件系统……像"外接设备"一样调用工具
```

一个 MCP Server 就相当于给 AI 装上一套"手和眼睛"。比如接上 GitHub MCP Server 后，AI 能真正去读仓库、建 Issue、跑 Actions，而不只是"假装"。

## GitHub MCP Server 是什么？

[github/github-mcp-server](https://github.com/github/github-mcp-server) 是 GitHub 官方的 MCP Server（3 万+ star），把 GitHub 的能力暴露给 AI 工具。官方支持两种形态：

| 形态 | 说明 | 适用 |
|------|------|------|
| **Remote（远程托管）** | GitHub 官方托管的服务 `https://api.githubcopilot.com/mcp/` | 最省事，首选 |
| **Local（本地运行）** | 自己用 Docker / 二进制跑在本地 | 需要内网、GHES、精细控制 |

### 它能做什么

| 场景 | 例子 |
|------|------|
| **仓库管理** | 浏览代码、搜索文件、分析提交、理解项目结构 |
| **Issue / PR 自动化** | 创建、更新、管理 Issue 和 PR；让 AI 帮忙分类 bug、审查代码 |
| **CI/CD 情报** | 监控 Actions 运行、分析构建失败、管理 Release |
| **代码分析** | 查看安全扫描结果、Dependabot 告警、理解代码模式 |
| **团队协作** | 查看 Discussions、管理通知、分析团队活动 |

## 快速上手：VS Code 远程模式

前置条件：VS Code 1.101+、已登录 GitHub Copilot。

### 方式一：一键安装

打开 [github-mcp-server 仓库](https://github.com/github/github-mcp-server)，点 README 里的 **"Install Server"** 按钮即可。完成后把 Copilot Chat 切到 **Agent 模式**，服务器自动启动。

### 方式二：手动配置

在 VS Code 的 MCP 配置中添加（用 OAuth 登录）：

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

用 PAT（个人访问令牌）认证：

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

### 使用示例（Agent 模式对话）

```
你：看看这个仓库最近失败的 Actions，分析原因并修复

Agent 会：
1. 调用 MCP 工具读取 Actions 运行记录
2. 定位失败 Step 和错误日志
3. 修改代码修复
4. 重新提交
```

```
你：把 issue #42 拆成两个子任务，并创建一个 PR 关闭它
你：总结这个 PR 都改了什么，有没有风险
你：给本周的新 issue 打标签并分类
```

## 本地运行（Docker）

如果你不想用远程托管，或需要连接 GitHub Enterprise Server，可以本地跑：

```bash
# 拉取官方镜像并运行（OAuth 登录回调端口 8085）
docker run -i --rm -p 127.0.0.1:8085:8085 \
  -e GITHUB_OAUTH_CALLBACK_PORT=8085 \
  ghcr.io/github/github-mcp-server
```

用 PAT 认证：

```bash
docker run -i --rm \
  -e GITHUB_PERSONAL_ACCESS_TOKEN=ghp_xxx \
  ghcr.io/github/github-mcp-server
```

在 VS Code / Claude / Cursor 等 MCP host 中配置为 `stdio` 或本地 HTTP 服务即可。

## 支持的 MCP Host

| Host | 说明 |
|------|------|
| **VS Code**（1.101+） | 官方集成，Agent 模式开箱即用 |
| **GitHub Copilot CLI** | 终端里也能用 MCP |
| **JetBrains / Visual Studio / Xcode** | 通过 Copilot 插件接入 |
| **Claude Desktop / Claude Code** | Anthropic 全家桶 |
| **Cursor / Windsurf / Zed / Codex** | 主流 AI 编辑器 |

## 安全注意事项

1. **最小权限**：PAT 只给 AI 真正需要的 scope（repo、issues 等），别用全权限令牌。
2. **OAuth 优先**：远程模式优先用 OAuth（令牌只在内存中），比 PAT 更安全。
3. **企业限制**：GitHub Enterprise Server 不支持远程托管，用本地模式。
4. **审查 AI 操作**：AI 能读写仓库了，重要操作（合并、删除）前先人工确认。
5. **策略治理**：远程服务器支持 policy 限制 AI 能调用的工具集，企业可开启（见仓库 `docs/policies-and-governance.md`）。

## 常见问题

**Q: MCP 和 Copilot 原生能力有什么区别？**
A: Copilot 原生只能看到"当前打开的文件/项目"。接上 GitHub MCP 后，AI 能访问 Issues、PR、Actions、安全告警等**仓库全量上下文**，能跨仓库、跨工具干活。

**Q: 一定要用 Docker 吗？**
A: 远程模式不需要；本地模式除了 Docker 也可直接跑编译好的二进制。

**Q: 国内能连远程 MCP 吗？**
A: 远程服务器走 `api.githubcopilot.com`，需要能访问 GitHub 的网络环境，参考 [国内直连完全指南](Q2-china-direct-access.md)。

## 相关资源

- [github-mcp-server 仓库](https://github.com/github/github-mcp-server)
- [Model Context Protocol 官网](https://modelcontextprotocol.io)
- [Copilot Workspace 与 AI Agent →](X14-github-copilot-workspace-agents.md)
- [GitHub Models AI/ML →](W11-github-models.md)

---

<!-- side-nav -->
**上一篇**：[GitHub Copilot Workspace 与 AI Agent 开发](X14-github-copilot-workspace-agents.md) · **下一篇**：[GitHub Copilot 代码审查指南](X16-copilot-code-review.md) · [返回主线目录](../README.md)

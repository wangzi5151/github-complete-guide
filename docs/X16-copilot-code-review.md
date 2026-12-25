# GitHub Copilot 代码审查指南

> **层次**：进阶支线（选读） · 读完主线相关章节再查
>
> **怎么读**：这一篇是查阅型内容，遇到问题按标题定位，不必从头读到尾。

> AI 代码审查从"新奇"变成"标配"。Copilot 能自动审查 PR、发现漏洞、给出一致性建议。本篇介绍两种用法：网页原生审查 + Actions 自动审查。

## 为什么用 AI 审查代码？

- **24/7 秒回**：PR 一开就能审，不用等同事有空。
- **查漏补缺**：常见 bug、安全问题、风格问题机器更全面。
- **降低门槛**：小团队/个人项目也能享受正式 Code Review。
- **辅助而非替代**：AI 是审查的第一道关，关键决策仍需人来拍板。

## 方式一：网页原生 Copilot 审查

在 GitHub 网页的 PR 页面，可以请求 Copilot 来审查：

1. 打开一个 Pull Request
2. 在右侧 **Reviewers** 区域找到 Copilot 入口
3. 请求 Copilot 审查（或点击 Copilot 图标）
4. 稍等片刻，Copilot 会在 **Files changed** 里留下行内评论，并给出整体总结

```
┌─────────────────────────────────────────────┐
│  Reviewers                                   │
│  ┌─────────────────────────────────────┐    │
│  │  👤 张三 (approved)                  │    │
│  │  🤖 Copilot   [Request review]       │    │
│  └─────────────────────────────────────┘    │
│                                             │
│  Copilot 审查结果：                          │
│  • 3 条建议（1 高、2 中）                    │
│  • 建议：第 42 行有潜在空指针风险            │
└─────────────────────────────────────────────┘
```

**适用计划：** Copilot Business / Enterprise 等付费计划（以官方为准）。

## 方式二：Actions 自动审查

用 `github/copilot-code-review-action` 让每个 PR 自动触发 AI 审查，结果直接写进 PR：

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

**审查结果示例：**

```markdown
## Copilot Code Review 摘要

### 🔴 高风险
- `src/auth.js:42` — 密码未做哈希处理，存在明文存储风险

### 🟡 中风险
- `src/api.js:15` — 未处理 API 超时
- `src/utils.js:88` — 重复代码，建议抽取公共函数

### 🟢 建议
- 补充单元测试覆盖登录失败场景
```

## 三种审查方式对比

| 方式 | 触发 | 结果位置 | 适用 |
|------|------|----------|------|
| 网页原生 Copilot | 手动请求 | PR 行内评论 | 按需审查、深入提问 |
| Actions 自动审查 | 每个 PR 自动 | PR 评论区总结 | 持续把关、默认开启 |
| 人类 Code Review | 手动 | PR 行内评论 | 关键决策、架构评审 |

## 审查重点（AI 擅长什么）

| 擅长 | 示例 |
|------|------|
| 安全漏洞 | SQL 注入、XSS、密钥泄露、明文密码 |
| 空指针/未处理错误 | 缺少判空、未捕获异常 |
| 性能问题 | N+1 查询、循环内 IO |
| 代码规范 | 命名、格式、最佳实践 |
| 依赖风险 | 引入过时/有漏洞的依赖 |

## 最佳实践

1. **AI + 人类结合**：AI 先扫一遍，人再重点看架构和业务逻辑。
2. **给足上下文**：PR 描述写清楚背景，AI 审查更准。
3. **把它当建议**：AI 可能误报，逐条判断再处理。
4. **配规则集**：结合 [Rulesets](W5-github-rulesets.md) 要求审查通过才能合并。
5. **控制范围**：只对关键仓库开启自动审查，避免噪音。
6. **结合安全扫描**：Copilot 审查 + CodeQL/Dependabot（见 [GitHub 安全最佳实践](O-security-best-practices.md)）双重保险。

## 局限性

- **看不到运行时**：只基于静态代码，无法发现运行时/并发问题。
- **可能误报**：对复杂业务逻辑的判断不如人准确。
- **上下文有限**：超大型 PR 可能审不全面。
- **付费功能**：部分能力需付费计划。

## 相关资源

- [GitHub Copilot 介绍 →](H-github-copilot.md)
- [GitHub Copilot 完全指南 →](X1-github-copilot-complete-guide.md)
- [Code Review 代码审查 →](18-code-review.md)
- [GitHub 安全最佳实践 →](O-security-best-practices.md)

---

<!-- side-nav -->
**上一篇**：[GitHub MCP：让 AI 直接操作你的仓库](X15-mcp-github.md) · **下一篇**：[GitHub 开源项目管理完全指南](Y1-open-source-project-management.md) · [返回主线目录](../README.md)

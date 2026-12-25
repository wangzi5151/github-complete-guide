# GitHub Copilot 介绍

> **层次**：工具参考（查阅） · 不属于 00–29 主线，按需查阅
>
> **怎么读**：这一篇是查阅型内容，遇到问题按标题定位，不必从头读到尾。

> GitHub Copilot 已经从"代码补全工具"进化为 **AI 编程代理（AI coding agent）**：补全、对话、多文件修改、自动修 bug、跑命令——几乎覆盖整个开发流程。本篇给你一个全景认识。

## 什么是 GitHub Copilot？

GitHub Copilot 是 GitHub 推出的 AI 编程助手，基于大语言模型，深度集成在编辑器、命令行和 GitHub 网页中，帮你在开发的每一步提速：

```
提出 Issue → 分析需求 → 编写代码 → 生成测试 → 修复漏洞 → 代码审查 → 合并 PR
    └────────────── Copilot 全程参与 ──────────────┘
```

## 核心能力

| 能力 | 说明 |
|------|------|
| **代码补全** | 边打字边给出行内建议，`Tab` 接受 |
| **Copilot Chat** | 编辑器内对话：解释代码、写函数、答技术问题 |
| **Coding Agent（代理模式）** | 给出任务后，自动读代码、改多个文件、跑测试，多轮迭代直到完成 |
| **Copilot CLI** | 在终端里用自然语言生成命令、排查报错 |
| **Copilot Autofix** | 发现安全漏洞后自动生成修复补丁 |
| **PR 审查 / 摘要** | 自动总结 PR 改动、提审查意见 |
| **多模型支持** | 可选 GPT、Claude、Gemini 等模型 |
| **多语言 / 多 IDE** | 数十种语言；VS Code、JetBrains、Visual Studio、Neovim 等 |

## 安装和使用

### VS Code

1. 安装 **GitHub Copilot** 扩展
2. 安装 **GitHub Copilot Chat** 扩展（新版已合并）
3. 用 GitHub 账号登录
4. 开始编码，Copilot 会自动提供建议

> JetBrains、Visual Studio、Xcode、Neovim 等 IDE 也有官方插件，见 [Copilot 文档](https://docs.github.com/copilot)。

### 基础使用

```javascript
// 输入注释，Copilot 会生成代码
// 计算两个数的和
function add(a, b) {
    // Copilot 会自动补全
}

// 输入函数名，Copilot 会生成实现
function fibonacci(n) {
    // Copilot 会自动生成斐波那契数列实现
}
```

### 接受建议

| 操作 | 快捷键 |
|------|--------|
| 接受建议 | `Tab` |
| 拒绝建议 | `Esc` |
| 查看下一个建议 | `Alt+]` 或 `Option+]` |
| 查看上一个建议 | `Alt+[` 或 `Option+[` |
| 打开行内 Chat | `Ctrl+I` 或 `Cmd+I` |

## Copilot Chat

### 常用指令

```
帮我写一个函数，计算数组的平均值
解释这段代码的作用
为这个函数写单元测试
优化这段代码的性能
找出这段代码的 bug
/explain   解释选中代码
/fix       修复选中代码
/tests     为选中代码生成测试
```

### 常用场景

| 场景 | 示例 |
|------|------|
| 代码生成 | "写一个 REST API 处理函数" |
| 代码解释 | "解释这个正则表达式" |
| 调试 | "这个函数为什么报错" |
| 重构 | "重构这段代码，提高可读性" |
| 测试 | "为这个类写单元测试" |

## Coding Agent（代理模式）

这是 Copilot 当前最重要的形态：给它一个任务，它会自己读代码、改多个文件、运行命令，遇到错误自己修，直到完成。

**VS Code 中启用：** Chat 面板里把模式从 "Ask" 切到 "Agent"。

```
你：给这个项目加上用户登录功能，包括数据库表和 API 接口

Agent 会：
1. 阅读项目结构
2. 制定计划
3. 逐文件实现
4. 跑测试，修报错
5. 汇报结果
```

> 深入内容见 [GitHub Copilot 完全指南](X1-github-copilot-complete-guide.md) 和 [Copilot Workspace 与 AI Agent](X14-github-copilot-workspace-agents.md)。

## Copilot CLI

在终端直接对话：

```bash
# 用 gh 调用（GitHub CLI）
gh copilot suggest "如何递归查找大于 100MB 的文件"

# 独立 Copilot CLI
copilot "解释这个报错：Error: Cannot find module 'express'"
```

安装：`brew install copilot`（macOS）或 `npm install -g @github/copilot`。

## 使用技巧

### 1. 写好注释

```python
# 好的注释，Copilot 能更好地理解你的意图
def calculate_bmi(weight, height):
    """计算 BMI 指数，weight 单位 kg，height 单位 m"""
    # Copilot 会生成正确的实现

# 模糊的注释
def calc(x, y):
    # Copilot 可能无法理解你的意图
```

### 2. 使用有意义的函数名

```javascript
function formatDateToYYYYMMDD(date) {
    // Copilot 会生成日期格式化代码
}

function fmt(d) {   // ❌ 难以猜测意图
}
```

### 3. 提供上下文

```typescript
interface User {
    id: number;
    name: string;
    email: string;
}

// Copilot 会生成符合 User 接口的函数
function createUser(name: string, email: string): User {
    // ...
}
```

### 4. 用 Custom Instructions 定制风格

在仓库根目录创建 `.github/copilot-instructions.md`，全局约束 Copilot 的输出：

```markdown
- 使用 TypeScript 严格模式，不用 any
- 单元测试用 vitest
- 注释和提交信息用中文
```

## 定价（以官方为准，可能调整）

| 计划 | 价格 | 说明 |
|------|------|------|
| **Copilot Free** | 免费 | 每月有限的补全和 Chat/Agent 次数 |
| **Copilot Pro** | $10/月 | 个人，无限补全 + 完整功能 |
| **Copilot Pro+** | $39/月 | 个人，额外含高级模型与更多额度 |
| **Copilot Business** | $19/月/用户 | 团队，含组织级管理 |
| **Copilot Enterprise** | $39/月/用户 | 企业，含知识库、自定义模型等 |

> 学生、教师和开源维护者可**免费**使用 Copilot Pro，见 [GitHub Education](https://education.github.com/)。最新价格以 [官方定价页](https://github.com/features/copilot/plans) 为准。

## 隐私和安全

- 付费版（Pro/Business/Enterprise）：你的代码**不会**被用于训练模型。
- 企业版可关闭代码片段分享，并有审计日志。
- 机密信息（API Key 等）仍应遵循安全规范，别硬编码在代码里。

## 局限性

1. **不是完美的**：建议可能不正确，必须人工审查。
2. **安全风险**：可能生成有漏洞的代码，结合代码扫描使用。
3. **版权问题**：生成代码可能涉及许可证风险，商业使用注意合规。
4. **依赖上下文**：复杂业务逻辑需要更多引导。

## 最佳实践

1. **始终审查代码**：把 Copilot 当副驾驶，方向盘在自己手里。
2. **理解代码**：确保理解生成的每一行。
3. **测试代码**：生成的代码同样要过 CI 测试。
4. **用安全扫描兜底**：Copilot Autofix + CodeQL 双保险。
5. **保持学习**：Copilot 是加速器，不是替代品。

## 相关资源

- [GitHub Copilot 官网](https://github.com/features/copilot)
- [Copilot 文档](https://docs.github.com/copilot)
- [GitHub Copilot 完全指南 →](X1-github-copilot-complete-guide.md)
- [Copilot 进阶功能 →](W7-copilot-advanced.md)
- [Copilot Workspace 与 AI Agent →](X14-github-copilot-workspace-agents.md)

---

<!-- side-nav -->
**上一篇**：[Git 可视化指南（图解）](G-visual-guide.md) · **下一篇**：[GitHub Discussions 介绍](I-github-discussions.md) · [返回主线目录](../README.md)

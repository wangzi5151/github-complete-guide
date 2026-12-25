# 练习 39：完成 RepoPulse 开源毕业项目

> **对应章节**：[开源项目毕业设计：从零发布一个可维护的 RepoPulse](../docs/Y2-open-source-capstone.md) · **建议时机**：读完这一章再做

> 这是整套教程的收官练习。你要独立完成一个可安装、可测试、可发布、可维护的小型开源项目，并用 Issue、PR、CI 和 Release 留下完整证据。推荐先阅读 [开源项目毕业设计：从零发布一个可维护的 RepoPulse](../docs/Y2-open-source-capstone.md)，再开始动手。

## 目标

完成一个名为 **RepoPulse** 的 Python 命令行工具。它检查指定目录是否包含开源项目的基础文件，计算 0 到 100 分，并输出文本或 JSON 报告。

完成后，你应该能够独立回答：

- 如何把模糊想法收敛成可交付的版本范围？
- 如何用测试定义正确行为？
- 如何让 CI 成为真实合并门槛？
- 如何发布一个陌生人能安装和验证的版本？
- 如何让贡献者知道从哪里开始？

## 适合人群与时间

| 项目 | 建议 |
|------|------|
| 前置知识 | 完成 Level 1 至 Level 5；会 Git 分支、PR、Actions 基础 |
| 推荐时间 | 6 至 10 小时，可拆成 7 天 |
| 难度 | 中级 |
| 是否需要服务器 | 不需要 |
| 是否需要付费账号 | 不需要；公开仓库可使用 GitHub 免费能力 |

## 最终交付物

- [ ] 公开仓库 `repo-pulse`，默认分支 `main`
- [ ] Python 包可通过 `pip install -e .` 安装
- [ ] 命令 `repo-pulse . --min-score 80` 可运行
- [ ] 至少 8 个测试，覆盖空仓库、完整仓库、非法路径和退出码
- [ ] CI 在 Python 3.10、3.11、3.12 上通过
- [ ] 至少 5 个 Issue，至少 3 个通过 PR 合并的变更
- [ ] `main` 已配置规则，禁止直接推送并要求 CI 通过
- [ ] README、LICENSE、CONTRIBUTING、CODE_OF_CONDUCT、SECURITY、CHANGELOG
- [ ] Issue 模板与 PR 模板
- [ ] CodeQL 或等效安全扫描已启用
- [ ] `v1.0.0` Release，包含 wheel/sdist 与 `SHA256SUMS.txt`
- [ ] 一次陌生人测试记录和一份公开复盘

---

## 第 0 步：准备环境

确认工具可用：

```bash
git --version
python --version
gh --version
gh auth status
```

要求 Python 3.10 或更高版本。若 `gh auth status` 未登录，先执行 `gh auth login`，选择 GitHub.com 与 HTTPS。

建立工作目录：

```bash
mkdir -p ~/projects
cd ~/projects
```

不要直接在教程仓库里完成练习。毕业项目应该是独立仓库。

---

## 第 1 步：写范围说明并创建仓库

先在纸上或临时文件中回答：

```text
目标用户：
核心痛点：
成功标准：
v1.0 必须有的三个功能：
v1.0 明确不做的三个功能：
```

验收要求：三句话必须具体到可以判断真假。例如“帮助开发者”不合格，“让用户在安装后一条命令得到 0-100 分报告”合格。

创建仓库：

```bash
mkdir repo-pulse
cd repo-pulse
git init -b main

# 先创建 README，避免空仓库无法提交
printf '# RepoPulse\n\nA tiny repository health checker.\n' > README.md
git add README.md
git commit -m "docs: initialize repository"

gh repo create repo-pulse --public --source=. --remote=origin --push
```

打开仓库 **Settings → Rules → Rulesets**，为 `main` 添加规则：

1. 禁止删除
2. 禁止强制推送
3. 要求 Pull Request
4. 要求状态检查通过（先记下名称，添加 CI 后再勾选）

创建至少 5 个 Issue，例如：

- `feat: implement repository checks`
- `feat: add JSON output`
- `test: cover empty and complete repositories`
- `docs: write installation and usage`
- `ci: add multi-version test workflow`
- `security: enable CodeQL and Dependabot`

每个 Issue 都要写“背景、期望结果、完成标准”。完成后把 Issue 关联到 PR，而不是手动关闭。

---

## 第 2 步：实现最小可用版本

按下面的结构创建文件：

```text
repo-pulse/
├── repo_pulse/
│   ├── __init__.py
│   ├── __main__.py
│   ├── checks.py
│   └── cli.py
├── tests/
│   └── test_checks.py
├── pyproject.toml
└── README.md
```

实现要求：

1. 检查项及权重固定，总分正好 100
2. `evaluate(root)` 接收 `Path`，返回包含 `score` 和 `checks` 的字典
3. 传入文件路径或不存在的目录时抛出 `ValueError`
4. CLI 支持位置参数 `path`、`--min-score`、`--json`
5. 分数低于阈值时退出码为 1，否则为 0

参考实现见 [毕业设计教程第 2 天](../docs/Y2-open-source-capstone.md#第-2-天实现最小可用版本)。不要只复制，至少做一处自己的改进，例如：

- 增加 `--quiet` 参数
- 让权重从常量改为可读的映射
- 为每个检查项增加修复建议
- 支持 `pyproject.toml` 不存在时给出不同提示

完成后运行：

```bash
python -m pip install -e .
repo-pulse . --min-score 40
repo-pulse . --json
```

验收要求：命令能运行，JSON 能被 `python -m json.tool` 正常解析。

---

## 第 3 步：写测试并通过 PR 合并

至少覆盖以下场景：

| 场景 | 预期 |
|------|------|
| 空目录 | 0 分，检查项数量正确 |
| 完整目录 | 100 分，全部通过 |
| 传入文件路径 | 抛出 `ValueError` |
| 缺少一个文件 | 只扣对应权重 |
| `--min-score` 高于得分 | CLI 返回 1 |
| `--min-score` 低于得分 | CLI 返回 0 |
| `--json` | 输出可解析 JSON，字段稳定 |
| 目录名大小写不同 | 行为符合你的文档说明 |

先创建一个功能分支：

```bash
git switch -c feat/repo-checks
```

完成代码和测试后：

```bash
python -m unittest discover -s tests -v
git add .
git commit -m "feat: add repository health checks"
git push -u origin feat/repo-checks
gh pr create --fill
```

在 PR 中写清：改了什么、如何验证、风险与取舍、关闭哪些 Issue。等待 CI 通过后合并，不要直接推 `main`。

重复至少三次“小分支 → PR → CI → 合并”的循环。可以分别完成检查逻辑、JSON 输出、退出码。

---

## 第 4 步：建立 CI 与安全基线

添加 `.github/workflows/ci.yml`，要求：

- 触发条件：push 到 `main` 与所有 PR
- 权限：`contents: read`
- 矩阵：Python 3.10、3.11、3.12
- 步骤：安装、运行测试、运行 `repo-pulse . --min-score 40`（最终文档补齐后提高到 80）
- 并发控制：同一分支新提交取消旧运行

添加 `.github/workflows/codeql.yml` 或启用 CodeQL 默认设置。

添加 `.github/dependabot.yml`，至少管理 `github-actions` 与 `pip`。

验收要求：

- 故意提交一个失败测试，确认 PR 被阻止
- 修复后确认 CI 变绿
- 在 Security 页面能看到 CodeQL 或 Dependabot 状态
- 检查工作流日志，确认没有使用 `write-all`

---

## 第 5 步：补齐文档和社区入口

创建以下文件，内容必须与真实行为一致：

| 文件 | 必须回答的问题 |
|------|----------------|
| `README.md` | 是什么、怎么装、怎么用、如何贡献、许可证 |
| `CONTRIBUTING.md` | 环境要求、开发命令、测试命令、PR 规范 |
| `CODE_OF_CONDUCT.md` | 社区期望、不可接受行为、举报渠道 |
| `SECURITY.md` | 支持版本、漏洞报告方式、响应预期 |
| `CHANGELOG.md` | v0.1.0 与 v1.0.0 的变更 |
| `LICENSE` | 使用什么许可证 |

添加：

- `.github/ISSUE_TEMPLATE/bug_report.yml`
- `.github/ISSUE_TEMPLATE/feature_request.yml`
- `.github/PULL_REQUEST_TEMPLATE.md`

创建 3 个 `good first issue`，每个都包含背景、涉及文件、验证命令和完成标准。

README 必须包含一条真实可执行的安装命令。发布前在干净目录中按 README 操作一遍，记录卡点。

---

## 第 6 步：发布 v1.0.0

更新版本号与 CHANGELOG，合并最后一个 PR：

```bash
git switch main
git pull --ff-only
git tag -a v1.0.0 -m "RepoPulse v1.0.0"
git push origin v1.0.0
```

Release 工作流应构建 wheel 与 sdist，并生成 `SHA256SUMS.txt`。如果使用手动发布，也必须上传这些文件。

下载后验证校验和：

```bash
sha256sum --check SHA256SUMS.txt
```

在干净虚拟环境中安装并运行：

```bash
python -m venv /tmp/repopulse-acceptance
source /tmp/repopulse-acceptance/bin/activate
pip install /path/to/repo_pulse-1.0.0-py3-none-any.whl
repo-pulse --help
repo-pulse /path/to/repo-pulse --min-score 80
```

验收要求：安装不依赖当前工作目录，不依赖未记录的环境变量，不依赖你本机已有的包。

---

## 第 7 步：陌生人测试与复盘

找一位不了解项目的人，只提供仓库链接，不给口头提示，请他完成：

1. 找到安装方式
2. 运行一次
3. 解释分数含义
4. 找到提交 Issue 的入口

记录每一步是否成功、在哪里停顿、你做了哪些修改。

最后写一份 `RETROSPECTIVE.md` 或 Discussion，包含：

- 原计划与实际结果
- 做对了什么
- 做得不好什么
- 一个被砍掉的功能及原因
- 下一步三个优先事项
- 你希望得到的反馈

---

## 验收评分表

| 维度 | 分值 | 通过标准 |
|------|:----:|----------|
| 可安装性 | 15 | 干净环境按 README 安装成功 |
| 功能正确性 | 15 | 检查、计分、JSON、退出码符合说明 |
| 测试 | 15 | 至少 8 个测试，覆盖异常路径 |
| CI | 15 | 多版本矩阵通过，PR 被真实阻止过 |
| 协作流程 | 10 | 至少 3 个 PR，Issue 正确关联 |
| 文档 | 10 | 社区文件完整且与行为一致 |
| 发布 | 10 | v1.0.0 含产物与校验和，消费者验证通过 |
| 安全 | 5 | 最小权限、扫描、Dependabot |
| 复盘 | 5 | 有证据、有取舍、有下一步 |

总分 100。低于 60 不建议称为“完成”；60 至 79 为合格；80 至 89 为良好；90 及以上为优秀。

---

## 提交与展示模板

在 Issue、Discussion 或社交媒体展示时，可以使用：

```markdown
## RepoPulse v1.0.0

一句话：检查开源仓库健康度并输出可执行建议的 CLI。

- 仓库：https://github.com/OWNER/repo-pulse
- 发布：https://github.com/OWNER/repo-pulse/releases/tag/v1.0.0
- 安装：pip install ...
- 测试：8 个自动化测试，Python 3.10-3.12 CI 通过
- 安全：CodeQL + Dependabot + 最小权限工作流
- 收获：学会先把范围收敛，再用测试和 CI 保护变更
- 下一步：支持配置文件与远程仓库检查
```

不要只贴 Star 数。展示问题、取舍、验证证据和下一步，比展示结果更有说服力。

---

## 复盘问题

1. 哪一项功能最容易被砍掉？为什么它没有进入 v1.0？
2. 哪个测试最早发现了真实问题？
3. 如果 CI 永远无法联网，你会如何保证本地质量？
4. 你为什么选择当前许可证？
5. 一个新贡献者最可能卡在哪一步？你如何降低门槛？
6. 下一次发布前，你必须修改哪一项流程？

---

## 常见问题

**Q：没有第二个人审查，PR 还有意义吗？**

有。PR 强制你留下变更说明、查看完整 diff、等待 CI，并形成可追溯记录。你可以使用“自我审查清单”代替人工批准。

**Q：必须使用 Python 吗？**

不必。任何语言都可以，但必须满足可安装、可测试、可自动构建和可发布。若换语言，请同步调整 CI 与发布产物。

**Q：Release 工作流一直失败怎么办？**

先在本地运行构建命令，确认产物名称与路径；再检查 `permissions` 是否为 `contents: write`，标签是否与 `v*.*.*` 匹配。不要把令牌写进脚本。

**Q：可以让 AI 帮我写吗？**

可以辅助，但你必须能解释每一行代码、每个权限和每条命令。无法解释的部分不要合并，更不要发布。

---

## 下一步

- 回到教程：[开源项目毕业设计](../docs/Y2-open-source-capstone.md)
- 查看学习路线：[GitHub 新手学习路线](../BEGINNER.md)
- 深入维护：[GitHub 开源项目管理完全指南](../docs/Y1-open-source-project-management.md)
- 强化安全：[供应链安全（SLSA/SBOM）](../docs/W13-supply-chain-security.md)

---

<!-- ex-nav -->
**上一个练习**：[练习 38：用 GitHub Actions 自动生成版本发布](exercise-38-release-automation.md)

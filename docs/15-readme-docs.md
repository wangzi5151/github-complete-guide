# README 与文档：让别人 30 秒看懂 `my-site`

> **层次**：核心主线（必读） · 第 15 章 / 30 · 项目：`my-site`
>
> **这一章解决**：写出能被人看懂的 README，知道什么时候该把内容搬进 `docs/`。
>
> **接着上一章**：仓库已经在 GitHub 上了。别人点进来第一眼看到的就是 README，空白页留不住人。
>
> **上一篇**：[把 `my-site` 推到 GitHub：远端仓库第一次握手](14-create-repo.md)

现在打开 `https://github.com/你的用户名/my-site`，仓库底下会自动显示 `README.md` 的内容。如果没有这个文件，GitHub 会提示你添加一个。先给 `my-site` 写一份最小但完整的说明：

```markdown
# my-site

一个用纯 HTML/CSS 写的个人主页，用来练习 Git 和 GitHub 的完整协作流程。

## 现在有什么

- 首页 `index.html`：标题、简介、深色模式开关
- 样式 `style.css`：基础排版和深色模式
- 页脚版权信息

## 本地预览

直接双击 `index.html`，或者起一个本地服务器：

```bash
python3 -m http.server 8000
# 打开 http://localhost:8000
```

## 目录结构

```text
my-site/
├── index.html
├── style.css
├── .gitignore
└── README.md
```

## 路线图

- [x] 基础页面
- [x] 深色模式
- [ ] 关于我区块
- [ ] 部署到 GitHub Pages
- [ ] v1.0.0 发布

## 许可证

MIT
```

保存后提交：

```bash
git add README.md
git commit -m "docs: 添加项目 README"
git push
```

## README 的写法：先回答四个问题

README 不是项目历史，也不是论文。读者通常只给 30 秒，他要快速知道：

1. **这是什么**：开头两句话，不要“本项目是一个基于……的综合解决方案”。
2. **怎么跑起来**：具体命令，能从零复制粘贴成功。写明依赖版本（比如 Node 22、Python 3.11）。
3. **现在能做什么 / 不能做什么**：小项目直接列功能；大项目给截图或 GIF。
4. **去哪里看更多**：文档目录、贡献指南、许可证、Issue 入口。

一个常见坏例子：

```markdown
# 项目
本项目是一个优秀的、现代化的、高性能的解决方案，致力于为用户提供全方位的服务。
```

读完不知道它是什么语言、怎么启动、能干什么。好例子就是把“本地预览”那两行命令放在前 20 行里，读者复制就能跑。

几个细节：

- **徽章别贴太多**。构建状态、许可证、版本三个够了；十几行花花绿绿的 badge 会把正文挤到屏幕外。
- **截图放 `docs/images/`**，用相对路径引用，比如 `![首页](docs/images/home.png)`。不要把图片放桌面再写绝对路径。
- **代码块标语言**。`bash`、`html`、`css`、`json`，高亮之后更易读。
- **链接区分大小写**。GitHub 跑在 Linux 上，`Images/Home.png` 和 `images/home.png` 是两个文件；本地 Windows/macOS 不区分，推上去才发现 404。
- **别把 README 写成变更日志**。版本历史放 Releases 或 `CHANGELOG.md`。

## 什么时候拆到 `docs/`

项目还小时，一个 README 就够。出现下面情况再把内容搬进 `docs/`：

- 安装步骤超过一屏，或者有多个平台的差异；
- 需要解释架构、数据模型、部署流程；
- 给贡献者看的规范越来越长。

常见结构：

```text
my-site/
├── README.md          # 30 秒看懂，链接到详细文档
├── CONTRIBUTING.md    # 怎么提 Issue、怎么开 PR、本地怎么跑测试
├── LICENSE            # 许可证原文
├── CHANGELOG.md       # 版本变更（可选）
└── docs/
    ├── architecture.md
    ├── deployment.md
    └── images/
        └── home.png
```

README 里用相对链接指向它们：`[部署说明](docs/deployment.md)`。第 20 章做 Pages 时，还可以把 `docs/` 目录直接作为站点来源，但注意别把内部笔记一起发出去。

## 许可证：不写等于保留所有权利

GitHub 上很多仓库没写 LICENSE。没有许可证，默认是“保留所有权利”，别人不能合法复制、修改、分发你的代码，哪怕它公开可见。想让别人用，选一个：

- **MIT**：最宽松，保留版权声明即可，小项目常用。
- **Apache-2.0**：宽松，额外包含专利授权条款。
- **GPL-3.0**：衍生作品也要开源，商业集成限制多。

在 GitHub 仓库页面点 **Add file → Create new file**，文件名填 `LICENSE`，页面会出现 “Choose a license template” 按钮，选 MIT 会自动生成。提交信息写 `docs: add MIT license`。许可证选择不是法律意见，公司项目问法务。

## 提交并检查渲染

推上去后，刷新仓库首页，确认：

- README 正常渲染，代码块没有串行；
- 其中的相对链接点开能到对应文件；
- 图片能加载（如果已经有截图）。

GitHub 的 Markdown 渲染对 HTML 支持有限，不要指望复杂的 `<div>` 布局；表格、列表、代码块、引用够用了。README 里的示例命令最好自己复制到干净目录跑一遍，别写“理论上能跑”。

## 新手最容易翻车的地方

- **README 只有标题**：仓库看起来像半成品，别人不知道从哪开始。
- **命令写错或漏依赖**：读者复制就报错，第一印象直接归零。
- **截图用绝对路径或本地文件**：GitHub 上显示裂图。
- **链接大小写不一致**：本地能开，GitHub 404。
- **把密钥、内网地址写进 README**：公开仓库等于公开给所有人。
- **README 和实际功能不一致**：功能删了，文档还写着；改代码时顺手改 README。

## 文档目录和 Pages 的关系

第 20 章可以用 `docs/` 作为 Pages 发布目录。如果你把 `docs/` 当作“公开文档站”，就不要再把内部笔记、草稿、客户信息放进去；如果 `docs/` 是“仓库内部文档”，Pages 的 Source 就选根目录或单独建 `site/` 目录。最稳的结构是：

```text
my-site/
├── index.html          # Pages 首页
├── docs/               # 仓库文档（不发布）
└── site/               # 可选的站点源码
```

README 里的徽章别贪多。构建状态、许可证、最新 Release 三个够了，剩下的信息放在正文。图片记得压缩：首页截图 PNG 往往 1–2 MB，转成 WebP 通常能降到 200 KB 以下，加载速度差很多。截图里的个人信息、浏览器书签、内部地址要打码。

## 两个常见问题

**README 里的命令要不要写版本号？** 要，尤其是 Node、Python 和 GitHub Actions 的版本。写 `node 22` 比“装最新版”可复现；写 `actions/checkout@v7` 比 `@main` 稳定。

**文档放在 `docs/` 还是 Wiki？** 代码相关的文档放仓库里，跟代码一起版本化、一起 review；Wiki 适合不需要随代码版本走的长期笔记。Pages 站点可以复用 `docs/`，但要确认没有内部内容。

## 记住这两件事

1. README 先回答“是什么、怎么跑、现在有什么、去哪看更多”，命令必须能复制运行。
2. 公开仓库最好有 LICENSE；没有许可证默认保留所有权利。

## 下一章

[第 16 章：用 Issue 记录问题，而不是在群里喊一嗓子 →](16-issues.md)

**配套练习**：[练习 1：创建你的第一个仓库](../exercises/exercise-1-create-repo.md)（练习里可以顺手给仓库补 README；第 16 章会用到 Issue。）

# 第一个提交：把 `my-site` 存档，而不是扔进网盘

> **层次**：核心主线（必读） · 第 08 章 / 30 · 项目：`my-site`
>
> **这一章解决**：学会 `git add` 和 `git commit`，写出别人看得懂的提交说明，并知道哪些东西永远不该提交。
>
> **接着上一章**：`my-site` 里已经有了一个未跟踪的 `index.html`。这一章把它变成历史里的第一个提交。
>
> **上一篇**：[建仓库：从空文件夹到 `my-site` 的第一天](07-init-clone.md)

现在仓库的状态是：

```bash
cd ~/code/my-site
git status --short
# ?? index.html
```

`??` 表示未跟踪。Git 不会自动把新文件收进历史，你要明确告诉它：这次提交包含什么。这就是暂存区的作用。

## 先 add，再 commit

```bash
git add index.html
git status --short
# A  index.html
```

`A` 在左边第一列，表示「已暂存的新文件」。现在提交：

```bash
git commit -m "chore: 初始化个人主页"
```

输出类似：

```
[main (root-commit) 3f2a1bc] chore: 初始化个人主页
 1 file changed, 14 insertions(+)
 create mode 100644 index.html
```

`root-commit` 说明这是第一个提交，`3f2a1bc` 是提交哈希的前七位（你的会不一样）。再看一眼：

```bash
git log --oneline
# 3f2a1bc chore: 初始化个人主页
```

如果忘了 `git add` 直接 `git commit`，你会看到 `no changes added to commit`；如果改了已跟踪的文件但没 add，会看到 `Changes not staged for commit`。别慌，这两个提示都在说同一件事：**提交的是暂存区，不是工作区**。

## 两种状态码，看懂 `git status -s`

`git status --short` 每行两个字符，左边是暂存区的状态，右边是工作区的状态：

| 输出 | 含义 |
|---|---|
| `?? file` | 未跟踪的新文件 |
| `A  file` | 新文件已暂存 |
| ` M file` | 已跟踪文件在工作区被修改，尚未暂存 |
| `M  file` | 修改已暂存 |
| `MM file` | 暂存了一版，之后又改了工作区 |
| `D  file` | 删除操作已暂存 |

看到 `MM` 不用重来：再 `git add file` 一次，把最新内容放进暂存区；或者 `git restore --staged file` 撤回暂存，重新挑。

## 该提交什么，不该提交什么

接着给站点加一个样式文件，演示第二次提交：

```bash
cat > style.css <<'EOF'
body {
  max-width: 720px;
  margin: 2rem auto;
  padding: 0 1.25rem;
  font-family: system-ui, sans-serif;
  line-height: 1.7;
}
EOF
git add style.css
git commit -m "style: 添加基础排版样式"
```

同时建一个 `.gitignore`，把操作系统垃圾和本地环境挡在外面：

```gitignore
# macOS
.DS_Store

# 编辑器
.vscode/
.idea/

# 依赖和构建产物
node_modules/
dist/

# 本地环境变量与密钥
.env
.env.local
*.pem
```

`.gitignore` 自己也要提交：

```bash
git add .gitignore
git commit -m "chore: 忽略系统文件和本地环境文件"
```

几条经验：

- **密钥和 token 永远不进仓库**。`.env`、`*.pem`、`id_rsa`、云厂商凭证，一旦提交，就算后面删了，历史里还在。删掉要用 `git filter-repo` 重写历史，还得立刻吊销密钥。
- **依赖目录不进仓库**。`node_modules/`、`vendor/`、`target/` 动辄几百 MB，应该靠锁文件（`package-lock.json` 等）重建。
- **大文件不进普通 Git**。超过 100 MB 会被 GitHub 拒绝，第 27 章用 Git LFS 处理。
- **被 `.gitignore` 的文件不会自动取消跟踪**。如果已经 `git add` 过，要先 `git rm --cached 文件名`，再提交。

检查某个文件为什么被忽略：

```bash
git check-ignore -v .DS_Store
# .gitignore:2:.DS_Store   .DS_Store
```

## 提交说明：写给三个月后的自己看

提交说明不是给机器看的，是给未来的你和同事看的。一个简单的格式：

```
<类型>: <做了什么>

<可选正文：为什么这么做，和之前有什么不同>
```

常用类型：`feat` 新功能、`fix` 修 Bug、`docs` 文档、`style` 样式或格式（不影响逻辑）、`refactor` 重构、`test` 测试、`chore` 杂事。中文项目里中英文冒号都有人用，关键是团队统一。第 24 章会展开 Conventional Commits 和工作流的关系。

对比一下：

| 写法 | 三个月后能不能看懂 |
|---|---|
| `update` | 不能，更新了什么？ |
| `修改` | 不能，改了哪里？ |
| `fix` | 勉强，修了哪个问题？ |
| `fix: 移动端导航遮挡正文` | 能，而且能直接搜 |
| `feat: 首页增加深色模式开关` | 能，还知道是哪个功能 |

标题尽量控制在 50 个字符左右，不要在标题里写“以及顺便改了 README、升级了依赖、修了三个 Bug”。真的有多件事，拆成多次提交。一次提交只做一件事，以后 `git revert` 和 `git bisect` 才精准。

需要写正文时，不加 `-m` 直接 `git commit`，会打开第 05 章配置的编辑器。第一行写标题，空一行，再写正文：

```
fix: 防止移动端导航遮挡正文

在 375px 宽度下，固定导航高度为 64px，但正文没有留出对应
的上边距。给 .content 增加 padding-top，并补充一条媒体查询。
```

## 部分暂存：一个文件里有两件事

如果 `style.css` 里既改了正文间距，又加了深色模式，而你只想先提交间距，可以用：

```bash
git add -p style.css
```

Git 会逐块问你 `Stage this hunk [y,n,q,a,d,e,?]?`。按 `y` 暂存这一块，`n` 跳过，`q` 退出。嫌麻烦也可以先全部 `git add`，再用 `git restore --staged` 撤回，重新挑文件。新手不必一上来就追求完美拆分，先把“一个提交一件事”的习惯养起来更重要。

## 提交之后检查

```bash
git status
# On branch main
# nothing to commit, working tree clean

git log --oneline
# 9c1d2e3 chore: 忽略系统文件和本地环境文件
# 7b2c4d5 style: 添加基础排版样式
# 3f2a1bc chore: 初始化个人主页
```

如果 `git status` 不是 clean，说明还有未提交的改动，或者 `.gitignore` 没覆盖到临时文件。不要带着一堆脏文件去做分支切换，后面会解释为什么。

## 新手最容易翻车的地方

- **`git add .` 不看内容**：把 `node_modules`、`.env`、大压缩包一起提交。养成先 `git status --short` 再 add 的习惯，或者用 `git add -p`。
- **提交信息写 “update” / “修改”**：过两周自己都不知道改了什么，代码审查也没法看。
- **一个提交塞十件事**：出问题时无法单独回滚，review 也没法看。拆小。
- **提交了密钥后只删文件**：历史里仍有，必须吊销并重写历史。
- **`git commit -am` 以为包含新文件**：`-a` 只处理已跟踪文件，新文件仍要 `git add`。
- **在错误的目录提交**：`git rev-parse --show-toplevel` 确认仓库根目录。

## 提交前最后看一眼

养成一个固定动作：

```bash
git diff --staged
git status --short
```

第一条确认“将要提交的内容”真的是你想要的，第二条确认没有漏掉新文件或误带临时文件。`git diff --staged --stat` 只看文件列表和行数，适合提交很大的改动前快速扫一眼。

如果发现提交里夹了一个调试用的 `console.log`，而提交还没推送，可以改完再 `git commit --amend --no-edit`；如果已经推送，别 amend，补一个 `fix:` 提交更安全（第 13 章解释原因）。提交粒度宁小勿大，但不要为了拆而拆到每个文件一个提交——同一个功能拆成“加 HTML”“加样式”“加脚本”三个提交，比一个混乱的大提交好，但也别把一行注释单独提交。

## 记住这两件事

1. 提交只包含暂存区内容；`git add` 是在挑选这次要存档的改动。
2. 提交说明写清“做了什么、为什么”，一次提交只做一件事，密钥和大文件绝不进仓库。

## 下一章

[第 09 章：看历史、比差异，定位是哪次提交改坏了 →](09-log-diff.md)

**配套练习**：[练习 1：创建你的第一个仓库](../exercises/exercise-1-create-repo.md)（练习里的提交步骤可以在本地先练，推送留到第 14 章。）

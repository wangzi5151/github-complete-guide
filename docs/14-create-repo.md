# 把 `my-site` 推到 GitHub：远端仓库第一次握手

> **层次**：核心主线（必读） · 第 14 章 / 30 · 项目：`my-site`
>
> **这一章解决**：在 GitHub 上创建远程仓库，连上本地 `my-site`，完成第一次 push。
>
> **接着上一章**：本地仓库已经有了提交历史。现在给它一个云端地址，后面 Issue、PR、Actions 才能发生在这仓库上。
>
> **上一篇**：[后悔药：改错文件、提交过头、误删分支怎么办](13-undo.md)

## 在网页上新建空仓库

打开 GitHub，点右上角 **+ → New repository**。填的时候注意三个容易踩的选项：

- **Repository name**：`my-site`。名称要和本地目录一致，省得自己混。
- **Visibility**：学习阶段选 **Public**，免费且后面开 Pages、Actions 都简单。私有仓库也能用 Pages，但权限更麻烦。
- **不要勾 Add a README / Add .gitignore / Choose a license**。本地已经有提交历史了，如果远端再初始化一次，两边的第一条提交互不相干，第一次 push 会报 `non-fast-forward`。空仓库最干净。

点 **Create repository**。因为什么都没勾，GitHub 会显示一个空仓库页面，下面有一段 “...or push an existing repository from the command line”，正是我们要用的。

## 连接本地并推送

在 `my-site` 目录里：

```bash
git remote add origin git@github.com:你的用户名/my-site.git
git remote -v
```

`remote -v` 应该输出两行：

```
origin  git@github.com:你的用户名/my-site.git (fetch)
origin  git@github.com:你的用户名/my-site.git (push)
```

`origin` 是远程仓库的默认别名，你可以叫别的名字，但没必要。地址用 SSH 形式，前提是第 04 章的 `ssh -T git@github.com` 已经成功；没配 SSH 就用 HTTPS 地址，push 时用 Personal Access Token 当密码（第 28 章会讲 token）。

推：

```bash
git push -u origin main
```

第一次会看到对象计数和接收结果：

```
Enumerating objects: 18, done.
Counting objects: 100% (18/18), done.
Delta compression using up to 8 threads
Compressing objects: 100% (15/15), done.
Writing objects: 100% (18/18), 4.21 KiB | 1.42 MiB/s, done.
Total 18 (delta 4), reused 0 (delta 0), pack-reused 0
To github.com:你的用户名/my-site.git
 * [new branch]      main -> main
branch 'main' set up to track 'origin/main'.
```

`-u` 是 `--set-upstream`，把本地 `main` 和 `origin/main` 关联起来。之后在这个分支上直接 `git push`、`git pull` 就行，不用每次写远程和分支名。确认：

```bash
git branch -vv
# * main 4f5e6d7 [origin/main] Merge branch 'docs/footer-copy'
```

刷新 GitHub 页面，文件列表、提交记录都应该和本地一致。点 Commits 能看到你从“初始化个人主页”到合并页脚的全过程，这一段历史就是你的项目履历。

## 也可以用 `gh` 一条命令建仓

如果装了 GitHub CLI（第 26 章详讲），在本地目录里可以：

```bash
gh repo create my-site --public --source=. --remote=origin --push
```

它会创建仓库、加 remote、推送三步一起做。学习阶段建议先用网页走一遍，弄清 `remote add` 和 `push -u` 分别做了什么；以后批量建仓再交给 `gh`。

## 常见报错

**`fatal: remote origin already exists`**：本地已经加过 origin。`git remote -v` 看看地址对不对，要改就：

```bash
git remote set-url origin git@github.com:你的用户名/my-site.git
```

**`remote: Support for password authentication was removed on August 13, 2021.`**：你用的是 HTTPS 地址但输入了账号密码。改用 SSH（第 04 章），或者在 GitHub 生成 Personal Access Token 当密码用（第 28 章）。

**`Permission denied (publickey)`**：SSH 没配好。回到第 04 章跑 `ssh -T git@github.com`，确认显示 `Hi 用户名!`。

**`! [rejected] main -> main (fetch first)`**：远端有本地没有的提交，最常见的原因是建仓时勾了 README 或 `.gitignore`。先 `git pull --rebase origin main` 把远端那条提交接上，再 push。别直接 `--force`，那会覆盖远端内容。

**`error: src refspec main does not match any`**：本地没有叫 `main` 的分支，或者还没有任何提交。`git branch --show-current` 和 `git log --oneline` 检查；如果分支叫 `master`，可以 `git branch -m main`。

**`remote: Repository not found`**：地址拼错、用户名写错，或者仓库是私有的而你没权限。复制仓库页面的 SSH 地址最稳。

## 公开还是私有

公开仓库任何人都能看、能克隆、能提 Issue 和 PR；私有仓库只有你和被邀请的人能访问。`my-site` 是学习项目，公开更好：第 20 章 Pages 免费发布，第 22 章别人也能看到你的 PR 记录。以后公司项目再根据合规选择私有。

添加合作者：**Settings → Collaborators and teams → Add people**。第 23 章会讲团队权限，先别急着拉人。

## 新手最容易翻车的地方

- **建仓时初始化 README**：本地也有提交，第一次 push 就分叉。要么按上面 `pull --rebase`，要么建空仓。
- **用 HTTPS 地址 + 账号密码**：GitHub 几年前就不允许了。用 SSH 或 PAT。
- **把 remote 地址写成网页 URL**：`https://github.com/...` 末尾带 `/` 或 `.git` 都可能出错；用 GitHub 页面上 Clone 按钮给的地址。
- **每次 push 都写 `origin main`**：第一次 `-u` 之后就省了；写错分支名会推到新分支。
- **推不上去就 `--force`**：除非你非常确定远端没有被别人更新，否则先 `git fetch` 看区别。

## 仓库重命名、转移和删除

**重命名**：Settings → General → Repository name。GitHub 会把旧地址 301 跳转到新地址，但本地 remote 不会自动更新，需要：

```bash
git remote set-url origin git@github.com:用户名/新名字.git
```

如果仓库开了 Pages，站点地址也会跟着仓库名变，记得更新 README 里的链接。

**转移所有权**：Settings → General → Danger Zone → Transfer。转移前确认目标账号或组织已存在、权限足够、没有依赖原账号的 Secrets 或 Pages 域名。转移后旧地址会跳转，但协作者需要重新确认权限。

**删除仓库**：同样是 Danger Zone。删除不可恢复，Issue、PR、Actions 记录、Release 都会消失。删之前先 `git clone --mirror` 备份到本地或别的平台：

```bash
git clone --mirror git@github.com:用户名/my-site.git my-site-backup.git
```

**添加协作者**：Settings → Collaborators → Add people，按第 23 章的最小权限原则选 Write 或更低。不要因为“一起写”就默认给 Admin。

## 第一次 push 前的四项检查

```bash
git status                 # 工作区干净
git log --oneline -3       # 提交历史符合预期
git remote -v              # 地址是 SSH 且拼写正确
ssh -T git@github.com      # 返回 Hi 用户名!
```

四项都通过，`git push -u origin main` 基本不会卡住；真报错时也能快速定位是网络、权限还是历史问题。

## 两个常见问题

**推送后 GitHub 上少了一个分支？** 默认只推当前分支；其他本地分支要 `git push -u origin 分支名`。标签也要单独 `git push origin 标签名`。

**推送被拒绝 `non-fast-forward` 怎么办？** 说明远程有你本地没有的提交。先 `git fetch origin` 看差异，再 `git pull --rebase origin main` 把本地提交接在远程后面，解决冲突后 push。别直接 `--force`。

## 最后一条建议

第一次 push 成功后，`git branch -vv` 应该显示 `[origin/main]`。如果以后换了仓库地址、用户名或 SSH 配置，先 `git remote -v` 看 remote，再 `git fetch` 确认权限。仓库改名不影响本地历史，但会影响 Pages 地址、CI 里写死的链接和 README 徽章，改名前搜一遍全仓库的旧名字。

仓库地址和权限稳定后，把 README 里的克隆命令、Pages 地址、CI 徽章都核对一遍。第一次推送成功只是开始，能让别人顺利克隆和参与，才算真正把仓库建好。

另外，第一次推送后可以在仓库首页确认默认分支就是 `main`。如果 GitHub 显示的默认分支是别的名字，到 Settings → Branches 改回来，避免别人克隆后停在旧分支。

## 记住这两件事

1. GitHub 建空仓 → `git remote add origin <SSH 地址>` → `git push -u origin main`。
2. 第一次 push 报 rejected，多半是远端初始化过；用 `git pull --rebase` 接上，不要直接强推。

## 下一章

[第 15 章：写一份别人愿意点进来的 README →](15-readme-docs.md)

**配套练习**：[练习 1：创建你的第一个仓库](../exercises/exercise-1-create-repo.md)（现在可以完整做了：建仓、克隆、提交、推送、开分支、提 PR。）

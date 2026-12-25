# GitHub 是什么：你的项目最后要住的地方

> **层次**：核心主线（必读） · 第 01 章 / 30 · 项目：`my-site`
>
> **这一章解决**：GitHub 上那些名词分别是什么，以及 `my-site` 会用到哪些功能。
>
> **接着上一章**：上一章说清了 Git 在本地管历史。现在把历史放到一个别人也能访问的地方，这就是 GitHub。
>
> **上一篇**：[从一堆「最终版」开始：版本控制到底解决什么](00-what-is-version-control.md)

打开 [github.com](https://github.com)，首页最显眼的是一个搜索框和一片别人的仓库。别被「全球最大代码托管平台」这种介绍吓住，先把 GitHub 当成三个东西的合体：

1. 一个放 Git 仓库的云盘，但带完整的提交历史；
2. 一套围绕代码的协作工具：Issue、Pull Request、Code Review；
3. 一个自动化平台：Actions 帮你跑测试和部署，Pages 帮你挂静态网站。

GitHub 在 2018 年被微软收购，目前对个人开发者免费。公开仓库不限数量，私有仓库也免费；免费账号的私有仓库每月有一定额度的 Actions 分钟数，公开仓库的 Actions 基本不限。对学习阶段来说，免费版完全够用。你不需要一开始就纠结 Pro、Team、Enterprise 的区别，等真的带团队再看价格页。

## 一个仓库里到底有什么

仓库（Repository，简称 repo）是 GitHub 的基本单位。`my-site` 在 GitHub 上的地址会是：

```
https://github.com/你的用户名/my-site
```

点进去，最上面是文件列表，下面是 README。右边有 About、Releases、Packages 等侧栏。再往上是几个标签页：

- **Code**：文件、提交历史、分支切换。
- **Issues**：任务、Bug、讨论，一条 Issue 有一个编号，比如 `#1`。
- **Pull requests**：把某个分支的改法请求合并进主分支，简称 PR。
- **Actions**：工作流运行记录，CI 跑成功还是失败都在这里。
- **Projects**：看板，把 Issue 和 PR 拖来拖去。
- **Wiki / Discussions**：文档和社区讨论，不是每个项目都开。
- **Settings**：权限、分支保护、Pages、Secrets 都在这里。

这些标签页不是摆设，它们在第 14–29 章会逐个用上：`my-site` 先在 Code 里出现，接着开 Issue 记录问题，用 PR 合并修复，用 Actions 跑检查，用 Pages 把站点发到公网，最后用 Releases 打上 `v1.0.0`。

## Issue 和 PR：GitHub 协作的两块积木

只用 Git 也能写代码，但多人一起写时，麻烦的是「谁在改什么」和「这个改动能不能进主线」。GitHub 用两块积木回答这两个问题。

**Issue** 是「要做什么」的记录。它可以是一个 Bug（“手机上好端端的导航把正文挡住了”），也可以是一个需求（“想加深色模式”）。Issue 有编号、有标签、有负责人，还能被关闭。提交代码时写 `Closes #1`，PR 合并后这条 Issue 会自动关闭。

**Pull Request** 是「我已经改好了，请看一眼再合进去」。它把一个分支和另一个分支的差异摊开， reviewers 可以逐行评论，Actions 可以自动跑检查，确认没问题后再点 Merge。第 17 章会完整走一遍 PR，从开分支到合并后清理。

这两个词的顺序很重要：先有 Issue 说明问题，再有 PR 解决问题。很多团队要求 PR 必须关联 Issue，就是为了让半年后的自己知道“这行代码当初为什么改”。

## GitHub 不止托管代码

除了仓库，GitHub 还有几块常用的地方，先混个脸熟，用到再深入：

| 功能 | 干什么用 | 主线里什么时候遇到 |
|---|---|---|
| GitHub Pages | 把仓库里的静态文件发布成网站 | 第 20 章发布 `my-site` |
| GitHub Actions | 在推送、PR 等事件发生时自动跑命令 | 第 19 章给 `my-site` 加链接检查 |
| GitHub Projects | 看板式项目管理，可关联 Issue | 第 21 章规划 v1.0 |
| GitHub CLI | `gh` 命令，在终端里操作 GitHub | 第 26 章 |
| GitHub Copilot | AI 补全和对话式编程助手 | 工具参考 H / W7 / X1 |
| GitHub Discussions | 更像论坛的长期讨论区 | 参考 I |
| GitHub Packages | 托管 npm、Docker 等包 | 参考 J |

还有一件很多人忽略的事：GitHub 个人主页本身也是一个仓库。仓库名和用户名相同（例如 `wangzi5151/wangzi5151`）时，里面的 `README.md` 会直接显示在你的个人主页顶部。等 `my-site` 做完，可以顺手做一个主页 README，把项目链接放上去。

## 国内访问这件事

如果你在国内，`github.com` 偶尔会慢，`git clone` 卡住，或者图片加载不出来。这不代表账号或仓库有问题。先分清是网页打不开、SSH 连不上，还是 HTTPS 克隆慢，再对症处理：网页层可以换网络或配置代理，Git 层可以给 `github.com` 单独设代理，SSH 走 443 端口也能缓解。具体做法放在 [Q 系列：国内加速指南](Q-china-acceleration.md) 和 [Q2：国内直连](Q2-china-direct-access.md)，这里不展开，避免主线跑偏。

## 新手最容易翻车的地方

- **把 GitHub 当网盘**：直接网页上传压缩包，没有提交说明，过两个月完全看不懂改了什么。正确姿势是本地 Git 提交，再 push。
- **以为私有仓库别人看不到就安全**：私有仓库只是不公开，密钥、密码、身份证照片照样不该进仓库。第 28 章会讲 Secret Scanning 和 `.gitignore`。
- **在 GitHub 网页上直接改主分支**：学习时偶尔为之可以，团队里通常要求走分支和 PR。第 17、23 章会讲为什么。
- **账号没开两步验证**：GitHub 对贡献代码的账号越来越强调 2FA，早开早省事，第 03 章会带着做。

## 公开、私有和 Fork

新建仓库时要选可见性。**Public** 任何人可读、可克隆、可提 Issue 和 PR；**Private** 只有你和被邀请的人能访问。学习项目建议公开，这样 Pages、Actions 和贡献记录都能用；公司项目按合规要求选私有。

别人没有写权限时，可以 **Fork** 一份到自己账号下改，再向上游提 PR（第 22 章）。Fork 不是复制粘贴，它保留完整历史和上游关系，同步起来有固定命令。

仓库右上角的 **Star** 是收藏，**Watch** 是订阅通知。初学阶段别 Watch 几十个大仓库，否则邮箱很快被淹没。**Issues** 和 **Pull requests** 是工作区，不要当成论坛；开放式的“这个功能该怎么设计”更适合 Discussions。

## 记住这两件事

1. GitHub = Git 仓库托管 + Issue/PR 协作 + Actions/Pages 自动化。
2. `my-site` 的主线会依次用到 Code、Issues、Pull requests、Actions、Projects、Releases。

## 下一章

[第 02 章：把 Git 装到电脑上 →](02-install-git.md)

**配套练习**：[练习 1：创建你的第一个仓库](../exercises/exercise-1-create-repo.md)（注册账号后可以先看一眼题目，真正动手放到第 14 章。）

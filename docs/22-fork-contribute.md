# Fork 与开源贡献：给别人的项目提一个能被接受的 PR

> **层次**：核心主线（必读） · 第 22 章 / 30 · 项目：`my-site`
>
> **这一章解决**：Fork 项目、同步上游、在 fork 上开分支，并向上游提交规范的 PR。
>
> **接着上一章**：自己的项目会做了。这一章去别人的仓库里改东西——你多半没有写权限，所以需要 Fork。
>
> **上一篇**：[GitHub Projects：把 v1.0 要做的事摊在一张看板上](21-github-projects.md)

假设你想给一个开源项目修文档里的错别字，或者补一个例子。仓库不是你的，你点 `git push` 会被拒绝。开源项目的通行做法是：把仓库 Fork 一份到自己账号下，在自己的副本上改，再请求上游合并。

## Fork 和 clone 的区别

- **Fork**：在 GitHub 服务器上复制一份仓库到你账号下，带完整历史，和原仓库保持“上游”关系。
- **Clone**：把某个仓库下载到你电脑上。你可以 clone 自己的 fork，也可以 clone 原仓库，但后者的 push 权限通常没有。

在 GitHub 仓库页面点右上角 **Fork**，选择自己的账号，几秒后你就有 `你的用户名/项目名`。然后克隆自己的 fork：

```bash
git clone git@github.com:你的用户名/项目名.git
cd 项目名
git remote -v
```

默认只有一个 `origin`，指向你的 fork。再添加上游：

```bash
git remote add upstream git@github.com:原作者/项目名.git
git remote -v
```

现在应该有四条：

```
origin    git@github.com:你的用户名/项目名.git (fetch/push)
upstream  git@github.com:原作者/项目名.git (fetch/push)
```

`origin` 是你自己的，`upstream` 是别人的。**不要往 upstream 直接 push**，除非你有维护者权限。

## 开始改之前：同步上游并开分支

```bash
git fetch upstream
git switch main
git merge --ff-only upstream/main
git push origin main
```

`--ff-only` 保证历史干净；如果报无法快进，说明你本地 main 有分叉，先看清楚再处理。也可以用 `gh repo sync` 让 GitHub 帮你同步 fork。

然后开分支：

```bash
git switch -c docs/fix-typo
```

改文件、提交、推送：

```bash
git add README.md
git commit -m "docs: fix broken link in quickstart"
git push -u origin docs/fix-typo
```

这里的 push 是推到你的 `origin`（fork），不会动上游。

## 从 fork 开 PR

推送后 GitHub 会给出链接，或者打开你的 fork 页面，点 **Contribute → Open pull request**。注意页面上方的方向：

```
base repository: 原作者/项目名    base: main
head repository: 你的用户名/项目名  compare: docs/fix-typo
```

确认方向没反。标题和描述写清：

- 改了什么，为什么改；
- 关联 Issue（`Closes #123`）；
- 怎么验证（文档就写看了哪几处，代码写测试命令和结果）；
- 如果是 UI 改动，贴截图。

描述里不要写“please merge quickly”，维护者会按节奏处理。PR 打开后可能有人 review，按第 18 章的方式回应：改完 push 到同一个分支，PR 自动更新。

## 遇到 CLA / DCO / 模板要求

大项目常见三类门槛：

- **CLA（贡献者许可协议）**：机器人会要求你在网页签一份协议，签一次即可。
- **DCO（Developer Certificate of Origin）**：要求每个提交带 `Signed-off-by`。用 `git commit -s` 生成：

  ```bash
  git commit -s -m "docs: fix broken link in quickstart"
  ```

  忘了签可以 `git rebase --signoff HEAD~1` 补。
- **Issue 模板和贡献指南**：先读 `CONTRIBUTING.md`。有的项目要求先开 Issue 讨论方案，再提 PR；直接提大改动可能被关。

如果 PR 页面出现 “This branch has conflicts that must be resolved”，说明上游改了同一处。同步上游后解决：

```bash
git fetch upstream
git switch docs/fix-typo
git merge upstream/main
# 解决冲突
git push
```

或者 `git rebase upstream/main`，再 `git push --force-with-lease` 到自己的分支。用 `--force-with-lease` 而不是 `--force`，如果别人在你推送期间改了分支，它会拒绝覆盖。

## 维护者视角：什么样的 PR 会被接受

- **小而专注**：一个 PR 修一个问题。拆成几个小 PR 比一个大杂烩好审查。
- **有测试或验证步骤**：别人能复现你的验证。
- **遵守项目风格**：缩进、提交说明、目录结构。
- **描述诚实**：不确定的地方写明，比假装一切正常强。
- **不催**：开源维护者多数是志愿者，等几天很正常。超过两周可以礼貌地留一条评论，但别刷屏。

维护者合并后，你可以在 PR 页面点 **Delete branch** 删掉 fork 上的分支，然后同步 main。下一次贡献再从最新 main 开新分支。

## 常见报错

**`remote: Permission to 原作者/项目名.git denied`**：你在往 upstream 推。检查 `git remote -v` 和当前分支的上游配置，把 push 发到自己的 origin（fork）。

**`fatal: 'upstream' does not appear to be a git repository`**：remote 没加对。重新 `git remote add upstream <SSH 地址>`，注意是原作者仓库。

**`This branch has conflicts`**：上游有冲突，按上面 fetch/merge 或 rebase 解决。

**`You need to sign the CLA`**：按机器人评论里的链接签，签完在 PR 里评论一声。

**`Authentication failed`**：fork 用的是 HTTPS 还是 SSH？确认第 04 章的密钥对应你的 GitHub 账号。

**PR 里带了不该有的提交**：分支开错了基，或者从旧 main 拉的分支。`git log --oneline main..你的分支` 看清后 rebase 或重建分支。

## 新手最容易翻车的地方

- **直接 clone 上游然后改**：push 被拒才发现没权限。先 fork 再 clone fork。
- **把 upstream 当 origin push**：权限错误，或者（如果有权限）把实验代码推进主干。
- **忘记同步上游**：PR 打开时已经很旧，冲突一堆。开始前和提 PR 前各 fetch 一次。
- **一个 PR 改十处**：维护者不知道从哪看，也容易因一处有问题全盘搁置。
- **在 PR 里争论情绪**：对事不对人，不确定就问，别把首次贡献变成吵架。
- **改完不删分支**：fork 里堆一堆旧分支，下次自己都找不到。

## 两个常见问题

**fork 后上游更新了，怎么同步？** 先 `git fetch upstream`，再 `git switch main && git merge --ff-only upstream/main`，最后 `git push origin main`。也可以直接 `gh repo sync 你的用户名/项目名`。

**能给多个上游仓库提 PR 吗？** 可以，一个 fork 只对应一个上游。参与多个项目就分别 fork、分别加 upstream，不要把所有 remote 都叫 upstream；需要区分时用 `upstream-项目名`。

## 最后一条建议

第一次贡献不要挑大重构。找 `good first issue`、文档错字、示例跑不通这类范围清楚的问题，走完 fork → 分支 → PR → review → 合并的完整流程，比一上来提两千行改动更容易被接受。被要求修改不代表被拒绝，按评论逐条回应；维护者合并后，记得同步你的 fork，保持下次贡献的基础干净。

开源贡献不只是写代码：修文档、补示例、回答 Issue、复现 Bug 都算贡献。第一次 PR 被合并后，你会熟悉整套流程，后面的贡献就只是重复同样的步骤。

## 记住这两件事

1. Fork 在自己的账号下复制仓库；`origin` 是你的 fork，`upstream` 是原仓库，PR 从 fork 分支发向上游。
2. 贡献前读 CONTRIBUTING，分支小、描述清楚、改完按规范处理 CLA/DCO。

## 下一章

[第 23 章：团队协作不是拉个群，权限和流程都要落地 →](23-team-collaboration.md)

**配套练习**：[练习 6：参与开源项目](../exercises/exercise-6-open-source.md)（本章学完即可做，按 fork → 分支 → PR 的顺序走一遍。）

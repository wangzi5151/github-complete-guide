# 翻历史：别再说「我不知道这行是谁改的」

> **层次**：核心主线（必读） · 第 09 章 / 30 · 项目：`my-site`
>
> **这一章解决**：用 `git log`、`git diff`、`git blame` 找到某次改动、某个文件和某一行代码的来龙去脉。
>
> **接着上一章**：`my-site` 已经有三个提交。提交是存档点，这一章教你怎么查存档。
>
> **上一篇**：[第一个提交：把 `my-site` 存档，而不是扔进网盘](08-add-commit.md)

先看 `my-site` 现在的历史：

```bash
git log --oneline
```

```
9c1d2e3 chore: ignore system and local environment files
7b2c4d5 style: add base typography
3f2a1bc chore: initialize personal homepage
```

默认的 `git log` 会显示提交哈希、作者、日期和完整说明，信息多但占屏。日常我更常用这几个组合：

```bash
# 一行一个提交，带分支和标签
git log --oneline --decorate

# 图形化看分叉，所有分支
git log --oneline --graph --decorate --all

# 看最近 3 次
git log -n 3

# 看最近两天
git log --since="2 days ago"

# 看某个人的提交
git log --author="wangzi5151"

# 按提交说明搜
git log --grep="style"

# 看某个文件的历史（注意 -- 不能省）
git log --oneline -- style.css
```

`--` 后面的部分表示路径，即使文件名和分支名重名也不会混淆。文件改过名的话加 `--follow` 能追着历史走。

## 一次提交到底改了什么

`git show` 是「只看一次提交」的快捷方式：

```bash
git show 7b2c4d5
git show --stat HEAD
```

输出里有作者、日期、说明，然后是对应的 diff。`--stat` 只看文件列表和增减行数，不看具体内容：

```
7b2c4d5 style: add base typography
 style.css | 8 ++++++++
 1 file changed, 8 insertions(+)
```

想看某个历史版本里的文件，直接：

```bash
git show HEAD~1:index.html
```

`HEAD~1` 是上一次提交，`HEAD^` 也是；`HEAD~2` 是上上次。区别在于合并提交：`~` 走第一父提交，`^2` 走第二个父提交。第 11 章合并后再来理解。

## 三种 diff，别看混

`git diff` 比较的是不同位置：

| 命令 | 比较对象 | 什么时候用 |
|---|---|---|
| `git diff` | 工作区 vs 暂存区 | 看「改了但还没 add」的内容 |
| `git diff --staged` | 暂存区 vs 最新提交 | 看「已经 add，马上要提交」的内容 |
| `git diff HEAD` | 工作区 vs 最新提交 | 看「从上次提交到现在」的所有改动 |
| `git diff main feature` | 两个分支最新提交 | 合并前看差异 |
| `git diff HEAD~1 HEAD` | 上次提交 vs 这次提交 | 看某次提交的净变化 |

最常遇到的困惑是：明明改了文件，`git diff` 却什么都没有。因为你已经 `git add` 了——改动在暂存区，用 `git diff --staged` 才看得到。另一个是 `git diff` 的输出进了 `less`，按 `q` 退出，不是卡死。

试一下：改一行标题，别 add：

```bash
sed -i 's/你好，这里是 my-site/你好，这里是 my-site（测试）/g' index.html
git diff
```

你会看到 `-` 和 `+` 两行。取消这个测试改动：

```bash
git restore index.html
```

## 找人找行：`git blame`

想知道某一行是谁在哪个提交改的：

```bash
git blame index.html
```

输出类似：

```
3f2a1bc5 (wangzi5151 2026-12-25 10:12:00 +0800 1) <!doctype html>
3f2a1bc5 (wangzi5151 2026-12-25 10:12:00 +0800 2) <html lang="zh-CN">
```

只看某几行用 `-L`：

```bash
git blame -L 10,14 index.html
```

`blame` 不是追责工具，是查上下文工具。看到某个提交哈希后，马上 `git show <hash>` 看当时的完整改动和说明；如果说明写得清楚，十秒就能明白为什么这么写。这也是第 08 章反复强调提交说明的原因。

## 按内容搜索历史

想知道某段代码是什么时候加进去的：

```bash
git log -S "dark-mode" --oneline
```

`-S` 会找出增删了这段字符串的提交（俗称 pickaxe）。如果只想搜索提交说明，用 `--grep`；想搜索 diff 内容本身，用 `-G` 加正则。

## 定位「是哪次提交弄坏了」

如果 `my-site` 某天突然样式错乱，你知道昨天还是好的，可以：

```bash
git bisect start
git bisect bad HEAD
git bisect good HEAD~5
```

Git 会切到中间某个提交，你打开页面看是好的还是坏的，然后 `git bisect good` 或 `git bisect bad`，反复几次就定位到具体提交。结束后 `git bisect reset` 回到原分支。提交越小、越专一，二分越快——又一次回到第 08 章的习惯。

## 新手最容易翻车的地方

- **`git log` 卡住**：进入了分页器，按 `q`；想一直用单行模式可以设别名。
- **`git diff` 没输出**：改动已暂存，换 `git diff --staged`。
- **`git log style.css` 报错或没结果**：少了 `--`，Git 以为 `style.css` 是分支名。
- **`git blame` 只看到最后一次修改**：它确实只显示最后修改者；要看前因后果得顺着哈希 `git show`，或用 `git log -p --follow -- 文件`。
- **把 `HEAD~1` 当「上一个提交」用在合并提交上**：合并提交有多个父提交，图形历史要先看清。

## 更顺手的查看方式

默认 `git log` 信息太散，可以临时格式化，不必改全局配置：

```bash
git log --oneline --decorate --graph --all
git log -5 --stat
git log --name-only -3
git log --format="%h %ad %an %s" --date=short
git shortlog -sn
```

`shortlog -sn` 统计每个作者的提交数，团队复盘时常用；`--format` 可以按需拼字段，`%h` 短哈希、`%ad` 日期、`%an` 作者、`%s` 标题。看差异时还有两个有用参数：

```bash
git diff --word-diff        # 按词而不是按行显示改动
git diff --stat HEAD~3      # 最近三次相对现在的文件变化概览
```

如果 `git log` 输出太长刷屏，按 `q` 退出分页；实在不想分页可以用 `git --no-pager log -5`。不要把 `git log` 的输出直接贴进 Issue，先截取相关几行，或者用 `git show --stat <hash>` 提供上下文。

## 三分钟自测

- `git diff` 是工作区 vs 暂存区；`--staged` 是暂存区 vs 最新提交。
- 看某次提交用 `git show <hash>`，看某行出处用 `git blame`，搜内容何时出现用 `log -S`。
- `git log -- 文件` 中的 `--` 不能省，否则会被当成分支名。
- 输出卡在分页器里按 `q`，不是终端死机。
- 合并提交有多个父提交，`HEAD~1` 和 `HEAD^2` 走的路径不同。

## 两个常见问题

**为什么 `git diff` 看不到我刚改的内容？** 因为改动已经 `git add` 进了暂存区，用 `git diff --staged` 或 `git diff HEAD`。如果连 `git status` 都看不到，检查是不是在另一个目录或另一个仓库。

**`git log` 里怎样只看某个人最近一周的提交？** 组合过滤：`git log --author="名字" --since="1 week ago" --oneline`。`--author` 匹配作者名或邮箱，`--since` 支持自然语言日期。

## 最后一条建议

查历史时先明确问题是「哪次提交改的」「哪一行是谁改的」还是「哪段内容什么时候出现」，分别用 `log -- path`、`blame`、`log -S`，不要一个命令套所有场景。看到可疑提交后，`git show` 配合提交说明判断意图；如果说明写得太差，下次自己提交时就把话说清楚。

如果你经常需要同一种格式，可以把它设成别名（第 05 章、B 章），但别在团队脚本里依赖个人别名。新人复制脚本时，命令报错比多敲几个字更浪费时间。

排查历史时先缩小范围：指定文件、作者、时间或关键词，再决定用 `log`、`blame` 还是 `show`。把 `--oneline --graph --all` 当作总览，需要细节时再展开，比一上来打印全量日志高效得多。

## 记住这两件事

1. `git diff` 看工作区，`git diff --staged` 看暂存区，`git diff HEAD` 看两者合计。
2. 查某行用 `blame`，查某次改动用 `show`，查内容何时出现用 `log -S`。

## 下一章

[第 10 章：开分支，给 `my-site` 加一个深色模式 →](10-branching.md)

**配套练习**：[练习 9：Git Stash 实战](../exercises/exercise-9-stash.md)（第 13 章讲撤销时一起做；这一章先把 `git log` / `diff` 用熟。）

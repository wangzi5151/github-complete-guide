# 合并与变基

> 把不同分支的改动整合到一起，是 Git 协作的核心技能。本篇覆盖 Merge、Rebase、Cherry-pick、Revert 四种整合方式，并告诉你什么时候该用哪一个。

## 什么是合并和变基？

- **合并（Merge）**：把两个分支的更改合并到一起，保留真实的分支历史。
- **变基（Rebase）**：把当前分支的提交"重放"到目标分支之上，得到一条线性历史。
- **拣选（Cherry-pick）**：把某个提交单独"复制"到当前分支。
- **还原（Revert）**：新增一个"反向提交"，撤销某次提交的改动。

```
Merge 的结果（有分叉）          Rebase 的结果（线性）
A---B---C         main          A---B---C         main
     \         /                       \
      D---E---M                        D'---E'   feature
```

## 在 GitHub 网页合并

### 方法一：通过 PR 合并（推荐）

这是最安全的合并方式，适合团队协作。

**第 1 步：创建 PR**
1. 推送功能分支到远程
2. 在仓库页面点击 **Compare & pull request**

**第 2 步：审查代码**
1. 查看代码差异
2. 添加评论
3. 点击 **Approve** 批准

**第 3 步：合并 PR**
1. 在 PR 页面底部找到合并按钮
2. 选择合并方式
3. 点击 **Merge pull request**
4. 点击 **Confirm merge**

```
┌─────────────────────────────────────────────┐
│  Merge pull request                          │
│                                             │
│  All checks have passed                      │
│                                             │
│  ┌─────────────────────────────────────┐    │
│  │  ○ Create a merge commit            │    │
│  │    保留完整提交历史                   │    │
│  │                                     │    │
│  │  ○ Squash and merge                 │    │
│  │    压缩为一个提交                    │    │
│  │                                     │    │
│  │  ○ Rebase and merge                 │    │
│  │    线性历史                          │    │
│  └─────────────────────────────────────┘    │
│                                             │
│  Merge message:                             │
│  ┌─────────────────────────────────────┐    │
│  │ feat: 添加新按钮功能                 │    │
│  └─────────────────────────────────────┘    │
│                                             │
│        [Merge pull request]                 │
│  ┌─────────────────────────────────────┐    │
│  │  ▸ Auto-merge（可选）               │    │
│  └─────────────────────────────────────┘    │
└─────────────────────────────────────────────┘
```

**三种合并方式说明：**

| 方式 | 结果 | 适用场景 |
|------|------|----------|
| **Create a merge commit** | 多一个合并提交，历史完整 | 默认方式，团队协作推荐 |
| **Squash and merge** | 所有提交压成 1 个 | 功能分支有大量小提交 |
| **Rebase and merge** | 提交重放到 main 上，线性历史 | 喜欢干净历史 |

> 💡 **Auto-merge（自动合并）**：勾选后，等所有必需的检查通过，GitHub 会自动合并 PR，不用人工盯着。

### 方法二：直接在仓库合并（不推荐）

⚠️ **注意：直接推送到主分支通常会被分支保护规则 / Rulesets 拦截**，团队项目请走 PR 流程。详见 [GitHub Rulesets 介绍](W5-github-rulesets.md)。

## 在终端合并

### 快进合并（Fast-forward）

当目标分支没有新提交时，直接把指针前移：

```bash
git checkout main
git merge feature
```

```
合并前：
main:    A --- B --- C
                      \
feature:               D --- E

合并后（快进，无新提交）：
main:    A --- B --- C --- D --- E
```

### 三方合并

当两个分支都有新提交时，Git 生成一个合并提交：

```bash
git checkout main
git merge feature
```

```
合并前：
main:    A --- B --- C --- F
                      \
feature:               D --- E

合并后：
main:    A --- B --- C --- F --- M (merge commit)
                      \         /
feature:               D --- E
```

### 禁用快进合并

```bash
git merge --no-ff feature      # 强制生成合并提交，保留"这是从哪个分支合的"信息
```

### 合并策略参数

```bash
git merge feature
# 冲突时全用当前分支（main）的版本
git merge -X ours feature
# 冲突时全用被合并分支的版本
git merge -X theirs feature
```

### 查看合并历史

```bash
git log --oneline --graph --all
```

```
*   M  Merge branch 'feature'   ← 合并提交
|\
| * E  功能提交
| * D  功能提交
* | F  main 的新提交
|/
* C
```

## 变基 (Rebase)

### 基本变基

```bash
git checkout feature
git rebase main
```

```
变基前：
main:    A --- B --- C
                      \
feature:               D --- E

变基后：
main:    A --- B --- C
                      \
feature:               D' --- E'   ← 哈希变了，内容相同
```

### 交互式变基（整理提交历史）

```bash
git rebase -i HEAD~3      # 整理最近 3 个提交
```

打开编辑器，每个提交前有一个命令：

| 命令 | 作用 |
|------|------|
| `pick` | 保留提交（默认） |
| `reword` | 修改提交信息 |
| `edit` | 停下来修改提交内容 |
| `squash` | 压缩到前一个提交（保留信息） |
| `fixup` | 压缩到前一个提交（丢弃信息） |
| `drop` | 删除提交 |

```
pick abc1234 feat: 添加按钮样式
pick def5678 feat: 实现按钮功能
pick ghi9012 fix: 修复按钮样式问题
```

把后两个改成 `squash`，三个提交就压成一个：

```
pick abc1234 feat: 添加按钮样式
squash def5678 feat: 实现按钮功能
squash ghi9012 fix: 修复按钮样式问题
```

> 更详细的交互式变基实操见 [练习 10：Interactive Rebase 实战](../exercises/exercise-10-interactive-rebase.md)。

### rebase --onto（把分支搬到新基点上）

当 `feature` 基于 `dev` 开发，现在想让它直接基于 `main`：

```bash
git rebase --onto main dev feature
```

```
之前：  main ← dev ← feature
之后：  main ← feature'   （只带上 dev 之后的新提交）
```

### 变基中断处理

```bash
git rebase --continue   # 解决冲突后继续
git rebase --skip       # 跳过当前提交
git rebase --abort      # 放弃变基，回到变基前
```

## 拣选 (Cherry-pick)

把**某一个**提交单独复制到当前分支，不需要合并整个分支：

```bash
git checkout main
git cherry-pick abc1234      # 只把 abc1234 这个提交应用到 main
```

**典型场景：** 只想把修复分支上的某个 bugfix 提交紧急上到 main，而其他功能还没做完。

```bash
# 一次拣选多个提交
git cherry-pick abc1234 def5678

# 拣选一段连续提交（不含 A）
git cherry-pick A..B
```

冲突时：解决冲突 → `git add .` → `git cherry-pick --continue`；放弃则 `git cherry-pick --abort`。

## 还原 (Revert)

撤销**已提交/已合并**的改动，且不破坏历史：

```bash
git revert abc1234        # 生成一个"反向提交"
```

与 `reset` 的区别：

| 操作 | 是否改写历史 | 适用 |
|------|------------|------|
| `git revert` | 否（新增反向提交） | 已推送的公共提交 ✅ |
| `git reset` | 是（删除提交） | 本地未推送的提交 |

> ⚠️ 已推送到远程的提交，永远用 `revert` 撤销，不要用 `reset` 强推。

## 更新功能分支（同步 main 的最新改动）

功能分支开发期间，main 可能已前进。两种同步方式：

```bash
# 方式一：变基（线性历史，推荐给个人分支）
git checkout feature
git fetch origin
git rebase origin/main

# 方式二：合并（保留历史）
git merge origin/main

# 拉取时直接变基（= fetch + rebase）
git pull --rebase
```

可以设置默认 `pull` 用 rebase：

```bash
git config --global pull.rebase true
```

## 合并 vs 变基

| 特性 | 合并 | 变基 |
|------|------|------|
| 历史 | 保留完整分叉历史 | 线性历史 |
| 提交哈希 | 保留原哈希 | 生成新哈希 |
| 复杂度 | 简单 | 需要更多操作 |
| 冲突 | 一次性解决 | 可能每个提交都要解决 |
| 可追溯性 | 好（能看到何时合并） | 弱（历史被改写） |
| 推荐场景 | 公共分支、团队协作 | 个人/功能分支整理 |

## 最佳实践

```bash
# 功能分支合并到 main：使用 merge，保留历史
git checkout main
git merge --no-ff feature

# 更新功能分支：使用 rebase，保持干净
git checkout feature
git rebase main
```

**黄金规则：不要对已推送到远程、且他人可能基于其工作的提交进行变基。**

如果你已经推送了变基后的分支，需要强制更新远程：

```bash
git push --force-with-lease    # 比 --force 安全，会先检查远程是否被别人改过
```

## 取消操作

```bash
# 取消合并
git merge --abort

# 取消变基
git rebase --abort
```

## 解决冲突

当合并或变基出现冲突时：

**第 1 步：查看冲突文件**

```bash
git status          # 显示 both modified 的文件
```

**第 2 步：编辑冲突文件**

打开有冲突的文件，你会看到类似这样的标记：

```
<<<<<<< HEAD
这是当前分支的内容
=======
这是要合并的分支的内容
>>>>>>> feature
```

**第 3 步：解决冲突**

手动编辑文件，删除冲突标记，保留正确的内容：

```
这是合并后的内容
```

**第 4 步：标记冲突已解决**

```bash
git add 文件名
git commit                 # 合并时（会打开编辑器确认合并信息）
# 或
git rebase --continue      # 变基时
```

> 冲突处理完整图解见 [解决冲突](12-resolve-conflicts.md)。

---

## 实践练习

### 练习：合并和变基

**任务 1：创建测试分支**
```bash
git checkout main
git checkout -b feature-test
echo "功能代码" > feature.txt
git add feature.txt
git commit -m "feat: 添加功能"
```

**任务 2：切换回 main 并修改**
```bash
git checkout main
echo "main 的修改" >> main.txt
git add main.txt
git commit -m "fix: 修改 main"
```

**任务 3：合并分支**
```bash
git merge feature-test
```

**任务 4：解决冲突（如果有）**
1. 查看冲突文件
2. 编辑文件解决冲突
3. 提交合并结果

**任务 5：练习 cherry-pick 和 revert**
```bash
# 建一个临时提交
echo x > tmp.txt && git add tmp.txt && git commit -m "wip: 临时"
# 记下它的哈希，切到新分支拣选它
git checkout -b hotfix main
git cherry-pick <临时提交的哈希>
# 用 revert 撤销这个改动
git revert HEAD
```

**验证方法：**
- `git log --oneline --graph` 显示合并后的提交历史
- 文件内容正确
- cherry-pick 后 hotfix 分支包含临时提交的内容；revert 后内容被撤销

## 下一步

- [解决冲突 →](12-resolve-conflicts.md)
- [撤销操作 →](13-undo.md)

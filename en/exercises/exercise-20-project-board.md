# Exercise 20: GitHub Projects Board Management

> **Related chapter**: [GitHub Projects: Lay Out v1.0 on One Board](../docs/21-github-projects.md) · **When to do it**: after that chapter

## Learning Objectives

- Create a GitHub Project
- Configure board views
- Use automation

## Steps

### Step 1: Create Project

```bash
# Create project
gh project create --title "My Project" --owner your-org
```

### Step 2: Add Issues to Project

```bash
# Add Issue
gh project item-add 1 --owner your-org --url https://github.com/your-org/your-repo/issues/1
```

### Step 3: Configure Automation

```yaml
# .github/workflows/project-automation.yml
name: Project Automation

on:
  issues:
    types: [opened, closed]
  pull_request:
    types: [opened, closed, ready_for_review]

jobs:
  auto-add:
    runs-on: ubuntu-latest
    steps:
    - name: Add to project
      uses: actions/add-to-project@v2
      with:
        project-url: https://github.com/orgs/your-org/projects/1
        github-token: ${{ secrets.GITHUB_TOKEN }}
```

### Step 4: Create Views

```bash
# Use CLI to view projects
gh project list --owner your-org
gh project item-list 1 --owner your-org
```

## Hands-on Tasks

1. Create a GitHub Project
2. Add multiple Issues to the project
3. Configure automation workflows
4. Create different views (Board, Table, Roadmap)

## Verification Checklist

- [ ] Project created
- [ ] Issues added to the project
- [ ] Automation configured
- [ ] Views created

## Completion

Congratulations on completing all exercises! You have mastered:
- Git basics
- GitHub core features
- CI/CD pipelines
- Docker containerization
- Security scanning
- Release management
- Monorepo management
- China environment configuration
- Enterprise configuration
- Reusable workflows
- Project management

---

<!-- ex-nav -->
**Previous exercise**: [Exercise 19: GitHub Actions Reusable Workflows](exercise-19-reusable-workflows.md) · **Next exercise**: [Exercise 21: GitHub Copilot Basics in Practice](exercise-21-copilot-basics.md)

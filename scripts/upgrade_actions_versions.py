#!/usr/bin/env python3
"""Round 1: Upgrade GitHub Actions pinned versions to latest (as of 2026-12).

Ordered list of exact-string replacements. Applies to all Markdown files
(docs/, exercises/, en/docs/, en/exercises/) plus workflow YAML and root
Markdown files.
"""
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

# (old, new) — order matters only for readability; exact string match is safe.
REPLACEMENTS = [
    # actions org — core
    ("actions/checkout@v4", "actions/checkout@v7"),
    ("actions/checkout@v3", "actions/checkout@v7"),
    ("actions/setup-node@v4", "actions/setup-node@v7"),
    ("actions/setup-node@v3", "actions/setup-node@v7"),
    ("actions/upload-artifact@v4", "actions/upload-artifact@v7"),
    ("actions/upload-artifact@v3", "actions/upload-artifact@v7"),
    ("actions/download-artifact@v4", "actions/download-artifact@v8"),
    ("actions/download-artifact@v3", "actions/download-artifact@v8"),
    ("actions/cache@v4", "actions/cache@v6"),
    ("actions/cache@v3", "actions/cache@v6"),
    ("actions/setup-python@v5", "actions/setup-python@v7"),
    ("actions/setup-python@v4", "actions/setup-python@v7"),
    ("actions/setup-java@v4", "actions/setup-java@v6"),
    ("actions/setup-go@v5", "actions/setup-go@v7"),
    ("actions/github-script@v7", "actions/github-script@v9"),
    ("actions/github-script@v6", "actions/github-script@v9"),
    ("actions/configure-pages@v5", "actions/configure-pages@v6"),
    ("actions/configure-pages@v4", "actions/configure-pages@v6"),
    ("actions/deploy-pages@v4", "actions/deploy-pages@v5"),
    ("actions/upload-pages-artifact@v3", "actions/upload-pages-artifact@v5"),
    ("actions/add-to-project@v0.5.0", "actions/add-to-project@v2"),
    ("actions/add-to-project@v1.0.2", "actions/add-to-project@v2"),
    ("actions/dependency-review-action@v4", "actions/dependency-review-action@v5"),
    ("actions/labeler@v5", "actions/labeler@v7"),
    ("actions/labeler@v4", "actions/labeler@v7"),
    ("actions/stale@v9", "actions/stale@v11"),
    # deprecated action → modern replacement
    ("actions/create-release@v1", "softprops/action-gh-release@v3"),
    # codeql-action v2 leftovers → v3
    ("github/codeql-action/init@v2", "github/codeql-action/init@v3"),
    ("github/codeql-action/analyze@v2", "github/codeql-action/analyze@v3"),
    ("github/codeql-action/autobuild@v2", "github/codeql-action/autobuild@v3"),
    # third-party — high confidence
    ("pnpm/action-setup@v4", "pnpm/action-setup@v6"),
    ("pnpm/action-setup@v2", "pnpm/action-setup@v6"),
    ("docker/login-action@v3", "docker/login-action@v4"),
    ("docker/build-push-action@v5", "docker/build-push-action@v7"),
    ("docker/setup-buildx-action@v3", "docker/setup-buildx-action@v4"),
    ("docker/setup-qemu-action@v3", "docker/setup-qemu-action@v4"),
    ("docker/metadata-action@v5", "docker/metadata-action@v6"),
    ("codecov/codecov-action@v4", "codecov/codecov-action@v7"),
    ("codecov/codecov-action@v3", "codecov/codecov-action@v7"),
    ("softprops/action-gh-release@v2", "softprops/action-gh-release@v3"),
    ("softprops/action-gh-release@v1", "softprops/action-gh-release@v3"),
    ("peaceiris/actions-gh-pages@v3", "peaceiris/actions-gh-pages@v4"),
    ("aws-actions/configure-aws-credentials@v4", "aws-actions/configure-aws-credentials@v6"),
    ("hashicorp/setup-terraform@v3", "hashicorp/setup-terraform@v4"),
    ("azure/setup-kubectl@v3", "azure/setup-kubectl@v5"),
    ("dependabot/fetch-metadata@v2", "dependabot/fetch-metadata@v3"),
    ("dependabot/fetch-metadata@v1", "dependabot/fetch-metadata@v3"),
]

TARGET_DIRS = [
    os.path.join(ROOT, "docs"),
    os.path.join(ROOT, "exercises"),
    os.path.join(ROOT, "en", "docs"),
    os.path.join(ROOT, "en", "exercises"),
    os.path.join(ROOT, ".github", "workflows"),
]

TARGET_FILES = [
    os.path.join(ROOT, "README.md"),
    os.path.join(ROOT, "BEGINNER.md"),
    os.path.join(ROOT, "CONTRIBUTING.md"),
    os.path.join(ROOT, "en", "README.md"),
    os.path.join(ROOT, "en", "BEGINNER.md"),
    os.path.join(ROOT, "en", "CONTRIBUTING.md"),
]


def collect_files():
    files = list(TARGET_FILES)
    for d in TARGET_DIRS:
        if not os.path.isdir(d):
            continue
        for dirpath, _dirnames, filenames in os.walk(d):
            for fn in filenames:
                if fn.endswith((".md", ".yml", ".yaml")):
                    files.append(os.path.join(dirpath, fn))
    return sorted(set(f for f in files if os.path.isfile(f)))


def main():
    files = collect_files()
    total_replaced = 0
    changed_files = 0
    for path in files:
        with open(path, "r", encoding="utf-8") as fh:
            text = fh.read()
        new_text = text
        count = 0
        for old, new in REPLACEMENTS:
            n = new_text.count(old)
            if n:
                new_text = new_text.replace(old, new)
                count += n
        if new_text != text:
            with open(path, "w", encoding="utf-8") as fh:
                fh.write(new_text)
            changed_files += 1
            total_replaced += count
            print(f"{os.path.relpath(path, ROOT)}: {count} replacements")
    print(f"\nDone: {changed_files} files changed, {total_replaced} replacements.")
    return 0


if __name__ == "__main__":
    sys.exit(main())

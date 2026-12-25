# README and Docs: Make `my-site` Understandable in 30 Seconds

> **Layer**: Core main line (required) · Chapter 15 / 30 · Project: `my-site`
>
> **What this solves**: Write a README people understand, and know when content belongs in `docs/`.
>
> **Continues from**: The repo is on GitHub. The first thing visitors see is the README; a blank page loses them.
>
> **Previous**: [Push `my-site` to GitHub: The First Handshake with a Remote](14-create-repo.md)

Open `https://github.com/YOUR_USERNAME/my-site`. GitHub renders `README.md` below the files, or prompts you to add one. Start with a small but complete README:

```markdown
# my-site

A personal homepage in plain HTML and CSS, built to practice the full Git and GitHub workflow.

## What is here

- `index.html`: heading, intro, dark mode toggle
- `style.css`: base typography and dark mode
- footer copyright

## Preview locally

Open `index.html` directly, or start a local server:

```bash
python3 -m http.server 8000
# open http://localhost:8000
```

## Layout

```text
my-site/
├── index.html
├── style.css
├── .gitignore
└── README.md
```

## Roadmap

- [x] base page
- [x] dark mode
- [ ] about section
- [ ] deploy to GitHub Pages
- [ ] v1.0.0 release

## License

MIT
```

Commit and push:

```bash
git add README.md
git commit -m "docs: add project README"
git push
```

## How to write a README: answer four questions first

A README is not a history essay. Readers give it 30 seconds. They want:

1. **What is this**: two sentences at the top. Not "a comprehensive solution based on...".
2. **How to run it**: exact commands that work when copied. State versions (Node 22, Python 3.11).
3. **What works / what does not**: features for a small project, a screenshot or GIF for a larger one.
4. **Where to read more**: docs, contributing guide, license, issues.

A bad example:

```markdown
# Project
An excellent, modern, high-performance solution committed to all-round service.
```

You still do not know the language, how to start it, or what it does. A good README puts those two preview commands in the first 20 lines.

Details:

- **Do not stack badges**. Build status, license, version — three is plenty. A wall of badges pushes the actual content off screen.
- **Put screenshots in `docs/images/`** and reference with relative paths: `![home](docs/images/home.png)`. Never a desktop absolute path.
- **Label code fences** with `bash`, `html`, `css`, `json` so highlighting works.
- **Links are case-sensitive**. GitHub runs on Linux; `Images/Home.png` and `images/home.png` differ. Windows/macOS may hide this until it 404s.
- **Do not use README as a changelog**. Version history belongs in Releases or `CHANGELOG.md`.

## When to split into `docs/`

A small project needs only a README. Move content into `docs/` when:

- install steps exceed one screen or differ by platform;
- architecture, data model, or deployment needs explaining;
- contributor rules keep growing.

Typical layout:

```text
my-site/
├── README.md          # 30-second overview, links to deeper docs
├── CONTRIBUTING.md    # how to open issues/PRs, run tests locally
├── LICENSE
├── CHANGELOG.md       # optional
└── docs/
    ├── architecture.md
    ├── deployment.md
    └── images/
        └── home.png
```

Link from the README with relative paths: `[deployment](docs/deployment.md)`. Chapter 20 can serve `docs/` with Pages, but be careful not to publish internal notes along with it.

## License: no file means all rights reserved

Many GitHub repos omit LICENSE. Without one, default copyright applies: nobody may legally copy, modify, or distribute the code, even though it is public. If you want others to use it, choose:

- **MIT**: most permissive, keep the copyright notice; common for small projects.
- **Apache-2.0**: permissive, adds an explicit patent grant.
- **GPL-3.0**: derivative works must stay open; harder to combine with proprietary code.

On GitHub click **Add file → Create new file**, name it `LICENSE`, and use "Choose a license template" to generate MIT. Commit as `docs: add MIT license`. This is not legal advice; company projects go through legal.

## Check the rendered result

After pushing, refresh the repo home and confirm:

- the README renders and code blocks are intact;
- relative links open the right files;
- images load.

GitHub Markdown has limited HTML support; complex `<div>` layouts are pointless. Tables, lists, code, and quotes are enough. Copy the example commands into a clean directory and run them rather than writing "should work".

## Where beginners get burned

- **A README with only a title**: the repo looks abandoned.
- **Wrong commands or missing dependencies**: first impression gone.
- **Screenshots via absolute local paths**: broken images on GitHub.
- **Mismatched case in links**: works locally, 404 on GitHub.
- **Secrets or internal addresses in the README**: public means public.
- **README drifting from reality**: features removed, docs still mention them. Update README in the same change.

## Docs folder and Pages

Chapter 20 can publish `docs/` with Pages. If `docs/` is your public documentation site, keep internal notes, drafts, and customer data out. If `docs/` is internal repo documentation, point Pages at the root or a separate `site/` folder. Safest layout:

```text
my-site/
├── index.html          # Pages home
├── docs/               # repo docs (not published)
└── site/               # optional site source
```

Do not stack badges. Build status, license, and latest Release are enough; everything else goes in the body. Compress images: homepage screenshots are often 1–2 MB PNG; WebP usually brings them under 200 KB with much faster loading. Redact personal data, browser bookmarks, and internal addresses from screenshots.

## Two common questions

**Should README commands pin versions?** Yes, especially Node, Python, and Actions. `node 22` is reproducible where "latest" is not; `actions/checkout@v7` is stable where `@main` is not.

**Docs in `docs/` or Wiki?** Code-related docs belong in the repo so they version and review with code; Wiki suits long-lived notes that should not track code versions. Pages can serve `docs/`, but confirm no internal content sits there.

## Two things to remember

1. README answers what, how to run, what exists, where to read more; commands must copy-run.
2. Public repos should have a LICENSE; without one, all rights are reserved by default.

## Next chapter

[Chapter 16: Record problems in an Issue instead of shouting in chat →](16-issues.md)

**Exercise**: [Exercise 1: Create your first repository](../exercises/exercise-1-create-repo.md) (Add a README while doing it; Chapter 16 starts using Issues.)

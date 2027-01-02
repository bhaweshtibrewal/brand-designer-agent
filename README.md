<div align="center">

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/header-dark.png">
  <img src="assets/header-light.png" alt="Brand Designer Agent: Give three colours and one sentence, get brand images in every size you post. A free, open-source AI agent by Bhawesh Tibrewal." width="100%">
</picture>

# Brand Designer: look like a real brand everywhere you post

AI brand design agent: an AI agent skill for Claude, ChatGPT and Gemini. Works in Claude Code, Codex, Cursor and GitHub Copilot too.

<h3>Give three colours and one sentence, get brand images in every size you post.</h3>

<a href="LICENSE"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/badge-licence-dark.svg"><img src="assets/badge-licence-light.svg" alt="Licence: APACHE-2.0" height="30"></picture></a> <a href="CHANGELOG.md"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/badge-version-dark.svg"><img src="assets/badge-version-light.svg" alt="Version: 0.5.2" height="30"></picture></a> <a href="https://www.npmjs.com/package/bhaweshtibrewal-crew"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/badge-mcp-dark.svg"><img src="assets/badge-mcp-light.svg" alt="Mcp: ON NPM" height="30"></picture></a> <a href="https://bhaweshtibrewal.com/ai-agents/brand-designer-agent/"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/badge-site-dark.svg"><img src="assets/badge-site-light.svg" alt="Website of the crew" height="30"></picture></a>

<h3><a href="#quick-install">Install</a> &nbsp;·&nbsp; <a href="https://github.com/bhaweshtibrewal/ai-agents">The whole AI crew</a></h3>

<p><picture><source media="(max-width: 600px)" srcset="assets/demo-phone.svg"><img src="assets/demo.svg" alt="From the worked example: three colours and one sentence for an invented tide app become seven images, each with its size, headline size on a phone and contrast." width="100%"></picture></p>

</div>

**Brand Designer Agent** is a free, open-source AI agent skill. It makes link previews, covers, banners, thumbnails and post images from your colours and one sentence, at the size each platform wants. It also checks the images you already have. It works in any agent that loads the open Agent Skills format: Claude Code and the Claude apps, ChatGPT, Gemini, Codex, Cursor, GitHub Copilot and local agents (see [Use it with](#use-it-with)). An `AGENTS.md` copy covers other coding agents.

<img src="examples/kit-board.png" alt="Six images made by the script for the invented app Tidecount: link preview, X header, LinkedIn banner and portrait post in light, dark and accent looks" width="100%">

## What it does

<h3>Too small to read on a phone</h3>

<img align="right" src="assets/row-1.svg" alt="Too small to read on a phone: quoted from the worked example" width="470">

A sentence that is too long for a banner fails before you post it.

<br clear="all">

<h3>The wrong size is caught</h3>

<img align="right" src="assets/row-2.svg" alt="The wrong size is caught: a captured run" width="470">

An image you already have is measured against what the platform wants.

<br clear="all">

<h3>Light grey text fails</h3>

<img align="right" src="assets/row-3.svg" alt="Light grey text fails: a captured run" width="470">

It computes the contrast ratio and says pass or fail against the 4.5 to 1 rule.

<br clear="all">

<h3>A series gets a contact sheet</h3>

<img align="right" src="assets/row-4.svg" alt="A series gets a contact sheet: quoted from the worked example" width="470">

Covers are viewed side by side, so two that repeat a layout are caught before they ship.

<br clear="all">

**What it won't do:** inventing a new brand look (use the [Brand Lead Agent](https://github.com/bhaweshtibrewal/brand-lead-agent)) or judging the finished files (use the [Design QA Reviewer Agent](https://github.com/bhaweshtibrewal/design-qa-reviewer-agent)).

<details>
<summary><b>Everything it does, in full</b></summary>

1. **First set.** `make_assets.py` makes eight kinds of images in a light, dark and accent look from your colours and one sentence.
2. **Phone check.** It measures the headline as a phone shows it and refuses one that is too small.
3. **Contrast.** It computes it and names the nearest ink that works.
4. **Any other file.** `asset_check.py` checks size, weight and contrast and builds a contact sheet for a series.
5. **Sizes with their source.** The table says which sizes were read on the platform's own page and which were not.
6. **Carousels, print, icons and figures** have their own short guides.
7. **What we leave out:** coloured edge strips, glow, trend effects and small text, unless your brand has them.

It never changes your logo, never invents the words and never uploads anything.

</details>

<details>
<summary><b>Repeat the runs on this page</b></summary>

Every terminal on this page is a captured run of the files in this repo. Nothing in it was edited, long lines are only
wrapped. To repeat them:

```bash
git clone https://github.com/bhaweshtibrewal/brand-designer-agent
cd brand-designer-agent/examples
python3 ../skills/brand-designer-agent/scripts/asset_check.py check li-square.png --platform linkedin-post-portrait
python3 ../skills/brand-designer-agent/scripts/asset_check.py contrast "#9AA0A6" "#FFFFFF"
```

</details>

## Quick install

```bash
npx skills add bhaweshtibrewal/brand-designer-agent
```

It works as a Claude skill and a Claude Code plugin. The routes for ChatGPT, Gemini, Codex, Cursor, GitHub Copilot
and local agents are under [Use it with](#use-it-with). Every install route is under [Install](#install).

## Use it over MCP

Load this agent, or the whole AI crew, into any MCP client (Claude Code, Claude Desktop, Cursor, Codex,
Gemini CLI and more) with the free local MCP server [bhaweshtibrewal-crew](https://github.com/bhaweshtibrewal/bhaweshtibrewal-crew).
It runs on your own machine and checks every file against the hub catalogue.

```bash
# this agent only
claude mcp add brand-designer -- npx -y bhaweshtibrewal-crew --only brand-designer-agent
# the whole crew
claude mcp add crew -- npx -y bhaweshtibrewal-crew
```

Setup lines for other clients are in the [MCP server README](https://github.com/bhaweshtibrewal/bhaweshtibrewal-crew#readme).

<details>
<summary><b>First run, how it works and the rules it follows</b></summary>

## First run

You get a first result from what you paste, before any question. Then the skill reads `.crew/profile.md` (shared by every
crew member) and `.crew/brand-designer-agent.md` if they exist, asks at most 3 short questions with defaults and offers to save the
answers. Skip any question, or say "reconfigure" later. No secrets are stored.

## How it works

1. The skill is one folder: `skills/brand-designer-agent/SKILL.md` plus 6 reference files, a JSON size table and one standard-library script that load only when a step needs them.
2. The agent loads it when a request matches the skill's description, or when it is asked for by name.
3. It follows the written workflow step by step and asks only for what is missing.
4. The skill is Markdown and small standard-library Python scripts. PNG files need a Chrome, Chromium or Edge that is already there. No background process and no account.

## Rules it follows

From `SKILL.md`, word for word:

- Only the brand's colours, fonts and marks. Never redraw or stretch the logo: place the file.
- The words exactly as given. A claim with a number needs a source: ask once.
- Open every file you hand over. A script cannot see ugly.
- Upload nothing. The user posts.

</details>

<details>
<summary><b>When to use it and example prompts</b></summary>

## When to use it

The skill loads when a request looks like one of these:

- "Make a cover for this article."
- "Export the launch banners for LinkedIn, X and YouTube with the new tagline."
- "We need a dark version of the link preview image."
- "Rebuild the logo pack and app icons from the master files."
- "Draw a simple figure that shows how the handover works, for the docs."
- "Resize this post image for Instagram and keep the text out of the crop."
- "Make a YouTube thumbnail and an Open Graph image for this post."
- "Prepare this flyer for print with bleed and a QR code."

## Example prompts

```text
Make a 2400x1260 cover for the article "How we cut build time in half". Use our brand file in docs/brand.md.

Export our new tagline on the LinkedIn banner, the X header and the YouTube banner. Keep the words out of every crop.

Make a dark version of our link preview image and check the contrast.

Prepare our A5 event flyer for print: 3 mm bleed, a spec sheet and a QR code that points at a short link.

Export this carousel as a PDF and as numbered single images for the image-only platforms, with a slide map for the thread.
```

</details>

<details>
<summary><b>What it does not do</b></summary>

## What the script does not do

`make_assets.py` draws no logo and installs nothing. PNG files need a Chrome, Chromium or Edge that is already on your computer. Without one
you get HTML files to screenshot. Words stay clear of profile photos and crops.

</details>

<details>
<summary><b>Use it with Claude, ChatGPT, Gemini, Codex, Cursor, GitHub Copilot and local agents</b></summary>

## Use it with

Brand Designer Agent is one folder in the open Agent Skills format (`skills/brand-designer-agent/SKILL.md`), so any agent that loads that format can use it as a skill. The routes below follow each tool's own docs. This repo's CI checks the format with the Agent Skills validator.

| Where | How to add it | Docs |
|---|---|---|
| Claude Code | Run `/plugin marketplace add bhaweshtibrewal/ai-agents` then `/plugin install brand-designer-agent@bhaweshtibrewal` or copy `skills/brand-designer-agent/` into `~/.claude/skills/` | [Skills](https://code.claude.com/docs/en/skills) |
| Claude apps (web, desktop, mobile) | Zip `skills/brand-designer-agent/` and upload it as a skill, with code execution on | [Using skills](https://support.claude.com/en/articles/12512180-using-skills-in-claude) |
| Claude API | Upload the folder with the Skills API (`/v1/skills`) | [Agent Skills](https://platform.claude.com/docs/en/agents-and-tools/agent-skills/overview) |
| ChatGPT (Business, Enterprise, Healthcare and Edu) | Skills, then Add, then Upload from your computer | [Skills in ChatGPT](https://help.openai.com/en/articles/20001066-skills-in-chatgpt) |
| ChatGPT (other plans) | Add `SKILL.md` to a Project (or as a skill where your plan has them) and ask it to follow the file | n/a |
| Gemini app (web, Mac, mobile; 18 or over) | Upload `SKILL.md`, the folder or a `.zip` of it on the Skills page | [Skills for Gemini Apps](https://support.google.com/gemini/answer/17094296) |
| Codex (CLI, IDE extension, app) | Copy the folder into `.agents/skills/` in the repo or `~/.agents/skills/` | [Codex skills](https://learn.chatgpt.com/docs/build-skills) |
| Antigravity and Gemini CLI | Copy the folder into `.agents/skills/` in the workspace or `~/.agents/skills/` | [Antigravity skills](https://antigravity.google/docs/skills), [Gemini CLI skills](https://geminicli.com/docs/cli/skills/) |
| Cursor (now Grok Build) | Copy the folder into `.agents/skills/` or `~/.cursor/skills/` | [Skills](https://docs.grok.com/build/agents-window/skills) |
| GitHub Copilot (VS Code, CLI, cloud agent, JetBrains) | Copy the folder into `.github/skills/`, `.agents/skills/` or `~/.copilot/skills/` | [About agent skills](https://docs.github.com/en/copilot/concepts/agents/about-agent-skills) |
| Windsurf (now Devin Desktop) | Copy the folder into `.agents/skills/` or `~/.agents/skills/` | [Skills](https://docs.devin.ai/desktop/cascade/skills) |
| OpenCode, goose and other local agents | Copy the folder into `.agents/skills/` or `~/.agents/skills/`; on a local model run `ollama launch opencode` | [OpenCode skills](https://opencode.ai/docs/skills/), [goose skills](https://goose-docs.ai/docs/guides/context-engineering/using-skills), [Ollama](https://docs.ollama.com/integrations) |
| Any other agent | Point it at `AGENTS.md`, or paste `SKILL.md` into its instructions | [AGENTS.md](https://agents.md) |

One copy into the shared `.agents/skills/` folder serves Codex, Antigravity, Gemini CLI, GitHub Copilot, Devin Desktop, OpenCode and goose:

```bash
git clone https://github.com/bhaweshtibrewal/brand-designer-agent
mkdir -p ~/.agents/skills && cp -R brand-designer-agent/skills/brand-designer-agent ~/.agents/skills/
```

Helper scripts run only where the agent can run code. The Gemini app and the Claude API give them no internet access.

</details>

<details>
<summary><b>FAQ</b></summary>

## FAQ

### What is Brand Designer Agent?

Brand Designer Agent is a free, open-source AI agent skill published as part of Bhawesh Tibrewal's AI Crew. It turns a design brief into on-brand covers, banners, post images, link previews, kit exports and figures at exact platform sizes, checked by eye.

### Is Brand Designer Agent a Claude skill?

Yes. Brand Designer Agent is a Claude skill in the open Agent Skills format: Claude Code, the Claude apps and the Claude API all load `SKILL.md` folders. It also installs as a Claude Code plugin from the crew marketplace.

### Does Brand Designer Agent work with ChatGPT and Gemini?

Yes. ChatGPT Business, Enterprise, Healthcare and Edu workspaces can upload it as a skill. The Gemini app (web, Mac and mobile, signed in, 18 or over) takes a `SKILL.md`, folder or `.zip` upload. On other ChatGPT plans, add `SKILL.md` to a Project (or as a skill where your plan has them) and ask it to follow the file. Every route is under [Use it with](#use-it-with).

### Does Brand Designer Agent work with Codex, Cursor, GitHub Copilot or Gemini CLI?

Yes. Each of them loads Agent Skills folders, per its own docs. Copy `skills/brand-designer-agent/` into `.agents/skills/` in your project, or into `~/.agents/skills/` for every project. Cursor is now called Grok Build, and Gemini CLI is being replaced by Antigravity, which reads the same folder. Any other coding agent can follow `AGENTS.md`.

### Can Brand Designer Agent run with a local model?

Yes, through a local agent that loads skills, such as OpenCode or goose. Copy the folder into `~/.agents/skills/`, then start the agent on a local model, for example with `ollama launch opencode`.

### How is Brand Designer Agent installed?

Run `npx skills add bhaweshtibrewal/brand-designer-agent`. The other routes are under [Install](#install): the Claude Code plugin marketplace, a manual copy or `AGENTS.md`.

### Is Brand Designer Agent free?

Yes. It is licensed under Apache-2.0, so it can be used, changed and shared, in commercial work too.

</details>

<details>
<summary><b>Every install route</b></summary>

## Install

### 1. From the crew marketplace (all agents)

```text
/plugin marketplace add bhaweshtibrewal/ai-agents
/plugin install brand-designer-agent@bhaweshtibrewal
```

### 2. From this repo alone

```text
/plugin marketplace add bhaweshtibrewal/brand-designer-agent
/plugin install brand-designer-agent@brand-designer-agent
```

### 3. `npx skills add`

```bash
npx skills add bhaweshtibrewal/brand-designer-agent
```

### 4. Manual copy

```bash
git clone https://github.com/bhaweshtibrewal/brand-designer-agent
cp -R brand-designer-agent/skills/brand-designer-agent ~/.claude/skills/
```

For one project only, copy into `<project>/.claude/skills/` instead.

### 5. Codex, Gemini CLI, Cursor, Copilot and other agents

Copy `skills/brand-designer-agent/` into `.agents/skills/` (one project) or `~/.agents/skills/` (all projects). The route for each
tool is under [Use it with](#use-it-with). An agent that does not load skills can follow `AGENTS.md`.

Installer commands change between versions. If one fails, check it against your tool's docs.

</details>

<details>
<summary><b>Repo layout and checks</b></summary>

## Repo layout

```text
skills/brand-designer-agent/SKILL.md          the workflow (Agent Skills format)
skills/brand-designer-agent/references/   playbooks, templates and checklists the skill loads on demand
AGENTS.md                         the same workflow for other agents
tools/check_repo.py               lint: leaks, ids, contact details, house style
.claude-plugin/plugin.json        plugin manifest
.claude-plugin/marketplace.json   single-plugin marketplace
.github/workflows/check.yml       CI: lint, skill format check, gitleaks
CHANGELOG.md                      release notes
assets/                           header, demo and social preview images
llms.txt                          a short map of this repo for coding agents
CITATION.cff                      how to cite this repo
.github/repo-meta.json            GitHub description and topics
```

## Checking the repo

```bash
export CHECK_BANNED_WORDS=path/to/banned-words.txt   # your own private list, one word per line, never committed
python3 tools/check_repo.py --generic   # --generic: the video-study checks (post ids, view counts, captions) are off
gitleaks detect --source .
pip install skills-ref && agentskills validate skills/brand-designer-agent   # the skills-ref package installs agentskills
```

In CI the word list comes from the `CHECK_BANNED_WORDS` repo secret (the words themselves, one per line) and the
allow list from the `CHECK_ALLOW_PATTERNS` repo secret (one pattern per line).

</details>

## Make this agent better

Did it get something wrong? You can help from your browser. No terminal and no setup.

- **Tell us what went wrong:** [open the form](https://github.com/bhaweshtibrewal/brand-designer-agent/issues/new?template=agent-got-it-wrong.yml&agent=Brand%20Designer%20Agent). It asks three things: what you asked, what came back and what you expected.
- **Fix the words yourself:** [open this agent's text](https://github.com/bhaweshtibrewal/brand-designer-agent/edit/main/skills/brand-designer-agent/SKILL.md), change it and press the green button. GitHub makes
  your own copy and the pull request.
- **Suggest an agent we do not have:** [open the form](https://github.com/bhaweshtibrewal/ai-agents/issues/new?template=request-an-agent.yml).

Every report gets an answer or a fix within 15 days. [How it works, in one page](https://github.com/bhaweshtibrewal/ai-agents/blob/main/CONTRIBUTING.md).

## About the maker

Built by **Bhawesh Tibrewal**, an AI entrepreneur helping the world adapt to AI. His ventures:

- **[Xtarvrse](https://xtarvrse.com)**: starts and runs AI companies, one for each problem people face with AI.
- **[Quayutec](https://quayutec.com)**: one room where AI agents, tools and people work together.
- **[Xtarwall](https://xtarwall.com)**: agentic security for everything you ship.

Want help getting more from this skill, or a version tuned to your team? Connect with Bhawesh on
[LinkedIn](https://www.linkedin.com/in/bhaweshtibrewal), [GitHub](https://github.com/bhaweshtibrewal) or
[bhaweshtibrewal.com](https://bhaweshtibrewal.com).

## Licence

Apache License 2.0. See `LICENSE` and `NOTICE`. To cite this repo, use `CITATION.cff`.

Brand Designer Agent, Copyright 2026 Bhawesh Tibrewal.

> **See every agent in Bhawesh Tibrewal's AI Crew:** [the crew hub](https://github.com/bhaweshtibrewal/ai-agents) · [the website with every agent](https://bhaweshtibrewal.com/ai-agents/)

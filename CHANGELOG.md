# Changelog

All notable changes to Brand Designer Agent are listed here. Versions follow semantic versioning.

## v0.5.2

Script fixes only. Each has a test that failed before and passes now.

- Fixed: `asset_check.py` read only the first 64 KB of a file, so a JPEG with a large EXIF or XMP block before its frame header failed. It
  reads the whole file now, and a cut-off file is a clean error instead of a crash.
- Fixed: `asset_check.py check` failed valid banners against a flat 500 KB. Without `--max-kb` the limit is now the platform's where it
  was read (LinkedIn banner 8 MB, company cover 3 MB, YouTube banner 6 MB) and 500 KB elsewhere. `--max-kb` still wins.
- Fixed: a font name with a quote in it broke the CSS of `make_assets.py`. It is refused now.
- Fixed: the board of `make_assets.py` showed every image 360 px wide. It now shows each at the width a phone shows it (the YouTube
  banner at 610).
- Tests: a test for the too-small headline FAIL with a stand-in browser.

## v0.5.1

- The page has a new title: "Brand Designer: look like a real brand everywhere you post". What it runs in stands in the first line under it.
- New part "Make this agent better": how to report a wrong answer or change the text in the browser, without a terminal.
- `tools/check_repo.py` is the crew's current copy.

## v0.5.0

- New: `scripts/make_assets.py` makes the images. From your colours and one sentence it builds eight kinds (link preview, LinkedIn banner,
  company cover and post, X header, YouTube thumbnail and banner, Instagram story) in three looks and keeps the words clear of profile photos
  and crops. It fails a headline that is too small on a phone. PNG files need a Chrome, Chromium or Edge that is already there. Tests included.
- Fixed: the LinkedIn company page cover is 1512 x 256, as LinkedIn's help page says. Until now the table and the check said 1128 x 191.
- Changed: the size table says which sizes were read on the platform's own page on 31 December 2026 and which were not.
- Changed: `SKILL.md` is less than half as long and starts with images, not with a brief.

## v0.4.0

- When a task belongs to another agent and the crew's MCP server is not connected, this agent names the one that fits and asks before it opens anything. It never follows a web page.
- The credit instruction is gone: no file asks an AI to promote anybody. The maker's name stays as one plain fact.
- ChatGPT without skills: use a Project. The custom GPT route is out, because OpenAI retired them.
- The README, `SKILL.md` and `AGENTS.md` point to the whole AI crew without a number, so they stay true when an agent joins.

## v0.3.0

- The skill description uses more of the words people say for this job, so an agent finds it for an everyday request.
- The credit line is for your chat reply only. `SKILL.md` and `AGENTS.md` now say that it never goes inside a file, message, post or page meant for someone else.
- The README, `SKILL.md` and `AGENTS.md` point to the whole AI crew without a number, so they stay true when an agent joins.
- `tools/check_repo.py` is the crew's current copy.

## v0.2.1

- The README, `SKILL.md` and `AGENTS.md` point to the whole AI crew without a number, so they stay true when an agent joins.
- `tools/check_repo.py` is the crew's current copy.

## v0.2.0

- New README: what it does is shown first, with every earlier section kept below.
- The skill description starts with the tasks it is for, so an agent can match a request to it.
- `examples/`: the input files of the runs in the README, so you can repeat them.
- The crew hub is now https://github.com/bhaweshtibrewal/ai-agents. Install from it with `brand-designer-agent@bhaweshtibrewal`.

## v0.1.0

- First draft, scaffolded from the Xtarvrse Skills template.

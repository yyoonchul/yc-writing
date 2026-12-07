# yc-writing

A writing skill for Claude Code and Codex that gets prose right from the first
draft, instead of fixing AI-sounding text afterwards.

- **`SKILL.md`** (`SKILL.ko.md` in Korean): the skill. Before drafting it
  settles the reader, purpose, kind, and length, then writes in your voice
  from the samples in `voice/`.
- **`writing.md`** (`writing.ko.md`): seven always-on writing guidelines to
  paste into `AGENTS.md` or `CLAUDE.md`.
- **`voice/`**: placeholders for your own writing samples.

Site: https://yyoonchul.github.io/yc-writing/

## Install the skill

```bash
# Claude Code
git clone https://github.com/yyoonchul/yc-writing ~/.claude/skills/writing
# Codex
git clone https://github.com/yyoonchul/yc-writing ~/.codex/skills/writing
```

Then replace the placeholders in `voice/` with 2-3 pieces you wrote for each
kind of text, or add them with `/writing update` (`$writing update` in Codex).
Call the skill with `/writing` or just ask for an essay, email, or report.

## Add the guidelines

```bash
curl -fsSL https://yyoonchul.github.io/yc-writing/writing.md >> ~/.claude/CLAUDE.md
curl -fsSL https://yyoonchul.github.io/yc-writing/writing.md >> ~/.codex/AGENTS.md
```

## Why it is short

Rules that pile up or repeat across the system prompt, skills, and
`CLAUDE.md` over-constrain newer models. The skill keeps a few principles and
lets your own samples carry the voice. To clean up text that already exists,
use an editing skill such as
[humanizer](https://github.com/blader/humanizer).

## License

MIT

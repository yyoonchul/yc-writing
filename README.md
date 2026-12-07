# yc-writing: a writing skill for Claude Code and Codex

**yc-writing** is an [Agent Skill](https://agentskills.io) for Claude Code and
OpenAI Codex that writes prose a person will read (essays, blog posts,
reports, applications, emails, announcements) from the first draft, in your
own voice. Instead of fixing AI-sounding text afterwards, it decides who the
text is for before it writes.

Site: https://yyoonchul.github.io/yc-writing/

## Install

```bash
# Claude Code
git clone https://github.com/yyoonchul/yc-writing ~/.claude/skills/writing

# Codex
git clone https://github.com/yyoonchul/yc-writing ~/.codex/skills/writing
```

## Use

- Call `/writing` in Claude Code or `$writing` in Codex, or just ask for an
  essay, an email, or a report. The skill also triggers on its own.
- Add your own finished writing to `voice/` with `/writing update`. Two or
  three pieces per kind of text are enough.

## How it works

1. **Settle** the reader, purpose, kind (explain, argue, record, ask), and
   length. It asks only for what it cannot infer.
2. **Match your voice** from the samples in `voice/`. Samples outweigh every
   other rule.
3. **Draft** with ten plain principles: lead with the point, be specific,
   size claims to evidence, use plain words, vary the rhythm, do not
   fabricate, and a few more.
4. **Reread** once as the reader and fix only what fails.

## FAQ

**How is this different from humanizer?**
[humanizer](https://github.com/blader/humanizer) edits text that already
exists. yc-writing is for drafting. Use both: this one to write, humanizer to
polish.

**Why so few rules?**
Rules that pile up across the system prompt, skills, and `CLAUDE.md`
over-constrain newer models. Your own samples carry the voice better than a
list of banned words.

**Does it work in Korean?**
Yes. `SKILL.ko.md` is the Korean version, and the skill writes in whatever
language you write in.

**What should go in `voice/`?**
Text you wrote, or an AI draft you edited and sent yourself. See
[voice/README.md](voice/README.md). Keep personal samples out of public forks.

## Files

| Path | What it is |
| --- | --- |
| `SKILL.md`, `SKILL.ko.md` | The skill, in English and Korean |
| `references/update.md` | Steps for `/writing update` |
| `scripts/add_voice.py` | Adds a piece to a `voice/` file |
| `agents/openai.yaml` | Codex metadata (implicit invocation on) |
| `voice/` | Placeholders for your writing samples |
| `llms.txt` | Summary for LLMs and answer engines |

## License

MIT

Icons from [Phosphor Icons](https://phosphoricons.com) (MIT).

# Human Writing

A skill that helps AI write like a person with something to say. It gives writing rules, a pattern reference, and a small checker script (Python 3, no dependencies).

## Install
- Claude Code: `git clone https://github.com/fumaly/human-writing ~/.claude/skills/human-writing`
- Claude app: upload `human-writing.skill` where you manage skills.
- Other assistants: paste `SKILL.md` and `references/patterns.md` into the system prompt.

## Download
On GitHub, choose Code, then Download ZIP. If you install from the ZIP by hand, name the folder `human-writing`.

## What is inside
- `SKILL.md`: the writing rules
- `references/patterns.md`: patterns to catch
- `scripts/check.py`: the checker

## Check a draft
    python scripts/check.py draft.md

The checker is English only and matches patterns. It can't judge whether the text is true or useful.

## Credit and license
Adapted from [Wikipedia:Signs of AI writing](https://en.wikipedia.org/wiki/Wikipedia:Signs_of_AI_writing) by Wikipedia contributors. Changes: condensed, rewritten as writing instructions, checker added. Licensed [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Not endorsed by Wikipedia or the Wikimedia Foundation.

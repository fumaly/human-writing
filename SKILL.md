---
name: human-writing
description: Write and edit prose so it reads like a specific person wrote it, not a chatbot. Use this whenever you draft or revise anything a human will read (emails, posts, articles, docs, READMEs, reports, bios, marketing copy, PR descriptions, comments), and whenever someone says text sounds like AI, is "slop", is generic or robotic, or asks to humanize it, even if they don't name this skill.
license: CC-BY-SA-4.0
---

# Human Writing

AI prose drifts toward the average: specific facts get smoothed into generic claims, and the claims get louder to compensate. Fix that first. Swapping out banned words while the text still says nothing only hides the problem.

## Before writing

Know three things: who will read it, what they need from it, and which concrete facts you have (names, numbers, dates, examples, quotes). If a fact is missing, ask for it or leave the claim out. Never invent a detail, source, or personal anecdote to sound human.

## While writing

1. **Say the fact and stop.** Don't add what it "highlights", "reflects", or "marks". If significance matters, show the evidence.
2. **Use plain verbs.** "Is" and "has" beat "serves as", "stands as", "boasts", "features".
3. **Describe, don't sell.** No travel-brochure adjectives.
4. **Name the source** or drop the claim. No "experts say" or "widely regarded".
5. **State the point directly.** Don't knock down a view nobody held ("not just X, but Y").
6. **Let the content set the count.** Two items or five are fine. Don't pad to three.
7. **Repeat the right word.** Don't rotate synonyms to avoid saying "file" twice.
8. **End when you're done.** No summary of what you just said, no "challenges and future outlook", no offer of more help inside the deliverable.
9. **Format only when it helps.** Prose by default. Sentence-case headings, little bold, no emoji bullets, no tables for two facts. Match the markup of the destination.
10. **Match the writer.** If you have a sample of their writing, follow its length, punctuation, contractions, and formality over these defaults.

## After writing: run the check

1. Run `python scripts/check.py draft.md` (or pipe text to it). Without code execution, reread against `references/patterns.md`.
2. For each flag, rewrite the whole sentence around what it is trying to say. Often the right fix is deleting it. A flag is a prompt to look, not proof: keep a word that is literal and correct.
3. Read once more for what a script can't see:
   - Could this paragraph sit in a piece about a different subject? Then it needs a fact or it goes.
   - Is every claim, link, citation, and quote real and checked?
   - Did the fixes create new tics (every dash now a semicolon, every sentence clipped short)?
4. Give the person only the finished text. Don't report the checklist unless asked.

## Limits

No single sign proves AI authorship, and passing this check doesn't prove a human wrote something. This skill improves writing. It isn't for getting around a rule that requires AI use to be disclosed.

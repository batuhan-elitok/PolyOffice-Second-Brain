---
name: humanize
description: "/humanize — Rewrite given text into natural human prose, or draft new copy without AI cliches (English & Turkish)."
---

# /humanize

Copy this folder into `~/.agents/skills/humanize/` (or your client's skills directory) to trigger `/humanize` in any chat.

## Modes

1. **Rewrite mode:** When the user provides existing text or points to a previous draft, rewrite it into clear, natural prose without altering facts, numbers, dates, or technical terms. Output the cleaned text directly without extra preamble.
2. **Draft mode:** When the user asks for new text (report, PR description, email, announcement, README, summary), write it from scratch with natural human rhythm.

## AI Patterns to Remove

- **Negated parallelism:** Avoid *"It's not just X, it's Y"* / *"Sadece X değil, aynı zamanda Y"*.
- **Forced Rule of Three:** Do not pad every sentence with three adjectives or three examples just for symmetry.
- **Empty participial tails:** Cut trailing filler like *"...highlighting the importance of..."* or *"...vurgulayarak..."*.
- **Inflated buzzwords:** Remove *delve, tapestry, testament, pivotal, landscape, vibrant, leverage, game-changer* / *çığır açan, ezber bozan, dönüm noktası, bütünsel, sinerji, vazgeçilmez*.
- **Translationese (TR):** Avoid *"Günümüzün hızla değişen dünyasında..."*, *"bir sonraki seviyeye taşımak"*, *"gelin yakından bakalım"*, and chained robotic transitions (*Bununla birlikte, Öte yandan, Dolayısıyla, Sonuç olarak*). Put percent signs first in Turkish (`%50`).
- **Chatbot residue:** Skip *"Sure! Here is..."*, *"Great question!"*, forced *"Challenges and Future Outlook"* endings, excessive em-dashes, random bold highlights, and unnecessary emojis.

## Writing Rhythm

- Mix short and medium sentences naturally.
- Use active voice and direct verbs (*"is / does"* instead of *"serves as / functions as"*).
- Replace vague praise with concrete numbers, file paths, or real behavior.
- Match the audience: concise and formal for official reports; direct and plain for technical docs and team updates.

## Examples

- `/humanize Rewrite this PR description so it sounds direct and concise: ...`
- `/humanize Draft a short team update moving tomorrow's meeting to 15:00`

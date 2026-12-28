---
name: quota-timer
description: "Triggers when the user sends bare 'naber' or 'hi' (with no extra task) to start a 5-hour quota window or report remaining reset time via CLI."
---

# `naber` / `hi` — 5-Hour Quota Timer & Status Check

Use this skill (and optionally pair it with a Second Brain note tagged `["naber", "hi", "quota-timer"]`) when you want a single-word trigger to start a 5-hour AI usage window or check how much time is left before reset with minimal token cost.

## Trigger Rule

- Activates **only** when the user message is standalone `naber` / `Naber` or `hi` / `Hi` with no extra question or task.
- If the message includes an actual request alongside the greeting (for example, `"hi, check the failing test"`), ignore this shortcut and handle the request normally.

## Procedure

1. Skip extra roadmap lookups or chatty greetings.
2. Run the client's quota CLI command if available (for example, `agy usage` in Antigravity).
3. Parse remaining percentage and UTC reset timestamps, then convert reset times to the user's local timezone and compute the remaining duration.
4. Reply concisely:
   - **Timer already active:** Report `"Timers active"` / `"Sayaçlar aktif"` with each active pool's remaining time, local reset clock, and remaining percentage (plus any pools still at `%100`).
   - **Timer just started:** Reply with a single short confirmation line (for example, `"Timer started — resets in 5h (~HH:MM local)."`).
   - **Live CLI unavailable:** State clearly that live quota output is unavailable in this environment and give a short acknowledgement.

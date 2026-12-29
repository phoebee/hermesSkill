---
name: handoff
description: "Compact the current conversation into a handoff document for another agent to pick up."
version: 1.0.0
platforms: [linux, macos, windows]
metadata:
  hermes:
    tags: [Productivity, Handoff, Session]
---

# Handoff

Use when the user runs `/handoff` or asks to hand the session over to a fresh agent.

Write a handoff document summarising the current conversation so a fresh agent can continue the work. Save it to the OS temporary directory (e.g. `%TEMP%` on Windows, `/tmp` elsewhere) - not the current workspace. Tell the user the full file path when done.

Include a "suggested skills" section naming which skills the next agent should load (via skill_view / `/skill-name`).

Do not duplicate content already captured in other artifacts (specs, plans, ADRs, issues, commits, diffs). Reference them by path or URL instead.

Redact any sensitive information, such as API keys, passwords, or personally identifiable information.

If the user passed arguments, treat them as a description of what the next session will focus on and tailor the doc accordingly.

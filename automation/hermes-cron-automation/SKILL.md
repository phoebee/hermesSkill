---
name: hermes-cron-automation
description: Schedule recurring tasks with Hermes cron jobs, including auto-handoff for long conversations.
triggers:
  - schedule recurring task
  - automate workflow
  - cron job
  - periodic check
  - conversation handoff automation
---

# Hermes Cron Automation

Schedule automated tasks that run in the background.

## Creating a Cron Job

```bash
hermes cron create --name <job-name> --script "<script-path>" "every <interval>" "<prompt>"
```

Example — auto-handoff when conversation approaches token limit:
```bash
hermes cron create --name auto-handoff --script "auto_handoff.sh" "every 5m" \
  "Check current session token usage. If above 28000 tokens, trigger handoff and start new session."
```

## Managing Cron Jobs

- List: `hermes cron list`
- Status: `hermes cron status`
- Run once: `hermes cron run <job-id>`
- Pause/Resume: `hermes cron pause|resume <job-id>`
- Remove: `hermes cron remove <job-id>`

## Scripts Directory

Place automation scripts in `$HOME/.hermes/scripts/`. Use relative paths when referencing in cron jobs.

```bash
mkdir -p "$HOME/.hermes/scripts"
cp my_script.sh "$HOME/.hermes/scripts/"
```

Script example (auto-handoff):
```bash
#!/bin/bash
SESSION_ID="$1"
TOKENS=$(hermes sessions get "$SESSION_ID" --json | jq '.tokens_used' 2>/dev/null)
if [ -n "$TOKENS" ] && [ "$TOKENS" -gt 28000 ]; then
    hermes sessions save --as-handoff "$SESSION_ID" >/dev/null
fi
```

## Gateway Integration

For cron jobs to fire automatically, the gateway must be running:
- Start: `hermes gateway install`
- Check status: `hermes cron status`
- Manual trigger (if gateway not running): `hermes cron tick`

Add gateway start to your launcher script if needed.

## Pitfalls
## Pitfalls
- Scripts referenced by absolute path fail — use relative paths from scripts dir
- Cron jobs run in a fresh session with no chat context — prompts must be self-contained
- Script output is injected into agent prompt; design for that
- **Vite binary caching**: First `npx vite build` or `npx vite` may fail with "not recognized" — **retry once**, the binary is installed on first use. This is transient, not a blocker.
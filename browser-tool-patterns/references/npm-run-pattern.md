# NPM Run / Dev Server Pattern

## Session-specific observation

When running `npm run dev` or `npm run <script>` as a **background** process with `notify_on_complete=true`, the command returns immediately (exit code 0) even though the dev server is still running. This is expected behavior — the script starts the server and exits, leaving the server running in the background.

## Key insight

`npm run dev` **exits** after starting the dev server. The Vite dev server itself runs as a child process that persists. This means:

1. The parent `npm` process exits → session reports `exit_code: 0`
2. The Vite server keeps running → accessible via `process(action='poll')`
3. To stop the server, you must kill the child process or the session

## Recommended pattern

```bash
npm run dev --background=true notify_on_complete=true
```

Then poll for output:
```bash
process(action='poll', session_id='...')
```

## Common pitfall

Running `npm run dev` in foreground mode (default) with `notify_on_complete=false` gives a misleading error:

> "Foreground command appears to start a long-lived server/watch process"

This is **not an error** — it's a pattern that applies to `npx` and `npm run` commands that spawn long-lived child processes. The retry pattern works: running the command a second time succeeds.

## Related patterns

- `npx` first-call transient error (same mechanism)
- Background process polling for output
- `process(action='wait')` to block until completion
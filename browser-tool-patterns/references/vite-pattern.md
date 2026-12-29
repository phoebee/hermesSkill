# Vite Dev Server Pattern

## Single-file React + Vite (Build step)

When using Vite for React:

1. `npm install` — installs dependencies
2. `npm run dev` — starts dev server at `http://localhost:4040`
3. `npm run build` — creates production bundle in `dist/`

## Key insight

Vite's `rollupOptions.input` must point to a **JS file**, not HTML. The HTML entry point is handled differently — Vite auto-detects `.html` files as entry points, but it's safer to use a JS entry.

## Common pitfall

When using Vite with a single HTML file approach, the `rollupOptions.input` should be omitted — Vite auto-detects the HTML file as the entry point.

## Best practice

For **development**: CDN + Babel standalone (no build)
For **production**: Vite build (when performance matters)
---
name: react-single-page-apps
description: Build single-page React apps with immediate standalone use, avoiding build steps when possible
---

## When to use this skill
User requests:
- Single-page React apps with immediate standalone use
- Avoiding build steps when possible
- Self-contained HTML files using CDN

## Core approach
1. **Use CDN-based HTML for immediate use** — No build step needed. Import React/ReactDOM from CDN and write inline Babel/JSX.
2. **Minimal file structure** — Just `index.html` with embedded scripts. No need for `vite`, `create-react-app`, or `webpack`.
3. **CDN sources** — Use unpkg, jsdelivr, or cdnjs for React, ReactDOM, and Babel standalone.

## Key patterns

### Pattern 1: CDN + Babel Standalone (No build)

This is the **optimal pattern** for single-file React apps with zero build step:

```html
<!DOCTYPE html>
<html>
<head>
  <meta charset="UTF-8" />
  <script src="https://unpkg.com/react@18/umd/react.development.js" crossorigin></script>
  <script src="https://unpkg.com/react-dom@18/umd/react-dom.development.js" crossorigin></script>
  <script src="https://unpkg.com/@babel/standalone/babel.min.js"></script>
</head>
<body>
  <div id="root"></div>
  <script type="text/babel">
    const { createRoot } = ReactDOM;
    const root = createRoot(document.getElementById('root'));
    root.render(<App />);
  </script>
</body>
</html>
```

### Pattern 2: Vite (When build is acceptable)

- Entry: `src/main.jsx`
- Config: `rollupOptions.input` pointing to entry file
- Port: Configurable via `--port` flag
- OutDir: `dist/`
```

### Pattern 2: Vite (When build is acceptable)
- Entry: `src/main.jsx`
- Config: `rollupOptions.input` pointing to entry file
- Port: Configurable via `--port` flag
- OutDir: `dist/`

## Common pitfalls

### ❌ Overcomplicating with build tools
Don't install `vite`, `create-react-app`, or `webpack` when a single HTML file works.

### ❌ Hardcoded CDN URLs
Use package versions that are reasonably stable. For production, pin versions.

### ❌ Ignoring entry module errors
When using Vite, ensure `rollupOptions.input` points to a JS file, not HTML.

### ✅ Quick verification
Open the HTML file directly in browser — no server needed for CDN approach.

## References
- [React CDN](https://react.dev/reference/react/cdn)
- [Babel Standalone](https://babeljs.io/repl/)
- [Vite documentation](https://vitejs.dev/)
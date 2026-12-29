---
name: react-single-page-app
description: "Build React single-page applications quickly using CDN (no build step) or Vite (with build)."
version: 1.0.0
author: Hermes Agent
tags: [react, web, frontend, mvp]
---

# React Single-Page App Setup

## Quick MVP Pattern (CDN, no build step)

**Best when:** You need something working immediately, no build pipeline needed.

**File structure:**
```
project/
├── index.html  (self-contained, open in browser)
├── src/
│ ├── App.jsx
│ ├── main.jsx
│ └── App.css
```

**CDN script block (embed in HTML):**
```html
<script src="https://unpkg.com/react@18/umd/react.development.js" crossorigin></script>
<script src="https://unpkg.com/react-dom@18/umd/react-dom.development.js" crossorigin></script>
<script src="https://unpkg.com/@babel/standalone/babel.min.js"></script>
<script type="text/babel" data-type="module">
  // React code here
</script>
```

**Key insight:** For quick MVPs, the CDN approach is fastest — no build step, just open the HTML file directly in browser. **Port 4040** is commonly requested for production-like setups — it's not the default, feels more intentional, and is easy to remember.

## Production Pattern (Vite)

**Best when:** You need a proper build pipeline, production optimization.

**File structure:**
```
project/
├── index.html
├── vite.config.js
├── package.json
└── src/
    ├── App.jsx
    ├── main.jsx
    └── App.css
```

**Setup:**
```bash
npm install vite @vitejs/plugin-react --save-dev
npx vite build
```

**Vite config:**
```js
import { defineConfig } from 'vite'
import react from '@vitejs/plugin-react'

export default defineConfig({
  plugins: [react()],
  build: {
    outDir: 'dist',
    rollupOptions: {
      input: 'src/main.jsx'  // Key: point to JS entry, not HTML
    }
  }
})
```

**Entry file (`src/main.jsx`):**
```js
import React from 'react'
import ReactDOM from 'react-dom/client'
import App from './App'

const rootElement = document.getElementById('root')
if (rootElement) {
  const root = ReactDOM.createRoot(rootElement)
  root.render(<React.StrictMode><App /></React.StrictMode>)
}
```

**Common pitfalls:**
- Vite expects entry module to be JS file — `rollupOptions.input` must point to `src/main.jsx`, not `index.html`. This causes "[UNRESOLVED_ENTRY] Cannot resolve entry module index.html"
- **Vite binary caching**: First `npx vite build` or `npx vite` may fail with "not recognized" — **retry once**, the binary is installed on first use. This is transient, not a blocker.
- **Port conflict**: If default port is in use, `npx vite` fails silently — use `--port <number>` (e.g., `--port 4040`) to explicitly set a different port
- `npm run build` fails because vite is not in package.json scripts — use `npx vite build` instead
- **Self-contained HTML**: For quick MVPs, the CDN approach in `index.html` is fastest — no build step, just open the HTML file directly in browser

## When to use which

| Pattern | When to use |
|---------|-------------|
| CDN (index.html) | MVP, prototype, one-off tool, no build needed. Self-contained, works by opening in browser directly |
| Vite | Production app, multiple components, complex routing, team project. Faster dev server, production optimization |
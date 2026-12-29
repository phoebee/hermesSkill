# Vite Entry Module Pattern

## The Issue
Vite expects the entry module to be a **JavaScript file**, not an HTML file. When `rollupOptions.input` is not explicitly set, Vite tries to use `index.html` as the entry, which causes:

```
[UNRESOLVED_ENTRY] Cannot resolve entry module index.html
```

## The Fix

Explicitly set the entry to `src/main.jsx`:

```js
// vite.config.js
import { defineConfig } from 'vite'
import react from '@vitejs/plugin-react'

export default defineConfig({
  plugins: [react()],
  build: {
    outDir: 'dist',
    rollupOptions: {
      input: 'src/main.jsx'  // ← Key: point to JS entry, not HTML
    }
  }
})
```

## Entry File (`src/main.jsx`)

```js
import React from 'react'
import ReactDOM from 'react-dom/client'
import App from './App'

const rootElement = document.getElementById('root')
if (rootElement) {
  const root = ReactDOM.createRoot(rootElement)
  root.render(
    <React.StrictMode>
      <App />
    </React.StrictMode>
  )
} else {
  console.error('Root element not found')
}
```

## Self-Contained Alternative (No Build Step)

For quick MVPs, skip Vite entirely and use CDN in `index.html`:

```html
<!DOCTYPE html>
<html>
<head><meta charset="UTF-8"><title>React App</title></head>
<body>
  <div id="root"></div>
  <script src="https://unpkg.com/react@18/umd/react.development.js" crossorigin></script>
  <script src="https://unpkg.com/react-dom@18/umd/react-dom.development.js" crossorigin></script>
  <script src="https://unpkg.com/@babel/standalone/babel.min.js"></script>
  <script type="text/babel" data-type="module">
    import '@babel/polyfill';
    const { createRoot } = ReactDOM;
    const root = createRoot(document.getElementById('root'));
    root.render(<div>Hello World</div>);
  </script>
</body>
</html>
```

## Key Takeaway

- **With Vite:** `rollupOptions.input` → `src/main.jsx` (JS file)
- **Without Vite:** Single HTML file with CDN scripts
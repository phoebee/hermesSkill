# npx transient error pattern

## Error signature

```
error during build:
  Build failed with 1 error:

  [UNRESOLVED_ENTRY] Cannot resolve entry module index.html.
```

## Cause

Vite (or other CLI tool) tries to build but the entry module path is
misconfigured. The tool correctly identifies that `index.html` is not a
valid JS entry point — this is expected.

## Fix

Update `vite.config.js` to explicitly set the entry module:

```javascript
import { defineConfig } from 'vite'
import react from '@vitejs/plugin-react'

export default defineConfig({
  plugins: [react()],
  build: {
    outDir: 'dist',
    rollupOptions: {
      input: 'src/main.jsx'  // ← Explicit entry
    }
  },
  server: {
    port: 4040,
    open: false
  }
})
```

## Root cause

Vite's default entry resolution looks for `index.html` in the root
directory. When you have a custom entry in `src/main.jsx`, you must
explicitly tell Vite where to find it.

## Related pattern

This is a common pattern for any bundler (Vite, Webpack, Rollup) when
the entry point is not the default `index.html` or `index.js`.
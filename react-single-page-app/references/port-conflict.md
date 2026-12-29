# Port Conflict Pattern

## Symptom

When running `npx vite` or `npx vite build`, the command appears to hang or fail silently with no error message. The server may not start at all.

## Root Cause

Vite defaults to port 3000. If that port is already in use (from a previous Vite server, Node.js process, or any application), Vite may fail to bind and the process exits silently, or it may start on a different port with no indication.

## Solutions

### 1. Check if port is in use
```bash
# Windows
netstat -ano | findstr :3000

# Linux/macOS
lsof -i :3000
```

### 2. Kill the process using port 3000
```bash
# Windows
taskkill /F /PID <PID>

# Linux/macOS
kill -9 <PID>
```

### 3. Use a different port (recommended)
```bash
npx vite --port 4040
npx vite --port 3001
```

### 4. Let Vite auto-select (fallback)
```bash
npx vite --strictPort=false
```

## Key insight

Port 3000 is the default, but it conflicts frequently in development environments. **Explicitly set a different port** — `--port 4040` is a good choice.

## Related patterns

- Vite binary caching: first `npx vite` may fail with "not recognized" — retry once
- Vite expects entry module to be JS file — `rollupOptions.input` must point to `src/main.jsx`, not `index.html`
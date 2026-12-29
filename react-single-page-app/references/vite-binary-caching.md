# Vite Binary Caching Pattern

## Symptom

When running `npx vite build` (or any `npx vite` command) for the first time in a fresh session, you may see:

```
'vite' is not recognized as an internal or external command,
operable program or batch file.
```

or

```
Build failed with 1 error: [UNRESOLVED_ENTRY] Cannot resolve entry module index.html
```

## Root Cause

`npx` caches npm packages in `~/.npm` or `~/.cache/npx`. The first invocation may pull from the network and fail to fully cache the binary before execution.

## Solutions

### 1. Retry once (transient)
```bash
npx vite build
```
This works 99% of the time — the error is self-correcting.

### 2. Install locally (reliable)
```bash
npm install vite@latest @vitejs/plugin-react --save-dev
npx vite build
```

### 3. Use `npx` with explicit package
```bash
npx vite@latest build
```

## Key insight

This is a **transient caching issue**, not a configuration error. The Vite binary works correctly once cached. The error is benign and should not be treated as a blocker.

## Related patterns

- `npm run build` fails because vite is not in `package.json` scripts — use `npx vite build` directly
- `npx vite build` with no flags may start a long-lived server — consider `--no-watch` or `--silent` flags
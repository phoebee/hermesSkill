---
name: hermes-troubleshooting
description: "Diagnose and fix common Hermes Agent configuration issues."
version: 1.0.0
tags: [hermes, troubleshooting, config, setup]
---

# Hermes Agent Troubleshooting

Common configuration issues and their fixes.

## Auxiliary Compression Model Context Window Too Small

**Symptom:** Error on startup or during compression: "Auxiliary compression model X has a context window of N tokens, which is below the minimum 64,000 required."

**Cause:** The configured auxiliary/compression model (e.g., Fable-MTP with 32K context) doesn't have enough context window for the compression system.

**Fix:** Disable compression for small-context models:
```bash
hermes config set auxiliary.compression.enabled false
```

Or use a different auxiliary model with ≥64K context via `hermes config set auxiliary.compression.model <model>`.

See references/auxiliary-compression-model.md for full details.

## Windows Terminal Quirks (bash vs PowerShell)

On Windows, the `terminal` tool runs commands through **bash (git-bash/MSYS)**, NOT PowerShell. This causes issues with command chaining:

```bash
# FAILS in bash — && is not a statement separator
powershell -Command "powercfg /setactive scheme_balanced && powercfg /change monitor-timeout-ac 30"

# WORKS — use semicolons for PowerShell command chains
powershell -Command "powercfg /setactive scheme_balanced; powercfg /change monitor-timeout-ac 30; powercfg /change monitor-timeout-dc 15"
```

**Error to watch for:** `'&&' is not a valid statement separator in this version.` → Use semicolons instead.
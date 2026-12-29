---
name: killfortrain
description: Check for and stop any running GPU-using processes (ComfyUI, Ollama, llama-server/Bonsai) in this stack (F:\AI / F:\AIOUTPUT) before starting a LoRA/model training run, since training needs most of the 12GB VRAM budget. Use when the user is about to train (Krea2, FLUX, SDXL, LUSTIFY, Pony, Illustrious LoRA) and asks to check/clear/free the GPU or close background processes first.
---

# Kill background GPU processes before training

This stack runs several always-launched-by-hand services that each hold VRAM on the single
12GB RTX 4070: ComfyUI, Ollama, and llama-server (Bonsai). Any of them left running competes
with a training run for VRAM — training scripts in this stack (`train_sdXL_lora.py`,
`train_flux_lora.py`, `train_krea2_lora.py`) are tuned close to the 12GB ceiling (e.g. Krea2's
documented ~11.94GB budget), so even a few GB held by a leftover process can cause an OOM or,
per CLAUDE.md's documented VRAM-contention case with Bonsai+ComfyUI, silently degrade a job to
10x+ slower instead of failing outright (100% `utilization.gpu` but low `power.draw` is the
tell for this "busy but VRAM-thrashing" state, not a real hang).

## Step 1 — Enumerate what's actually running

Don't rely on process name alone (e.g. a bare `python.exe`) — confirm what each PID actually is:

```
tasklist | grep -iE "llama|comfy|ollama|python|kohya|musubi|node|uvicorn"
netstat -ano | grep -E ":8081|:8188|:8080|:11434|:4003|:8082"
nvidia-smi --query-compute-apps=pid,process_name,used_memory --format=csv
nvidia-smi --query-gpu=memory.used,memory.total,utilization.gpu,power.draw --format=csv
```

If a `python.exe` PID's identity is ambiguous, confirm its command line before killing anything
tied to it:

```
powershell -NoProfile -Command "Get-CimInstance Win32_Process -Filter \"Name='python.exe'\" | Select-Object ProcessId,CommandLine"
```

Known processes/ports in this stack (see CLAUDE.md for full detail on each):

| Process | How to spot it | Port |
|---|---|---|
| ComfyUI | `python_embeded\python.exe ... ComfyUI\main.py` | 8188 |
| Ollama | `ollama.exe` | 11434 |
| llama-server (Bonsai) | `llama-server.exe` | 8081 |
| Open WebUI | `python.exe` under `F:\AI\OpenWebUI\venv` | 8080 |
| Bonsai/other Claude proxy (if set up) | check `claude-vs-bonsai-alias-setup` / `claude-boongd-ai-alias-setup` memory | 8082 / 4003 |

## Step 2 — Stop everything found

```powershell
Stop-Process -Id <PID> -Force -Confirm:$false -ErrorAction SilentlyContinue
```

Kill every matched PID from Step 1 (ComfyUI, Ollama, llama-server, Open WebUI, any proxy) — all
of them are safe to force-stop: none hold user documents that need a save prompt, and every one
of them is relaunched later with a documented command (ComfyUI's `run_nvidia_gpu_g_output.bat`,
llama-server's command in CLAUDE.md's Bonsai section, Open WebUI's `run_openwebui.bat`).

Only stop-and-not-restart if the user is done with a service for the session — otherwise mention
what was stopped so it can be restarted afterward.

## Step 3 — Confirm VRAM is actually freed

```powershell
Start-Sleep -Seconds 2
Get-Process | Where-Object { $_.ProcessName -match "python|ollama|llama" } | Select-Object Id,ProcessName
nvidia-smi --query-gpu=memory.used,memory.total,utilization.gpu --format=csv
```

Expect `memory.used` to drop to under ~1GB (idle desktop compositor/driver baseline) with no
matching process left in the filtered list. If VRAM is still high after all known processes are
killed, re-run the `nvidia-compute-apps` query — something not in the "known processes" table
above may be holding it.

## After training finishes

Nothing to restore automatically — restart whichever of ComfyUI/Ollama/llama-server the user
actually wants back, using each one's documented launch command in CLAUDE.md. Don't restart
services the user didn't ask to have back.
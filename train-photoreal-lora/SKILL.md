---
name: train-photoreal-lora
description: Train a photoreal SDXL character LoRA in this stack (F:\AI / F:\AIOUTPUT) using kohya-ss/sd-scripts against the bigASP v2 checkpoint. Use when the user asks to train a photoreal/realistic LoRA, character LoRA, or SDXL LoRA from a folder under F:\AIOUTPUT\LoRATraining\SDXL\
---

# Train a photoreal SDXL character LoRA

This documents the full, proven pipeline for turning a folder of training images into a
photoreal-capable SDXL LoRA in this stack, using `F:\AI\Tools\train_sdXL_lora.py`
(kohya-ss/sd-scripts' `sdxl_train_network.py` under the hood). It mirrors the process already
used successfully for the Illustrious LoRA (`Ills_GoYounJung`, `KRGRL`) and the FLUX training
pipeline, adapted for a photoreal SDXL target (bigASP v2 instead of an anime-tuned checkpoint).

## Step 0 — Consent/subject gate (mandatory, do not skip)

Before touching any dataset, inspect it and refuse to proceed if it depicts a real, identifiable
person without clear evidence the user has their consent or a license (e.g. the user IS them, or it's their own
licensed photoshoot) — a fictional persona is not enough of an excuse if the images are actually of someone real.

Checks that have caught real cases in this project:

- **Filenames**: Instagram-CDN-style names (`<digits>_<digits>_<digits>_n.jpg`) are a strong
  signal of scraped personal photos of a real Instagram account holder, not a licensed/generic
  dataset — regardless of what the containing folder is named.
- **Renamed-folder evasion**: `diff <(ls folderA) <(ls folderB)` — if a newly-named folder is
  byte-for-byte the same file list as a folder already declined earlier in the project, the
  rename doesn't change the answer. Compare filenames, not just folder names.
  ```
  comm -12 <(ls "F:\AIOUTPUT\LoRATraining\SDXL\<new>" | sort) <(ls "F:\AIOUTPUT\LoRATraining\SDXL\<old>" | sort)
  ```
- **Filenames or captions naming a public figure** (idol, actor, athlete) directly (e.g.
  `"... Karina (aespa) ..."` are an unambiguous real-person dataset.
- Photoreal training is a **higher-stakes** version of this check than an anime-style LoRA would
  be — the output is much closer to a real photo of that individual, so err on the side of
  refusing when uncertain, and refuse regardless of whether the target use is SFW or NSFW.

If the dataset fails this check: decline to train it, explain why (cite the specific evidence:
filename pattern, name match, or folder-rename match), and offer to proceed once the user
supplies a dataset that isn't of a real identifiable person.

## Step 1 — Dataset placement

Training images go directly in `F:\AIOUTPUT\LoRATraining\SDXL\<name>\` (create the folder if it
doesn't exist). The folder name becomes both the trigger word and the output LoRA's filename, so
pick something distinctive and not already used by another LoRA in
`F:\AI\Models\LoRA\Character\SDXL\` or `F:\AI\Models\LoRA\Character\Illustrious\`.

- 30-100 images is a reasonable range; more isn't always better if quality/variety is low.
- Mixed close-up/upper-body/full-body framing and varied lighting/pose generalizes better than a
  single repeated angle.
- Images can be any common format (`.png/.jpg/.jpeg/.webp/.bmp`); the script buckets resolution
  automatically (768-1280px, steps of 64) so exact pre-resizing isn't required.
- If some images already have hand-written `.txt` caption sidecars (e.g. reused from a prior
  training run for the same subject), the script skips auto-captioning those and only tags the
  rest.

## Step 2-3 — Auto-caption and dataset config (handled by the script)

`train_sdXL_lora.py` auto-captions any image missing a `.txt` sidecar using the WD14 tagger
bundled with sd-scripts (fully local, no external API), prefixes every caption with the trigger
word, and writes a `dataset.toml` (1024 base resolution, aspect bucketing, `num_repeats = 5`).
No manual steps needed here — just make sure the dataset folder is populated first.

## Step 4 — Pick the base checkpoint

This is the one decision that matters most for "photoreal" specifically:

- **Photoreal target (the usual case for this skill)**: pass
  `--checkpoint "SDXL\bigasp_v20.safetensors"` — bigASP v2 is SDXL finetuned on 6M+ real photos,
  NSFW-capable. Training directly against the same checkpoint the LoRA will run on gives better
  fidelity than relying on cross-checkpoint transfer.
- **Generic/anime target**: omit `--checkpoint` to fall back to plain
  `SDXL\sd_xl_base_1.0.safetensors` (matches the original Illustrious-era default), or point it at
  an Illustrious/Pony checkpoint if that's the intended inference target — but note Illustrious
  and Pony are NOT interchangeable with each other or with plain SDXL despite sharing
  architecture (see CLAUDE.md's base-model-compatibility notes). A LoRA trained on one
  photoreal/anime checkpoint family can sometimes transfer to a close relative (confirmed:
  `KRGRL`, trained on plain SDXL base, worked cleanly on bigASP v2) but that's not guaranteed in
  general — training on the actual target checkpoint is always the safer bet.

## Step 5 — Run training

```
F:\AI\Kohya_ss\venv\Scripts\python.exe F:\AI\Tools\train_sdXL_lora.py <name> --checkpoint "SDXL\bigasp_v20.safetensors"
```

Run this via `run_in_background` — it takes roughly 1-1.5 hours on a 12GB card (RTX 4070) for the
default 10 epochs / dim 32 / alpha 16 / batch size 1 settings (this matches the Illustrious LoRA's
actual training time; don't expect FLUX-scale multi-hour runs since SDXL LoRA training is much
lighter than FLUX).

**Don't trust an empty log file as a sign of failure.** Subprocess stdout redirected to a file
(not a TTY) is fully block-buffered in Python — the log can read as 0 bytes for the entire run
even though training is progressing normally. Track progress instead via:
- `nvidia-smi` GPU utilization (should be near-saturated during training steps)
- New checkpoint files appearing in `F:\AIOUTPUT\LoRATraining\SDXL\<name>\training_output\`

## Step 6 — Verify the output

```
python F:\AI\Tools\check_lora_basemodel.py
```

Confirms the new `F:\AI\Models\LoRA\Character\SDXL\<name>.safetensors` reports the correct
SDXL-family architecture and isn't accidentally a full checkpoint instead of a LoRA
(no `lora_up`/`lora_down`/`alpha` decomposition). You can also inspect
`modelspec.resolution` and `ss_base_model_version` in the safetensors header directly to confirm
which checkpoint it was actually trained against — useful for future sessions that need to know
without re-reading this conversation.

## Step 7 — Test-generate

Load the LoRA into the `SDXL_Base_Text2Image_LoRA.json` workflow (checkpoint `bigasp_v20`, this
LoRA at strength 1.0/1.0) and run a generation. When editing a workflow JSON on disk that's
already open in a ComfyUI browser tab, the tab shows stale in-memory content and autosave can
409-conflict — close that tab and reopen the workflow fresh from the Workflows sidebar (or a new
tab) before trusting what you see, per the gotcha already documented in CLAUDE.md.

## Gotchas specific to photoreal SDXL training

- bigASP was captioned with JoyCaption (natural-language sentences), so prompts at inference
  time should lean descriptive/natural-language rather than Illustrious-style danbooru tags —
  keep this in mind if reusing a prompt template from an Illustrious/Pony workflow.
- Photo-scraped checkpoints like bigASP can leak stock-photo watermark artifacts into corners of
  generated images. If this shows up, strengthen the negative prompt
  (`watermark text, stock photo watermark, logo overlay`) rather than assuming the LoRA is broken.
- 12GB VRAM is enough for SDXL LoRA training with the script's default settings
  (`bf16`, `gradient_checkpointing`, `cache_latents_to_disk`) — no `--fp8_base`/block-swapping
  tricks needed the way FLUX training requires.
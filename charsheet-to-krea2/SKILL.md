---
name: charsheet-to-krea2
description: Turn a small character sheet / reference-art set for ONE character into a Krea2 character LoRA in this stack (F:\AI / F:\AIOUTPUT), via a two-stage bootstrap (throwaway SDXL rough LoRA → generate a varied dataset → train Krea2). Use when the user has a folder of concept/reference images for an original character (e.g. the ZEPHYR assets in C:\ZEPHYR_Characters_assets) and wants a Krea2 LoRA of them, or says "make a Krea2 model from this character sheet". First proven on "Mira" (2026-08-28).
---

# Character sheet → Krea2 LoRA (two-stage bootstrap)

A character sheet is 5–10 images — far too few, too frontal, and too pose-uniform to train a
Krea2 LoRA directly, and Krea2 has no strong image-reference conditioning (the SDXL IPAdapter
route was tried on Mira and gave a **different person every shot** — PLUS-FACE model isn't
installed here). The fix is a two-stage bootstrap:

1. Crop the faces out of the sheet → train a **throwaway SDXL "rough" LoRA** on bigASP.
2. Use the rough LoRA (a LoRA holds identity even from ~14 crops) to **generate a varied
   dataset** — expressions, angles, framing, outfits.
3. Curate that → **train the real Krea2 LoRA** on RAW.

Worked example: Mira — 7 source assets → 14 face crops → rough LoRA → 54 generated → curated 43
→ Krea2 LoRA, epoch 10 kept, ~80–85% likeness. Total wall-clock dominated by the two trainings
(SDXL rough ~35 min, Krea2 ~ many hours at block-swap 20 on the 12GB card).

## Step 0 — Consent / subject gate (mandatory, do not skip)

Same gate as `train-photoreal-lora`. Inspect the source folder and **refuse** if it depicts a
real, identifiable person without clear evidence of consent/licence (the user IS them, their own
shoot, etc.). A fictional persona name is not enough if the images are actually of someone real.

Checks that matter here:
- **Filenames**: Instagram-CDN-style (`<digits>_<digits>_<digits>_n.jpg`) → scraped personal
  photos, decline. Creative-project names (`Mira (Episode 1 Base).png`, `Mira in cockpit.png`,
  `Mira's mecha.png`) → fine.
- **A public figure named** in a filename/caption (idol, actor) → decline.
- **Impossible-for-a-photoshoot content** (mecha cockpits, full turnaround sheets, a whole
  fictional cast with story metadata / "Episode 1" / trait sheets) + **no camera EXIF** →
  strong evidence of a synthetic OC. Mira passed on all of these.
- Photoreal training is higher-stakes than anime — err toward refusing when genuinely unsure,
  and **state your assessment + ask the user to confirm the character is their own** before the
  first training run (this was done for Mira).

If it fails: decline, cite the specific evidence, offer to proceed with a clean dataset.

## Step 1 — Face crops + spec

```
F:\AI\ComfyUI\python_embeded\python.exe F:\AI\Tools\charsheet_crops.py <Name> --source "C:/path/<Name>*"
```

Writes face crops to `F:\AIOUTPUT\LoRATraining\SDXL\<Name>_rough\`, verbatim source copies to
`F:\AIOUTPUT\Krea2TrainingStuff\<Name>\_source\`, and a stub
`F:\AIOUTPUT\LoRATraining\Krea2\<Name>_charsheet\spec.json`.

Face-only is deliberate — the rough LoRA only needs to carry the face; body/outfit/pose variety
comes from Step 3's prompts. If the sheet has genuinely good full-body panels (head visible),
hand-crop 3–5 and drop them into the `_rough` folder too — optional.

**Then edit `spec.json`** — this drives every later step:
- `identity`: one dense phrase — hair (be exact about dyed tips: *"only the last inch of the
  ends dip-dyed pale blonde"*, not "blonde ombre" — bigASP over-bleaches), eyes, skin, build,
  any distinctive marks (freckles).
- `signature_outfits`: 2–4 of the character's recurring looks, as plain noun phrases.
- `negative_extra`: things bigASP drifts toward (e.g. `grey hair, silver hair, platinum blonde
  hair` for a dark-with-light-tips character).

## Step 2 — Train the throwaway SDXL rough LoRA

Use the **`train-photoreal-lora`** skill on `<Name>_rough` (it targets bigASP v2, auto-captions
WD14, dim 32 / alpha 16, 10 epochs, ~35 min). Clear the GPU first (`killfortrain`).

```
F:\AI\Kohya_ss\venv\Scripts\python.exe F:\AI\Tools\train_sdXL_lora.py <Name>_rough --checkpoint "SDXL\bigasp_v20.safetensors"
```

Quick sanity gen (a few closeups) — it only needs to be a recognisable face, ~70–80% is fine.

## Step 3 — Generate the varied dataset

Restart ComfyUI. Then:

```
F:\AI\ComfyUI\python_embeded\python.exe F:\AI\Tools\charsheet_bootstrap_gen.py <Name>          # 40-shot main run
F:\AI\ComfyUI\python_embeded\python.exe F:\AI\Tools\charsheet_bootstrap_gen.py <Name> --topup  # +14 profile / back / expression, portrait-AR only
```

Uses `Charsheet_Gen_SDXL_Rough.json` (bigASP + `<Name>_rough` @0.9, 4x tail bypassed,
euler_ancestral/normal/32/cfg4), patching LoRA name + prompt + latent size per submit. Output →
`F:\AIOUTPUT\Output\<Name>_bootstrap\`. `--dry` prints the prompt list without queuing.

**Known bigASP artifact**: 2-panel/diptych frames on some non-portrait prompts (~15% of the
main run). The `--topup` run is portrait-AR only, which suppresses it. Curation catches the rest.

## Step 4 — Curate

```
F:\AI\ComfyUI\python_embeded\python.exe F:\AI\Tools\charsheet_curate.py <Name>
```

Builds `_contact_sheet.png` (numbered, seam-flagged) in the bootstrap folder. **Read it.** Cull:
diptych/collage frames, any where the face clearly drifts to someone else, distorted
open-mouth/tongue shots, waxy extreme close-ups. The seam flag has false positives (figure vs
flat background) and misses diagonal panels — the eyeball is the authority.

```
F:\AI\ComfyUI\python_embeded\python.exe F:\AI\Tools\charsheet_curate.py <Name> --accept "1 2 3 5 8 9 ..." 
```

Copies the chosen frames to `F:\AIOUTPUT\LoRATraining\Krea2\<Name>\`. Aim for **35–45**.

## Step 5 — Train the Krea2 LoRA

`killfortrain`, then:

```
python F:\AI\Tools\train_krea2_lora.py <Name>
```

RAW checkpoint + `HF_TOKEN` must be present (both are, on this machine). Auto-captions WD14,
trains on `raw.safetensors`, dim 16 / alpha 16, saves every 2 epochs.

- **VRAM**: needs ~11.9 GB free. If less (desktop / NVIDIA overlay / an emulator eating ~1 GB),
  run with `KREA2_BLOCKS_TO_SWAP=26` — but expect it noticeably slower (Mira at 26 was
  contended, ~8 s/it and climbing; at 20 it was fine). Better to free the VRAM.
- **Overtraining**: the script defaults to 10 epochs × num_repeats 10; `--epochs N` overrides
  it (e.g. `--epochs 16`). Mira's 16-epoch run hardened the face in late epochs, so with 16
  expect to pick an earlier checkpoint (Step 6). num_repeats is still hardcoded in the script.

## Step 6 — Epoch sweep, pick the best, clean up

```
F:\AI\ComfyUI\python_embeded\python.exe F:\AI\Tools\charsheet_epoch_test.py <Name>
```

Renders the same 2 prompts / fixed seed for each saved checkpoint → `F:\AIOUTPUT\Output\<Name>_epochtest\`.
Compare against `F:\AIOUTPUT\Krea2TrainingStuff\<Name>\_source\`. Mira: e14+ hardened the jaw/features
away from the soft reference; **e10 (4300 steps) was the sweet spot**.

Promote the winner (ComfyUI holds the target file open — `POST /free` first, or restart it):
```
curl -s -X POST -H "Sec-Fetch-Site: none" -d '{"unload_models":true}' http://127.0.0.1:8188/free
cp "F:\AIOUTPUT\LoRATraining\Krea2\<Name>\training_output\<Name>-0000NN.safetensors" "F:\AI\Models\LoRA\Character\Krea2\<Name>.safetensors"
```

Clean up:
- delete `F:\AI\Models\LoRA\Character\SDXL\<Name>_rough.safetensors` and its `training_output\`
  (disposable);
- delete the `<Name>_e*` / `<Name>_final` staged epoch copies from `Character\Krea2\`;
- keep `F:\AIOUTPUT\LoRATraining\Krea2\<Name>\training_output\` epoch checkpoints (cheap, useful);
- drop a copy of the final LoRA into `F:\AIOUTPUT\Krea2TrainingStuff\<Name>\` (repo convention);
- run `check_lora_basemodel.py` — Krea2 LoRAs report `[MISMATCH]` as a **known false positive**
  (`detected: dit_unknown`); confirm via `ss_base_model_version = krea2` in the metadata hints.
- update CLAUDE.md's "Trained Krea2 LoRAs" list.

## Reuse

The ZEPHYR set has ~10 characters with identical asset layout (Naomi, Reina, Haru Min, Zero,
Alex, Kai, …). Same steps, per character; only `spec.json` changes. Cut epochs / num_repeats
next time given what the Mira sweep showed.
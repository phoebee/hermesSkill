---
name: krea2-story-pornmaster-landscape
description: Render the standard Krea2 bedroom story (29 shots) on the pornmasterKrea2 NSFW-merged Turbo checkpoint for a named character LoRA in this stack (F:\AI / F:\AIOUTPUT), landscape (1216x832) instead of portrait. Use when the user asks for "Krea2StoryPornMasterLandscape <name>", or for the bedroom story on the pornmaster checkpoint in landscape/widescreen orientation with a specific Krea2 character (AsianGirl2, AsianGirl3, AsianGirl4, AsianGirl7, ...). For the portrait version, use Krea2StoryPornMaster.
---

# Krea2StoryPornMasterLandscape

```
cd F:\AI\Tools
.\Krea2StoryPornMasterLandscape <LoRAName> [--seed N] [--smoke 1,8,17] [--unet F] [--recipe R] [--no-wait] [--no-upscale] [--dry-run]
```

`.\\Krea2StoryPornMasterLandscape AsianGirl2` is the whole interface.

**This is `Krea2StoryPornMaster` with a different orientation, and nothing else.** Same 29
shots verbatim, same checkpoint (`pornmasterKrea2_turboV2FP8.safetensors`), same
`krea2_pornmaster` recipe (euler/simple, 20 steps, cfg 1.0), same LoRA resolution, same
engine. The two differ in exactly:

| | `Krea2StoryPornMasterLandscape` (this one) | `Krea2StoryPornMaster` |
|---|---|---|
| Size | 1216x832 | 832x1216 |
| Story template | `story_templates\krea2_bedroom20_landscape.json` | `story_templates\krea2_bedroom20.json` |
| GUI workflow | `Krea2_Raw_Text2Image_Landscape.json` | `Krea2_Raw_Text2Image.json` |
| Folder tag | `_PM_LS` | `_PM` |

The landscape story template is a straight copy of the portrait one with only `workflow`
and `size` changed — **shot text is byte-for-byte identical**, not rewritten for the wider
frame. Everything else (LoRA into `Character\Krea2\<Name>.safetensors`, `<Name>` as trigger,
seed 774411, output under `F:\AIOUTPUT\Output\`) is inherited unchanged.

## Why a separate GUI workflow file when the engine overrides size anyway

`gen_story_sequence.py` writes `spec["size"]` into `EmptyLatentImage` at submit time
regardless of what's stored on disk — the portrait workflow's own on-disk default is
already stale (1024x1024, confirmed by reading the file) and it doesn't matter, because
the story JSON always wins. So `Krea2_Raw_Text2Image_Landscape.json` is **not functionally
required** by the engine; it exists so the workflow opens with the right default size in
the ComfyUI GUI, matching this stack's convention of separate `_Portrait`/`_Landscape` GUI
files (see the SDXL Landscape/Portrait workflows in `CLAUDE.md`). It's the same node graph
as `Krea2_Raw_Text2Image.json`, `EmptyLatentImage.widgets_values` swapped to `[1216, 832, 1]`.

## Verified 2026-08-17 — `--smoke 1,8,17` on AsianGirl2, seed 774411, `--no-upscale`

All three `success`, 0 node errors. Read the base PNGs, not just the status:

| Shot | Result |
|---|---|
| 01 (arrival, clothed, "seen full body") | **crops at the waist** — a solo standing figure doesn't fit a 1216x832 frame the way it fits 832x1216. Room/lighting/likeness are otherwise correct. This is a composition mismatch from reusing portrait-written text verbatim, not a bug. |
| 08 (oral) | clean — act correct, coherent anatomy, good likeness. The wide frame comfortably fits both bodies. |
| 17 (penetration) | **clean, joint geometry reads better than the portrait version's "borderline" note** — the extra horizontal room suits a two-body composition. Not re-tested at multiple seeds; one data point. |

**Takeaway so far: landscape looks like a net win for the two-person shots (most of the
29), and a net loss for any shot framed as a single standing/full-body figure.** Shot 01 is
one instance of a pattern likely to recur on other solo "full body" shots (e.g. shot 02's
undressing) — inspect those specifically before trusting a full unattended run. Fixing it
would mean rewriting those shots' framing language (e.g. "seen from the waist up" or a
tighter crop instruction) in the landscape template only, which has not been done — the
template intentionally kept text identical to isolate orientation as the only variable for
this first test. If solo-shot cropping turns out to matter, edit
`krea2_bedroom20_landscape.json` directly; **do not edit the shared portrait template**, and
don't fork the engine to "fix" this — it's a per-shot text problem, not a mechanism problem.

## Files

| Path | Role |
|---|---|
| `F:\AI\Tools\Krea2StoryPornMasterLandscape.cmd` | launcher |
| `F:\AI\Tools\Krea2StoryPornMasterLandscape.py` | ~20 lines: sets the UNET, the landscape template path, and the folder tag, calls into the shared wrapper |
| `F:\AI\Tools\Krea2StoryMoody.py` | `run()` — the shared body every Krea2 story wrapper uses, now takes a `template=` override (added for this skill) |
| `F:\AI\Tools\story_templates\krea2_bedroom20_landscape.json` | the story text (copy of the portrait template, `workflow`/`size` changed only) |
| `F:\AI\ComfyUI\ComfyUI\user\default\workflows\Krea2_Raw_Text2Image_Landscape.json` | GUI workflow, landscape default only — not read by the engine's own logic beyond node topology |

**There is still no forked wrapper logic.** `Krea2StoryPornMasterLandscape.py` calls
`Krea2StoryMoody.run(prog=..., default_unet=..., tag="_PM_LS", template=...)` — the same
shared `run()` as `Krea2StoryPornMaster` and `Krea2StoryMoody`, just pointed at a different
story JSON. Fixes to LoRA resolution, folder stamping or spec building land in all three
wrappers at once.

**Do not use this `template=` mechanism for a genuinely new story** (different scenario,
not just different orientation of the same one) — write a new story JSON and call
`gen_story_sequence.py` directly, per the `Krea2StoryPornMaster` skill doc's own guidance.

## Before a full run

`--smoke 1,8,17` first, same as the portrait skill — and given the finding above,
specifically check any *solo* full-body shot (01, 02, ...) for cropping before trusting the
rest of a 29-shot batch unattended. The two-person shots are the ones already confirmed
clean.

Everything in `Krea2StoryPornMaster`'s skill doc about act adherence, penetration-geometry
wording rules ("buried inside her" vs. "inserted halfway"), the anal-from-behind limitation,
and GPU/VRAM contention with Bonsai applies unchanged — read that doc for the underlying
mechanics; this doc only covers what's different about landscape.
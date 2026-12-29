---
name: story-sequence
description: Generate a multi-shot image story/sequence (a numbered set of shots telling one continuous scene) through ComfyUI in this stack (F:\AI / F:\AIOUTPUT), with per-checkpoint sampler recipes, character/room continuity, and a saved prompt log. Use when the user asks for a story, sequence, series, storyboard, or "N shots" of the same character(s) rather than a single image.
---

# Generate a multi-shot story sequence

```
python F:\AI\Tools\gen_story_sequence.py <story.json> [--smoke 1,8,17] [--no-wait]
```

You write the story JSON; the script handles GUI→API conversion, node-role discovery,
the sampler recipe, guidance rescale, `node_errors` checking, polling, and the prompt log.
Worked examples: `F:\AI\Tools\story_examples\asiangirl2_bedroom.json` (stock Krea2) and
`asiangirl2_bedroom_moody.json` (same story on the NSFW-capable Krea mix, via `unet`).

Outputs go to `F:\AIOUTPUT\Output\<name>\`: `Shot01..ShotNN` (base images), plus their `_Upscaled`
twins under a `F:\AIOUTPUT\Output\<name>\upscale\` subfolder, `story_prompts.txt` (every prompt plus
the exact settings header), `shot_prompt_ids.json`, `shot_outputs.json`.

## Pick the checkpoint before writing any prompts

**This is the decision that wastes the most time when it is made last.** A 20-shot batch is
~50 minutes of GPU. Getting the base model wrong means throwing all of it away, and no amount
of prompt tuning recovers it.

| If the story needs | Use | Not |
|---|---|---|
| explicit sex, nudity, genitals | `Moody-Krea-Mix-v3G` (Krea2 family), `bigasp`, `lustify`, `pony`, `illustrious` | **stock Krea2 raw/Turbo**, ZIT, Flux |
| clothed / romantic / suggestive only | any | — |
| anime / booru style | `pony`, `illustrious` (clip skip 2) | photoreal finetunes |

**Stock Krea2 (`krea2_raw_fp8_scaled`, `krea2_turbo_fp8_scaled`) has NSFW scrubbed from its
training data.** Verified 2026-08-12: nudity does not render at any cfg or phrasing, and
*pushing harder backfires* — restating "completely naked, no clothes" more forcefully made the
model add **more** clothing (a full tracksuit). Explicit acts do not appear at all; the subjects
just sit next to each other. Only body arrangements that also exist in SFW data (embrace, carry,
spooning, a doggy-style *pose*) render.

**The fix is a different UNET, not a different prompt or a different architecture.**
`F:\AI\Models\DiffusionModels\Krea2\Moody-Krea-Mix-v3G_00001__fp8_clean.safetensors` (13.5 GB)
is an NSFW-capable Krea2-architecture merge that drops straight into the same
`Krea2_Raw_Text2Image` workflow — same `qwen3vl` text encoder, same `qwen_image_vae`, same
`krea2_raw` recipe (cfg 2.0 + RescaleCFG 0.7). Set it with the spec's `unet` field; no new
workflow file is needed. On the identical prompts and seed that produced clothed subjects on
stock Krea2, it renders full nudity, oral, and penetration correctly and cleanly.

So before concluding "this model family can't do X", check whether a community merge of that
family is already installed. Listing what a loader can actually see settles it fast:

```bash
curl -s http://127.0.0.1:8188/object_info/UNETLoader | python -c "import json,sys; print(json.load(sys.stdin)['UNETLoader']['input']['required']['unet_name'][0])"
```

## Write prose for LLM text encoders, tags for CLIP

Check what the workflow's text encoder actually is:

- **Krea2 (`qwen3vl`), ZIT (`qwen_3_4b`), Flux (`t5xxl`)** — the encoder is a language model.
  Write **natural descriptive sentences**. Comma-separated tag soup measurably underperforms
  here; a 70-tag prompt on Krea2 produced 20 near-identical "couple in a bedroom" frames
  because the differentiating clause was diluted to noise.
- **SDXL / Pony / Illustrious / SD1.5 (CLIP)** — keep the established comma-tag style, and
  front-load what matters: CLIP weights later 77-token chunks much less.

Either way: **the action goes first, not last.** Burying "doggy style position" behind ~75
tokens of appearance boilerplate is why it never rendered.

## Continuity is mechanical, not creative

Two things make a set of images read as one story:

1. **`anchors`** — named fragments substituted into every shot via `str.format`. Put the
   subject descriptions, the room, and the quality tail in anchors so they are *byte-identical*
   across shots. Hand-repeating them drifts, and drift shows up as the character changing hair
   colour and the room changing furniture between shots.
2. **One fixed `seed` for the whole run.** Random per-shot seeds gave a different woman, a
   different man, and a different bedroom in nearly every frame.

Keep each subject anchor a **short, self-contained noun phrase**. A long comma-separated
descriptor spliced into a sentence produces genuine grammatical garbage — an earlier run
generated `broad shoulders's hip` and `shoulders's shoulders`, and separated `giving` from
`oral sex` by fifteen tokens, so the action never parsed.

## Do not contradict yourself about clothing

State the clothing situation **once**, as its own sentence (`"She is topless."`,
`"{NUDE}"`). Leaving anatomy tags like `detailed nipples` in a shared boilerplate while the
shot text says "wearing a coat" makes the model split the difference and paint a nude-coloured
bodysuit. This produced a whole broken batch before it was spotted.

## Guidance-distilled models: raise cfg, then rescale it

Krea2 raw, Krea2 Turbo, the Moody Krea mix, ZIT and Flux bake guidance into the model. Two
facts collide:

- at **cfg 1.0** the image is clean but the model barely follows a complex compositional
  prompt — wrong poses, phantom third people, blurred limbs;
- at **cfg 2.0** pose adherence is correct, but the external guidance double-applies and
  overshoots, producing a **mottled stipple on flat surfaces** (walls, ceilings, bedding). This
  is the "จั้มๆ แต้มๆ" / speckled look, and it is *not* caused by step count or the upscaler.

The fix is a `RescaleCFG` node between the model chain and the sampler, which rescales the
overshooting prediction back to the conditional prediction's statistics **without** reducing
guidance direction. `krea2_raw`'s recipe sets `rescale_cfg: 0.7` automatically.

Measured on shot 17 at a fixed seed:

| Setting | Pose | Texture |
|---|---|---|
| cfg 1.0 | wrong (subject lying flat) | clean |
| cfg 2.0 | correct | stippled, unusable |
| cfg 3.0 | correct | destroyed by grain |
| **cfg 2.0 + RescaleCFG 0.7** | **correct** | **clean and sharp** |
| cfg 2.0 + RescaleCFG 1.0 | correct | clean, slightly flatter |
| cfg 2.0 + CFGNorm 1.0 | correct | badly desaturated, lighting lost |

If a distilled model ever needs cfg above 1.0, reach for `RescaleCFG` before touching steps,
sampler, or the upscaler. Non-distilled SDXL-family recipes leave `rescale_cfg` at `None` —
they are not overshooting and do not need it.

## Always `--smoke` first

Run two or three representative shots — one easy, one hardest — before committing to the full
set. Every batch in this skill's history that skipped the smoke pass had to be thrown away.
Read the base (non-upscaled) PNG, not just the file listing: `/prompt` returning a `prompt_id`
proves only that the graph is valid, never that the image is right.

Smoke output is prefixed `SMOKE_` so it will not collide with, or be mistaken for, the real run.
Delete the smoke PNGs before the full run so the folder holds one clean set.

## Stopping a run

`Ctrl-C` on the script does not stop ComfyUI — the jobs are already queued server-side:

```bash
curl -s -X POST http://127.0.0.1:8188/queue -H "Content-Type: application/json" -d '{"clear": true}'
curl -s -X POST http://127.0.0.1:8188/interrupt
```

`clear` drops everything pending, `interrupt` kills the job currently rendering. Then kill the
polling script (`Get-CimInstance Win32_Process -Filter "Name = 'python.exe'"`, match the
command line, `Stop-Process -Force`).

## Story JSON spec

```jsonc
{
  "name": "Story_Name",                  // -> F:\AIOUTPUT\Output\Story_Name\
  "workflow": "Krea2_Raw_Text2Image.json",
  "unet": "Krea2\Moody-...safetensors", // optional; swaps the UNETLoader/checkpoint
  // in place. Same architecture family only.
  "recipe": "krea2_raw",                 // key into RECIPES in the script
  "seed": 774411,                        // one seed for the whole run
  "size": [832, 1216],                   // portrait beats square for full-body and 2-person
  "negative": "...",                     // optional; ignored if the workflow zeroes negatives
  "recipe_overrides": {"steps": 40},     // optional per-story tweak
  "anchors": {"W": "...", "ROOM": "..."},
  "shots": [{"n": 1, "text": "... {W} ... {ROOM}"}]
}
```

Recipes available: `krea2_raw`, `krea2_turbo`, `zit`, `flux`, `bigasp`, `lustify`, `sdxl`,
`juggernaut`, `realvis`, `dreamshaper_turbo`, `pony`, `illustrious`. They encode this stack's
verified sampler/scheduler/steps/cfg per checkpoint family — prefer them over hand-set values.

Square 1024² invites the twinning/duplicate-subject artifact for single subjects and crowds
two-person compositions; 832x1216 or 1152x896 is the better default.

## Node roles are discovered, not hardcoded

`find_roles()` walks the graph from the sampler — whichever `CLIPTextEncode` feeds
`KSampler.positive` is the positive prompt, the `SaveImage` downstream of
`ImageUpscaleWithModel` is the upscaled one, and so on. So the script drives any workflow in
this stack without editing. A negative input that resolves to `ConditioningZeroOut` rather than
a text node is reported as "negative will be ignored" instead of being silently dropped.

The script raises on any `node_errors` in the `/prompt` response. That check matters: ComfyUI
**queues and reports success while silently skipping a broken node's entire dependent branch**,
so "it ran" is not evidence the whole graph ran.
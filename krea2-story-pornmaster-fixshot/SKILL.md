---
name: krea2-story-pornmaster-fixshot
description: Re-render specific bad/deformed shots of an already-rendered Krea2StoryPornMaster story, in place, on a fresh seed, in this stack (F:\AI / F:\AIOUTPUT). Use when the user says a shot came out wrong/deformed/messed up in a pornmaster story and wants it regenerated, for "Krea2StoryPornMasterFixShot <name>", or for fixing/redoing specific shot numbers of a character's pornmaster bedroom story. Not for the face-only pass (use Krea2StoryFaceFix) and not for Moody-mix stories.
---

# Krea2StoryPornMasterFixShot

```
cd F:\AI\Tools
.\Krea2StoryPornMasterFixShot <Character|StoryFolder> --shots 8,17 [--seed N] [--upscale] [--no-upscale] [--no-wait] [--dry-run] [--list]
```

`.\\Krea2StoryPornMasterFixShot AsianGirl2 --shots 17` is the common case — character name plus
the shot number(s) that came out wrong.

## Why a fresh seed is mandatory, not optional

Every story wrapper in this stack (`Krea2StoryPornMaster`, `Krea2StoryMoody`) renders all 29
shots of one story on a **single fixed seed** shared across every shot — variation between
shots comes entirely from the differing prompt text, not the seed (see `Krea2StoryMoody.run()`,
`DEFAULT_SEED = 774411`). Diffusion is deterministic given the same seed, prompt, checkpoint
and sampler settings, so simply re-queuing a bad shot with the story's own seed reproduces the
exact same bad image, bit-for-bit. This tool exists to change exactly the one variable that
needs changing: it draws a **fresh random seed** for the shot(s) being redone (or accepts an
explicit `--seed` if you want to reproduce/tune a specific result), while reusing every other
setting — LoRA, unet, recipe, size, the shot's own prompt text and continuity anchors — straight
from that story folder's own `story_spec.json`, so the fixed shot stays consistent with the rest
of the story.

## What it does

1. Resolves the target folder — a bare character name uses that character's **newest
   pornmaster-checkpoint** story folder (found by reading each folder's `story_spec.json`, not
   the folder name, so a renamed folder still resolves); a path is used as-is. `--list` shows
   every character's newest pornmaster folder.
2. Reads that folder's `story_spec.json` for the lora/unet/recipe/size/anchors that actually
   rendered it, and validates the requested `--shots` numbers exist in that story.
3. Moves the existing render(s) for those shot numbers into a `superseded\` subfolder inside the
   story folder (timestamped, never deleted) — same pattern `Krea2StoryFaceFix --force` uses —
   so the folder ends up with exactly one current file per shot, and the bad take stays around
   to compare against.
4. Submits just those shots through the same engine (`gen_story_sequence.py`'s
   `find_roles`/`build_prompt`/`submit`), with the fresh seed and the folder's own
   `Krea2_Raw_Text2Image.json` workflow (the same workflow file every Krea2 wrapper uses — the
   `unet` override in the spec is what actually selects pornmaster vs. Moody vs. raw).
5. Logs to `fixshot_log.txt` / `fixshot_outputs.json` inside the story folder — **never**
   touches that folder's own `story_prompts.txt` / `shot_outputs.json` / `shot_prompt_ids.json`,
   which stay the historical record of the original full run.

## Flags

- `--shots` (required) — comma-separated shot numbers, e.g. `--shots 8,17`.
- `--seed` — pin a specific seed for the redo instead of a fresh random one (e.g. to reproduce
  a result you saw with `--no-wait` + manual history lookup, or to try a second alternate).
- `--upscale` / `--no-upscale` — force the 4x-UltraSharp tail on or off. Default is **auto**:
  matches whatever the folder already has (on if any shot in the folder has an `_Upscaled`
  file, off otherwise) — so a fix doesn't produce a lone upscaled outlier in an otherwise
  base-only story, or vice versa.
- `--no-wait` — queue and exit without polling `/history`.
- `--dry-run` — print the resolved folder/seed/recipe and exit; touches nothing (no supersede
  move, no queue). Doesn't require ComfyUI to be running.
- `--list` — every Krea2 character and its newest pornmaster story folder (or "no pornmaster
  story rendered" if there isn't one), then exit.

## Files

| Path | Role |
|---|---|
| `F:\AI\Tools\Krea2StoryPornMasterFixShot.cmd` | launcher |
| `F:\AI\Tools\Krea2StoryPornMasterFixShot.py` | the tool itself |
| `F:\AI\Tools\gen_story_sequence.py` | shared engine (`find_roles`/`build_prompt`/`submit`/recipes) |
| `F:\AI\Tools\Krea2StoryFaceFix.py` | supplies `characters()`/`resolve_lora()`/`comfy_up()` — imported, not duplicated |

Only covers the pornmaster checkpoint (matching `Krea2StoryPornMaster`). There is no
`Krea2StoryMoodyFixShot` yet — if that's ever needed, factor the shared body out the same way
`Krea2StoryMoody.run()` is shared between the two story wrappers, rather than copying this file.
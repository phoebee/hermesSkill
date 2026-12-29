---
name: krea2-story-moody
description: Render the standard Krea2 bedroom story (29 shots) on the Moody Krea mix checkpoint for a named character LoRA in this stack (F:\AI / F:\AIOUTPUT), swapping the LoRA and its trigger word and writing to a timestamped output folder. Use when the user asks for "Krea2StoryMoody <name>", or for the usual/standard bedroom story with a specific Krea2 character (AsianGirl2, AsianGirl3, AsianGirl4, AsianGirl7, ...). For the same story on the pornmaster NSFW-merged checkpoint instead, use Krea2StoryPornMaster. Formerly named Krea2Story20Gen.
---

# Krea2StoryMoody

```
cd F:\AI\Tools
.\Krea2StoryMoody <LoRAName> [--seed N] [--smoke 1,8,17] [--unet F] [--recipe R] [--no-wait] [--dry-run]
```

`.\\Krea2StoryMoody AsianGirl2` is the whole interface. One bare LoRA name is enough; the
wrapper resolves everything else.

**Renamed from `Krea2Story20Gen` on 2026-08-14** (the "20" was never a shot count — see below).
Its sibling `Krea2StoryPornMaster` runs the same story on the pornmaster NSFW merge.

What it sets, so nothing has to be passed or remembered:

| | |
|---|---|
| LoRA | `Character\Krea2\<Name>.safetensors` into the workflow's `LoraLoader` |
| Trigger word | `<Name>` substituted at the front of every shot prompt |
| UNET | `Krea2\Moody-Krea-Mix-v3G_00001__fp8_clean.safetensors` |
| Recipe | `krea2_moody` — euler/simple, 20 steps, cfg 1.0, no RescaleCFG (derived from the UNET) |
| Size | 832x1216 portrait |
| Seed | 774411, one seed across every shot (override with `--seed`) |
| Output | `F:\AIOUTPUT\Output\Story_<Name>_<YYYYMMDD_HHMMSS>\` |

The timestamp is what makes reruns safe — the same character can be regenerated any number of
times without overwriting an earlier set, and folders sort chronologically.

Name matching is case-insensitive and tolerates a `.safetensors` suffix, but the **canonical
casing from disk** is what gets used as the trigger word — `asiangirl3` resolves to and prompts
as `AsianGirl3`. An unknown name aborts before queueing and prints the available LoRAs.

## Files

| Path | Role |
|---|---|
| `F:\AI\Tools\Krea2StoryMoody.cmd` | launcher, so `.\\Krea2StoryMoody` works from `F:\AI\Tools` |
| `F:\AI\Tools\Krea2StoryMoody.py` | resolves the LoRA, stamps the folder, fills the template — and holds `run()`, the body its sibling wrapper shares |
| `F:\AI\Tools\Krea2StoryPornMaster.py` | ~20-line sibling: same `run()`, different default checkpoint |
| `F:\AI\Tools\story_templates\krea2_bedroom20.json` | **the story text itself**, shared by both wrappers |
| `F:\AI\Tools\gen_story_sequence.py` | the generic engine (see the `story-sequence` skill) |

**The template is shared** — editing it changes *both* skills' output. `run()` is shared too, so
fixes to LoRA resolution, folder stamping or spec building land in both wrappers at once; make
them there, never by copying code between the two files.

**To change the story, edit the template, not the Python.** The shot prompts, the two
subject descriptions, the room and the quality tail all live in
`story_templates\krea2_bedroom20.json` as `{TRIGGER}` / `{W}` / `{M}` / `{ROOM}` / `{Q}` /
`{NUDE}` anchors. Every run writes its fully-resolved copy to `story_spec.json` in the output
folder, so any past run can be reproduced or diffed exactly.

For a *different* story rather than a different character, don't fork this wrapper — write a
story JSON and call `gen_story_sequence.py` directly.

**The story is 29 shots, not 20** — the `20` left in the *template* filename
(`krea2_bedroom20.json`) is historical and is not a limit; the engine renders whatever the
template holds, and `--smoke` takes shot numbers from the current file. (The wrappers no longer
carry it: `Krea2Story20Gen` became `Krea2StoryMoody` on 2026-08-14.) It runs
chronologically: arrival and undressing (1–5), foreplay
and oral (6–11), standing and carried positions (12–16), bed positions (17–24), then orgasm
(25) and the after-sex cuddle (26).

Six shots were added on 2026-08-13, so **any shot number quoted from a run before that date is
wrong** — check `story_prompts.txt` in that run's own folder instead. The additions: **10**
(supine, he straddles her face and fucks her mouth), **14** (he carries her lifted horizontally,
legs stretched back), **19** (legs-raised position from 18 but anal), **23** (prone bone in side
profile), plus 9 and 13.

## The UNET, and the explicit-content caveat

The UNET is set by the wrapper rather than inherited from the workflow file, and the sampler
recipe is **derived from the UNET filename** — `pornmaster` selects `krea2_pornmaster` (tested
first, since those filenames contain *both* "pornmaster" and "turbo"), then `turbo` selects
`krea2_turbo`, `moody` selects `krea2_moody`, anything else falls back to `krea2_raw`. So
`--unet` alone switches both; `--recipe` overrides that derivation if the pairing ever needs
breaking.

`--unet` stays within the Krea2 architecture family; a non-Krea2 model will fail against the
wired text encoder and VAE.

**Stock Krea2 is not NSFW-scrubbed** — an earlier version of this file claimed it was
("nudity never renders, explicit acts do not appear at all"). Disproven 2026-08-12 by a
`--smoke 1,8,17` on `krea2_turbo_fp8_scaled` at seed 774411: full nudity and the penetration
shot both rendered. That claim most likely came from testing turbo under the `krea2_raw`
recipe, back when the wrapper forced one recipe onto every UNET.

What *does* differ is **act adherence, not censorship**. Same smoke, same seed: on stock turbo
shot 08 (oral) came back nude with the right subjects but posed standing, the act missing,
while shot 17 (penetration) rendered as written. Turbo is ~3x faster; the Moody mix lands the
harder acts more reliably, which is why it is this wrapper's default.

### The pornmaster merge beat this checkpoint 3/3 — consider `Krea2StoryPornMaster` first

A/B on 2026-08-14 with the checkpoint as the only variable (AsianGirl2, seed 774411, shots
02/08/17, 20 steps, cfg 1.0, same anchors — both wrappers run 20 steps now, so there is no
longer a speed argument either way):

| Shot | This wrapper (Moody @ 20) | PornMaster @ 20 |
|---|---|---|
| 02 | flatter bedding, skin toward plastic, **dropped the bra the shot text calls for** | crisper, warmer, kept the bra |
| 08 (oral) | **badly broken — two penises, one growing out of the man's head/mouth** | correct, coherent anatomy |
| 17 | geometry miss, flat and soft | same geometry miss, sharper and warmer |

Shot 08 is the decisive one: a grossly malformed figure at a seed where pornmaster was clean.

This does **not** mean this wrapper is broken — it is the same checkpoint that produced the
`Story_AsianGirl3_20260813_023616` set used as the project's sharpness reference. But on the
one head-to-head run so far it lost on every shot, so reach for `Krea2StoryPornMaster` unless
you specifically want the Moody look. Caveat: one seed, one character; re-run at more seeds
before treating it as settled.

## cfg — why the images look soft, and the one knob that fixes it

**On the Moody mix, cfg above 1.0 does not sharpen — it waxes the skin.** A/B'd 2026-08-13 on
shot 17, one seed, only these variables changed:

| Variant | Result |
|---|---|
| 1024², cfg 1.0, 20 steps, no rescale (= the GUI workflow) | sharpest — skin texture, separated hair strands, crisp sheet folds |
| 832x1216, cfg 1.0, 20 steps, no rescale | **as sharp as 1024² — resolution is not the factor** |
| 832x1216, cfg 2.0, 30 steps, no rescale | visibly softer, skin going waxy |
| 832x1216, cfg 2.0, 30 steps, RescaleCFG 0.7 | softest of the four |

`RescaleCFG` compounds it — its job is to pull down guidance contrast, which costs micro-detail.
So `krea2_moody` is simply `Krea2_Raw_Text2Image`'s own values: **euler/simple, 20 steps, cfg
1.0, no RescaleCFG**. That is also why a run through this skill used to look softer than the
same prompt run by hand in the ComfyUI GUI — the GUI was always at cfg 1.0, the skill was not.

Act adherence does *not* suffer here: at cfg 1.0 the Moody mix rendered shot 08's fellatio
correctly. The earlier "cfg 1.0 → poor pose adherence" note came from **turbo at 10 steps** and
does not transfer to this checkpoint.

`krea2_raw` (cfg 2.0 + RescaleCFG 0.7, 30 steps) is still there for the stock raw checkpoint,
where the tradeoff was measured differently:

- cfg 1.0 → clean but poor pose adherence (wrong poses, phantom extra people)
- cfg 2.0 alone → correct poses, mottled stipple on skin and flat surfaces
- cfg 4.0 → heavy scaly grain, unusable
- **cfg 2.0 + RescaleCFG 0.7 → correct poses, clean image**

## Where the look comes from

Sharpness is the recipe above. **Tone is the prompt**, in the template's `{ROOM}` and `{Q}`
anchors — the warm high-key look of the `Story_AG3_*` reference set came from its lighting and
lens wording, now folded into the template: `{ROOM}` names lit candles and "warm bright golden
lighting, soft glowing warm light clearly illuminating the skin", and `{Q}` is "shot on a 50mm
lens at f/2.0, sharp focus, hyper-detailed soft glowing skin with natural pores, romantic
photobook aesthetic, 8k, photorealistic". Neither anchor touches the acts, so both can be
retuned without disturbing the story.

## Writing a new shot — what the model will and will not render

Learned the hard way on 2026-08-13, five failed renders of one shot:

**Penetration only renders when the joint is geometrically visible.** Every position in this
story that works has an open angle at the hips — from behind (12, 22), one leg lifted and
hooked (15), carried with her legs around his waist (16), legs raised (18, 19). Positions where
both torsos face each other upright, or where her body is held horizontally side-on, put the
joint behind her own body: the model then draws the penis outside her, every time. Shot 14 is
the surviving example — the carry, the stretched-back legs and his hands under her torso all
render, the insertion never did.

Things that did **not** help, so don't spend renders on them again: restating the act more
forcefully, adding "explicit visible penetration ... nothing blocking the view", moving the
camera to a low hip-height angle, or raising cfg via `--recipe krea2_raw`. **"Inserted halfway,
the outer half of the shaft still visible" actively backfires** — the model reads it as the
shaft being outside her and draws it fully out. Every shot in this story that renders
penetration correctly says it plainly and fully ("buried inside her", "penetrating her").

Wording that *did* fix a pose: naming the concrete body-part geometry rather than the act —
"her shoulders and back flat against the mattress", "a knee on each side of her head",
"gripping her head with both hands". Shot 10 landed on the attempt that dropped every abstract
instruction and described only limb placement.

One more trap: an anchor edit reaches every shot. Enlarging `{W}`'s bust to F-cup made shot 3
drop the lace bra it is supposed to be wearing — a wardrobe shot can lose its clothing to a
body-description change made for the nude shots.

## Before a full run

The full set is roughly 45 minutes of GPU on `krea2_moody`'s 20 steps, more on `krea2_raw`'s 30,
much less on `krea2_turbo`'s 10. `--smoke 1,8,17` renders one easy, one oral and one penetration shot first — enough to
confirm the LoRA fires, the trigger is right, and explicit content is landing. Read the base
(non-upscaled) PNGs; a `prompt_id` coming back only proves the graph was valid.

A new character LoRA is the case most worth smoke-testing: a Krea2 LoRA whose filename does not
match its real trained trigger will load and produce a plausible but off-model face.

To stop a run mid-flight, clear the server queue — killing the script leaves the jobs running:

```bash
curl -s -X POST http://127.0.0.1:8188/queue -H "Content-Type: application/json" -d '{"clear": true}'
curl -s -X POST http://127.0.0.1:8188/interrupt
```
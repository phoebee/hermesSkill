---
name: krea2-story-pornmaster
description: Render the standard Krea2 bedroom story (29 shots) on the pornmasterKrea2 NSFW-merged Turbo checkpoint for a named character LoRA in this stack (F:\AI / F:\AIOUTPUT), swapping the LoRA and its trigger word and writing to a timestamped output folder. Use when the user asks for "Krea2StoryPornMaster <name>", or for the bedroom story on the pornmaster / PornMaster checkpoint with a specific Krea2 character (AsianGirl2, AsianGirl3, AsianGirl4, AsianGirl7, ...). For the same story on the Moody Krea mix instead, use Krea2StoryMoody.
---

# Krea2StoryPornMaster

```
cd F:\AI\Tools
.\Krea2StoryPornMaster <LoRAName> [--seed N] [--smoke 1,8,17] [--unet F] [--recipe R] [--no-wait] [--dry-run]
```

`.\\Krea2StoryPornMaster AsianGirl2` is the whole interface — one bare LoRA name, everything else
resolved.

**This is `Krea2StoryMoody` with a different checkpoint, and nothing else.** Same 29-shot
template, same engine, same LoRA resolution, same timestamped folders. The two wrappers differ
in exactly three values:

| | `Krea2StoryPornMaster` (this one) | `Krea2StoryMoody` |
|---|---|---|
| UNET | `Krea2\pornmasterKrea2_turboV2FP8.safetensors` | `Krea2\Moody-Krea-Mix-v3G_00001__fp8_clean.safetensors` |
| Recipe | `krea2_pornmaster` — euler/simple, **20 steps**, cfg 1.0, no rescale | `krea2_moody` — euler/simple, 20 steps, cfg 1.0 |
| Folder | `Story_<Name>_PM_<stamp>` | `Story_<Name>_<stamp>` |

The `_PM` tag exists so the two wrappers' runs stay tellable apart in a directory listing —
without it both write `Story_<Name>_<stamp>` and only `story_spec.json` inside records which
checkpoint ran.

Everything else is inherited: LoRA into `Character\Krea2\<Name>.safetensors`, `<Name>` as the
trigger word at the front of every shot, 832x1216 portrait, seed 774411, output under
`F:\AIOUTPUT\Output\`.

## Why this checkpoint, and what "pornmaster" actually is

`pornmasterKrea2_turboV2FP8` is **not a from-scratch model**. Its safetensors `__metadata__`
carries the merge graph that produced it: official `krea2_turbo_fp8_scaled.safetensors` with
three NSFW LoRAs merged in — `pornmaster_krea2_nsfw_v2_02:0.45`, `..._v2_03:0.45`,
`PornMaster_Uncensored_Krea2_V1:0.50` — then saved via `ModelSave`.

So it is Krea2 Turbo architecture throughout: the wired `qwen3vl_4b_fp8_scaled` text encoder
(type `krea2`) and `qwen_image_vae` are correct and must not be changed, and Krea2 character
LoRAs apply on top normally.

**Do not add a general NSFW LoRA on top** — that content is already merged in. A *character*
LoRA is a separate concern and stacks fine at full strength 1.0.

There is an int8 sibling, `pornmasterKrea2_v2TurboInt8.safetensors` (same three LoRAs, same
strengths, merged onto `krea2_turbo_bf16` instead of the fp8 base). `--unet` switches to it and
the recipe follows automatically. This wrapper defaults to the fp8 file because that is the one
it was verified against.

## Why 20 steps, not the 8 the checkpoint author used

**This skill shipped at 8 steps and that was wrong — output came out soft, waxy-skinned and
hazy.** Corrected to 20 on 2026-08-14. If you find any note recommending 8 for this checkpoint,
it predates that fix.

Measured on shot 02, one seed (774411), cfg/sampler/size/anchors all held fixed, base images
(no upscale):

| Steps | Result |
|---|---|
| 8 | soft, waxy skin, no fabric texture, haze in the warm-lit areas |
| 16 | clearly better — knit throw and rug weave appear, face sharpens |
| **20** | **sharp; matches the reference standard. This is the default** |
| 24 / 28 | marginally crisper, effectively plateaued — not worth the time |

Resolution is *not* a factor: 8 steps at 1024² is just as soft as 8 steps at 832x1216.

**Why the author's 8 doesn't transfer.** The 8 is real — it is in the int8 sibling's embedded
`prompt` graph, from a generation the author actually ran. But merging three LoRAs in at
0.45/0.45/0.50 partly costs the base model's Turbo distillation, *and* the author's own sample
prompt was a deliberately degraded "amateur overexposed phone-flash photo, poor quality, noisy,
slightly blurry" aesthetic — a target where softness is the point. Their number was tested for
their look, not a sharp photobook look.

**The real lesson, which is not "don't read metadata":** reading the embedded graph is still the
best move — it is how the merge recipe, the base checkpoint and the step count were all
recovered here, none of which were guessable. What it cannot tell you is whether the author's
*aesthetic target* matches yours. Read the metadata's prompt text, not just its numbers: a
recipe tuned for a grainy phone-flash snapshot is not a recipe for this story. And two traps in
the numbers themselves — the fp8 file's graph says `steps: 1`, which is merely whatever the node
held when the merge was exported (a `ModelSave` export runs no sampler), and its `KSampler` sits
next to no `SaveImage` at all.

cfg stays at **1.0**: Turbo is guidance-distilled, same as Flux / Krea2 raw / ZIT. Raising it
does not sharpen — on the Moody mix it was A/B'd and only waxes the skin. Do not carry over
`krea2_raw`'s cfg 2.0 + RescaleCFG 0.7 either; that recipe exists for the *non*-distilled raw
checkpoint. **Steps were the knob here, not cfg.**

### The template anchors are not the problem — do not "fix" them

`{Q}` contains `f/2.0` and `soft glowing skin`, and `{ROOM}` contains `soft glowing warm light`.
These read like softness bugs and they are not: the reference image the user set as the quality
bar (`Story_AsianGirl3_20260813_023616`, Moody at 20 steps) uses those anchors **verbatim** and
is sharp, with exactly the intended warm tone and a pleasantly blurred background. The shallow
depth of field is wanted — subject sharp, background bokeh. Rewriting these anchors to
`f/5.6` / `crisp directional light` was tried on 2026-08-14 and abandoned; it chases the wrong
cause and would change the look of both skills.

## Files

| Path | Role |
|---|---|
| `F:\AI\Tools\Krea2StoryPornMaster.cmd` | launcher, so `.\\Krea2StoryPornMaster` works from `F:\AI\Tools` |
| `F:\AI\Tools\Krea2StoryPornMaster.py` | ~20 lines: sets the UNET + folder tag, calls into the shared wrapper |
| `F:\AI\Tools\Krea2StoryMoody.py` | `run()` — the shared body both wrappers use |
| `F:\AI\Tools\story_templates\krea2_bedroom20.json` | **the story text itself**, shared by both wrappers |
| `F:\AI\Tools\gen_story_sequence.py` | the generic engine (see the `story-sequence` skill) |

**There is no forked copy of the wrapper logic.** `Krea2StoryPornMaster.py` calls
`Krea2StoryMoody.run(prog=..., default_unet=..., tag=...)`. Fixes to LoRA resolution, folder
stamping or spec building land in both wrappers at once — so make them in `run()`, never by
copying code between the two files.

**To change the story, edit the template, not the Python** — and note the template is shared, so
an edit changes *both* skills' output. The shot prompts, subject descriptions, room and quality
tail live in `krea2_bedroom20.json` behind `{TRIGGER}` / `{W}` / `{M}` / `{ROOM}` / `{Q}` /
`{NUDE}` anchors. Every run writes its fully-resolved copy to `story_spec.json` in the output
folder, so any past run can be reproduced or diffed exactly.

The recipe is **derived from the UNET filename** — `pornmaster` → `krea2_pornmaster` (tested
first, since these filenames contain *both* "pornmaster" and "turbo"), then `turbo` →
`krea2_turbo`, `moody` → `krea2_moody`, else `krea2_raw`. `--recipe` overrides that derivation.
`--unet` must stay within the Krea2 architecture family.

## The story

29 shots, chronological: arrival and undressing (1–5), foreplay and oral (6–11), standing and
carried positions (12–16), bed positions (17–22), an anal block (23–25), prone/spooning
(26–27), orgasm (28), after-sex cuddle (29). Two earlier anal shots also sit at 19 and 21.
**Shot numbers quoted from any earlier run are wrong** — six shots were inserted on 2026-08-13
and three more on 2026-08-16; read `story_prompts.txt` in that run's own folder instead.

`{BODY}` (added 2026-08-16) carries "soft natural pink nipples and areolas, neat dark pubic
hair" into all 24 shots where she is bare. It is deliberately **not** part of `{W}`: `{W}`
reaches the clothed shots too, and a body-description edit there has already cost a shot its
wardrobe once (the F-cup change stripped shot 3's lace bra).

For a *different story* rather than a different character or checkpoint, don't fork this
wrapper — write a story JSON and call `gen_story_sequence.py` directly.

## Before a full run

The full 29 shots costs the same as `Krea2StoryMoody` — both run 20 steps. (This skill was
briefly 8 steps and therefore ~3x faster; that speed came at the cost of a soft, grainy image
and is not recoverable — see "Why 20 steps" above. Choose between the two wrappers on output,
not on speed.)

`--smoke 1,8,17` renders one easy, one oral and one penetration shot first — enough to confirm
the LoRA fires, the trigger is right, and explicit content lands. **Read the base
(non-upscaled) PNGs.** A `prompt_id` coming back only proves the graph was valid; so does an
empty `node_errors`.

A new character LoRA is the case most worth smoke-testing: a Krea2 LoRA whose filename does not
match its real trained trigger loads happily and produces a plausible but off-model face.

### Act adherence

The reason to reach for this checkpoint over stock Krea2 Turbo is act adherence, not
censorship — **stock Krea2 is not NSFW-scrubbed** (disproven 2026-08-12; full nudity and the
penetration shot both rendered on `krea2_turbo_fp8_scaled`). What stock turbo got wrong was
*the act*: shot 08 (oral) came back nude and correctly cast but posed standing, the act absent.

**This merge fixes that specific miss.** Verified 2026-08-14, `--smoke 1,8,17` on AsianGirl2 at
seed 774411, all three `success`:

| Shot | Result |
|---|---|
| 01 (arrival, clothed) | exact — coat over slip dress, hand on the door, warm candlelit room from `{ROOM}`, sharp |
| 08 (oral) | **act renders correctly**, kneeling on the bed — the shot stock turbo got wrong |
| 17 (penetration) | explicit content, cast and room right; joint geometry reads borderline, the known limitation below |

So on the one shot where stock turbo is documented to fail, this merge lands it. **Caveat: that
smoke test ran at the old 8-step setting**, so it proves act adherence, not image quality — the
same three shots have not been re-run at 20 steps.

### A/B against the Moody mix — 2026-08-14: pornmaster won 3/3

Run once both wrappers reached 20 steps, so the *only* variable was the checkpoint: AsianGirl2,
seed 774411, shots 02 / 08 / 17, 832x1216, cfg 1.0, euler/simple, same anchors.

| Shot | **PornMaster @ 20** | Moody @ 20 |
|---|---|---|
| 02 (undressing) | crisper fabric/sheet/rug texture, warmer; **kept the bra the shot text calls for** | flatter bedding, skin toward plastic, **dropped the bra** |
| 08 (oral) | correct — kneeling on the bed, coherent anatomy, one man | **badly broken: two penises, the second growing out of his head/mouth** |
| 17 (penetration) | joint geometry still imperfect, but sharper and warmer overall | same geometry miss, flatter and softer |

**Shot 08 is the decisive one** — the Moody mix produced a grossly malformed figure at a seed
 where pornmaster rendered the act cleanly. That is a much worse failure than a softness
 difference, and it inverts the old assumption that Moody was the safer pick. That assumption
 dates from when the only Turbo-family alternative was *stock* turbo at 10 steps.
 
 **Recommendation: prefer this wrapper over `Krea2StoryMoody`.** They cost the same now (both 20
 steps), so there is no speed reason left to choose Moody.
 
 **Caveat, still real**: one seed, one character. Shot 17's penetration geometry fails on *both*
 checkpoints, so that limitation is the story text's, not the model's. Before treating this as
 settled, re-run at two or three more seeds — a single seed can flatter or wreck either model.
 
+## Pitfall: oral sex shot 09 — extra cock from mouth
+
+Shot 09 (oral sex with man standing over woman's head) has a known anatomy glitch: **extra cock
+growing from woman's mouth/chin** when prompt uses:
+
+- ❌ `"head thrown back"` → AI stretches neck too much
+- ❌ `"throat stretched to its limit"` → over-stretch → extra element
+- ❌ `"eyes rolling back and squeezed shut"` → contradictory → face distortion
+- ❌ `"mouth wide open screaming"` → mouth too big → AI confused about cock placement
+
+**Fix pattern** (applied 2026-12-23):
+
+- ✅ `"head tilted back slightly"` → natural angle, no stretch
+- ✅ `"throat bulging naturally"` → not over-stretched
+- ✅ `"eyes tightly closed"` → no contradiction (no "rolling back")
+- ✅ `"mouth stretched around his cock"` → clear cock placement
+
+**Key lesson:** avoid extreme stretch descriptors and contradictory eye/mouth actions in oral
+sex shots. Use "bulging naturally" instead of "stretched to its limit".
+
+### Verification pattern
+
+When fixing oral sex shots, check for:
+
+1. No "thrown back", "stretched to its limit", "rolling back"
+2. Use "tilted back slightly", "bulging naturally", "tightly closed"
+3. Clear cock placement: "mouth stretched around his cock"
+4. Consistent eye action: no contradictory "rolling back" + "squeezed shut"
+
+This pattern prevents the extra cock/chin glitch that appeared in Shot 09 generation.

### Writing a new shot

The hard-won constraints from the Moody-mix work apply unchanged (same story text, same Krea2
family):

**Penetration only renders when the joint is geometrically visible.** Positions with an open
angle at the hips work — from behind (12, 22), one leg lifted and hooked (15), carried with her
legs around his waist (16), legs raised (18, 19). Both torsos upright and facing, or her body
held horizontally side-on, put the joint behind her own body and the model draws the penis
outside her every time.

Things that did **not** help, so don't spend renders on them again: restating the act more
forcefully, adding "explicit visible penetration … nothing blocking the view", moving the camera
to a low hip-height angle, or raising cfg. **"Inserted halfway, the outer half of the shaft
still visible" actively backfires** — the model reads it as the shaft being outside her. Every
shot that renders penetration correctly says it plainly ("buried inside her", "penetrating
her").

What *did* fix a pose: naming concrete body-part geometry instead of the act — "her shoulders
and back flat against the mattress", "a knee on each side of her head", "gripping her head with
both hands".

**Anal from behind does not render on this checkpoint — stop trying (2026-08-16).** Writing the
third anal shot took six failed variants at seed 774411, all failing identically with the cock
drawn outside her, lying across her buttocks or hanging between her thighs: standing behind her
bent over the bed (three camera angles, including a dead-behind close-up), her kneeling at the
bed edge with hips explicitly "exactly level with his", and both kneeling on the bed shot in
side profile. Neither "his hips pressed flush against her buttocks with no gap" nor "her
buttocks spread" helped; asking for her ass to fill the frame actively backfired into a
presenting pose with no contact at all. **What works is the on-her-back family** (shot 19, and
shot 24 after the rewrite): hips tilted up — on a pillow or with her knees held back — with him
kneeling in front of her raised hips, plus shot 19's exact phrase *"his cock inserted into her
asshole while her vagina stays uncovered and visible above it"*, which tells the model which
opening is in use. Shot 23's face-down ass-up does render, so this is about the *joint's* angle
to camera, not about anal as such.

One more trap: **an anchor edit reaches every shot**. Enlarging `{W}`'s bust to F-cup made shot
3 drop the lace bra it is supposed to be wearing — a wardrobe shot can lose its clothing to a
body-description change made for the nude shots.

## Stopping a run, and sharing the GPU

Killing the script leaves the queued jobs running — clear the server queue instead:

```bash
curl -s -X POST http://127.0.0.1:8188/queue -H "Content-Type: application/json" -d '{"clear": true}'
curl -s -X POST http://127.0.0.1:8188/interrupt
```

The reverse also bites: **clearing the queue or hitting Cancel in the ComfyUI GUI kills an
in-flight story run.** Its jobs come back from `/history` as `execution_interrupted` with no
images and no `node_errors` — that is someone else using the GPU, not a broken graph. Check
whether unrelated jobs succeeded in `/history` around the same timestamps before debugging the
workflow. (Hit exactly this on 2026-08-14 during the first smoke test of this skill.)

Bonsai/`llama-server` holds ~7.8GB of VRAM when resident and will slow a run badly — see the
"VRAM contention" section in `CLAUDE.md`, or use the `killfortrain` skill to clear the GPU.
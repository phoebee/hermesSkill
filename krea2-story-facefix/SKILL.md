---
name: krea2-story-facefix
description: Re-sample only the face crop of every shot in an already-rendered Krea2 story folder with Krea2 Raw + that character's LoRA, restoring likeness the pornmaster/Moody merge drifted away from (F:\AI / F:\AIOUTPUT). Use when the user asks to fix/improve the face or likeness of a story that already rendered, for "Krea2StoryFaceFix <name>", for a face pass / FaceDetailer pass over a story folder, or for the RawFaceFix workflow applied to more than one image. Works for every Krea2 character (AsianGirl2, AsianGirl3, AsianGirl4, AsianGirl5, AsianGirl7, AsianGirl8, ...) from one script — there is no per-character variant.
---

# Krea2StoryFaceFix

```
cd F:\AI\Tools
.\Krea2StoryFaceFix <Character|StoryFolder> [--shots 1,8,17] [--denoise 0.5] [--seed N]
                    [--faces her|all] [--prompt-mode per-shot|fixed] [--dilate 48]
                    [--upscale] [--from-upscaled] [--unet F] [--force] [--all] [--list]
                    [--no-wait] [--dry-run] [--keep-input]
```

`.\\Krea2StoryFaceFix AsianGirl8` is the whole interface — a bare character name picks that
character's **newest** story folder under `F:\AIOUTPUT\Output` and face-fixes every shot in it.

Phase 2 of the pair `build_krea2_facefix.py` produces. It drives
`Krea2_RawFaceFix_Pass2_FromImage.json`, which loads **only Krea2 Raw** — queued once, the
checkpoint stays resident for the whole batch. Its twin
`Krea2_PornmasterTurbo_LoRA_RawFaceFix.json` does base+face in one graph and therefore swaps
two ~13GB checkpoints through a 12GB card **on every image** — right for a single fresh image,
wrong for 26.

| Target form | Meaning |
|---|---|
| `AsianGirl8` | newest `Story_AsianGirl8*` folder |
| `Story_AsianGirl8_PM_20260814_213905` | that exact folder (bare name or full path) |
| `--all` | newest story folder of **every** character that has one |
| `--list` | every character, its reference set, its newest story, and whether that story is face-fixed |

Resolution is **per character**, not "the last thing I ran" — working on another character in
between changes nothing. The one trap is rendering a *new* story for the same character:
"newest" then moves to a folder with nothing fixed in it. `--upscale-only` therefore resolves
to the newest story of that character **that has actually been face-fixed**, and says so when
that is not the newest story. Naming the folder explicitly always wins:
`.\\Krea2StoryFaceFix Story_AsianGirl2_PM_20260814_214537 --upscale-only`.

Output goes to a **sibling folder**, `<StoryFolder>_FaceFixed`, as
`ShotNN_FaceFixed_00001_.png` — originals are never touched, so the A/B is always available.

## One script, every character — do not fork it per character

The LoRA name, the trigger word in the face prompt, the source image and the output prefix are
all patched into the **API prompt at submit time**. Nothing is per-character on disk.

`build_krea2_facefix.py <Name>` still exists and still writes per-character `.json` copies
(`..._Pass2_FromImage_AsianGirl3.json`, `_AsianGirl4`, `_AsianGirl7` are already there). **This
skill does not read them** — it always loads the unsuffixed
`Krea2_RawFaceFix_Pass2_FromImage.json` and patches it. Those copies are only worth keeping to
open a specific character in the GUI by hand; making a new one is not a prerequisite for
face-fixing a new character.

The trigger substitution is targeted, in the spirit of `swap_sdxl_lora.py`: the face prompt's
text stays whatever the workflow file says (so a hand-edit there still applies), and only the
leading character token is swapped. If the leading token is not a known Krea2 character name
the trigger is **prepended** instead — without it the LoRA does not fire inside the crop and
the pass silently does nothing useful.

## Why a face pass at all

`pornmasterKrea2` (three NSFW LoRAs merged in) and `Moody-Krea-Mix` carry their own face prior,
so a Krea2 character LoRA's face drifts away from what it was trained on. Every `AsianGirl*`
Krea2 LoRA reports `ss_sd_model_name = raw.safetensors` — Raw *is* its training base, so
re-sampling only the face crop there pulls likeness back. Verified 2026-08-14 against the real
reference set in `F:\AIOUTPUT\Krea2TrainingStuff\<Name>\`: **eyes and nose move most**, exactly the
features pornmaster's prior pulls hardest away.

Safe on Krea2 **specifically** because all Krea2 variants share one text encoder
(`Krea2\qwen3vl_4b_fp8_scaled`) and one VAE (`Krea2\qwen_image_vae`) → the crop decodes through
the same VAE as the rest of the image, no seam colour shift. **Do not generalise across
families (SDXL ↔ Krea2).**

FaceDetailer crops to the detected bbox and re-samples only that crop, so body, pose, scene and
NSFW content stay 100% whatever rendered them.

**The cheap alternative was tested and lost.** Raising the character LoRA's `strength_model`
above 1.0 (1.0/1.15/1.3, fixed seed) changes the face but loses on likeness *and* drifts
composition; at 1.3 prompt adherence breaks outright. Prefer this pass.

## Defaults, and which knobs are real

| Flag | Default | Why |
|---|---|---|
| source images | **base**, not `_Upscaled` | see "detail first, upscale second" below. `--from-upscaled` exists but is the wrong order |
| `--upscale` | **off** | judge the pass on the base image first. Add the 4x twin afterwards with `--upscale-only` — no need to redo the pass |
| `--denoise` | 0.5 | a 0.4/0.5/0.6 sweep at one seed showed **no systematic likeness difference, only seed noise** — don't sweep it again without a new reason |
| `--act-denoise` | 0.35 | applied instead of `--denoise` on shots whose text describes her face doing something, to keep mouth geometry |
| `--faces` | `her` | detail only the face matching the character's references; `all` is the old damaging behaviour |
| `--prompt-mode` | `per-shot` | carry the shot's own face/act words into the face prompt; `fixed` uses the workflow's neutral text |
| `--seed` | 123456789 | fixed, so a rerun of one shot is comparable |
| `--unet` | Krea2 Raw | switch to `Krea2\krea2_turbo_fp8_scaled.safetensors` only if a Raw crop looks stylistically detached from its surrounding pornmaster image |

**Resume is automatic**: shots that already have a `ShotNN_FaceFixed_*.png` in the output folder
are skipped, so an interrupted batch continues where it stopped. `--force` redoes them, moving
the earlier takes into `superseded\` first — ComfyUI never overwrites, so without that a redo
leaves `_00002_` sitting next to `_00001_` and the folder stops having one current image per
shot.

## Two failure modes this had, and what fixes them (both on by default)

The naive version of this pass — hand `FaceDetailer` a fixed prompt and let it detect — broke
the first full batch (AsianGirl2, 2026-08-16, 26/26 `success` and damaged anyway). "Only the
crop changes" is true and is **not** the same as "only likeness changes".

**1. It re-sampled everyone's face, not hers.** `FaceDetailer` details every bbox over
threshold, and the prompt names her, so the man's face was re-rendered as her. On shot 20 it
wiped his face into a smear. **Area ordering cannot fix this** — in this very story his face is
the larger one in some shots and the smaller in others.

*Fix (`--faces her`, default):* the face is chosen **outside** the graph by ArcFace similarity
to the character's own reference set (`face_pick.py`, `F:\AIOUTPUT\Krea2TrainingStuff\<Name>\`) and
handed in as a mask — `LoadImageMask → MaskToSEGS → DetailerForEach` replaces
`UltralyticsDetectorProvider → FaceDetailer` in the API prompt at submit time, same
guide_size/max_size/crop_factor/feather. Separation is not marginal: on the AsianGirl2 batch her
face scored 0.23–0.60 against 0.007–0.12 for his. Every pick is logged to
`facefix_picks.json`. **Result: shot 20's man is now pixel-identical to the source.**
`--faces all` restores the old behaviour, and is the only option for a character with no
reference set.

*A face lying sideways or upside down is where this nearly went wrong.* ArcFace is trained on
upright faces, so on shot 09 (her head hanging off the bed) the man's upright face outscored
hers 0.154 to 0.145 and the batch re-rendered **him** as her. `face_pick.py` therefore scores
each candidate as the **best of four crop rotations** (0/90/180/270), which puts her at 0.192
and settles it; re-scoring all 26 shots that way flipped exactly that one. A margin under 0.06
prints `AMBIGUOUS` — check those shots by eye rather than trusting the batch.

**2. It deleted whatever her face was doing.** The crop contains the mouth, and the workflow's
prompt describes a calm portrait — so shot 08's tongue-out oral contact came back as a closed
mouth, and shot 25's open-mouthed orgasm as a neutral face.

*Fix (`--prompt-mode per-shot`, default):* the face prompt is rebuilt per shot as
`<trigger>, <what this shot says her face is doing>, <the workflow's quality tail>`, pulling
clauses from the story folder's own `story_spec.json`. On this story it fires on exactly the
shots that need it (02, 04, 06, 08–11, 17, 25, 26) and falls back to the workflow's portrait
prompt everywhere else. Clause selection deliberately drops the character's body description
(the `{W}` anchor matches on "hair" alone) and splits on full stops, since the story text runs
clauses across sentence boundaries.

*Plus `--act-denoise 0.35`:* those same shots are re-sampled at 0.35 instead of 0.5. At 0.5 the
per-shot prompt restored the act only partly; 0.35 held the mouth geometry and the contact.
One shot, one seed — treat as a working default, not a measured optimum. `--act-denoise 0` runs
everything at `--denoise`.

**Check a finished batch rather than trusting `success`:** detect faces in source and output
with `face_yolov8m.pt` and flag any source face with no counterpart at IoU 0.3. On the broken
batch that flagged exactly shot 20.

## Detail first, upscale second — and add the 4x twin without redoing the pass

The face pass takes the base 832x1216 frame, so its output is base resolution too: the story
folder's `upscale\` originals have no face-fixed counterpart until you make one.

**Make it by upscaling the fixed image, not by face-fixing the upscaled image.** At base
resolution the face crop is ~300px and the detailer samples it at `guide_size` 1024 — a real
gain in detail. Fed the 4x frame (`--from-upscaled`), that same crop arrives ~1300px, so the
detailer *downscales* it to `max_size` 1280, samples, and scales back: no detail gained, much
slower, far more VAE work. Same order the story itself uses (render → upscale).

```
.\Krea2StoryFaceFix AsianGirl2 --upscale-only      # adds upscale\ShotNN_FaceFixed_Upscaled_*.png
```

`--upscale-only` skips the face pass entirely and runs a four-node
`LoadImage → UpscaleModelLoader → ImageUpscaleWithModel → SaveImage` graph over the images
already in the `_FaceFixed` folder, writing the 4x twin into that folder's own `upscale\`
subfolder — under a minute per shot instead of ~3.4, and it cannot change a face that was
already judged good. Shots that already have the 4x twin are skipped.

## Do not conclude the pass "smoothed the skin"

It looks smoother and that reading is wrong — measured (gradient energy on a cheek patch) the
re-sampled face carries **more** high-frequency detail than the source at every denoise
(14.5 → 18.0/18.6/19.7 for 0.4/0.5/0.6). What it removes is **blemishes and freckles**, macro
skin marks, not pores. Measure a skin patch before claiming a detailer softened anything.

## Mechanics worth knowing

- **`LoadImage` resolves by filename against ComfyUI's own `input\` dir**, not an arbitrary
  path — the script copies each shot to `F:\AI\ComfyUI\ComfyUI\input\facefix_<story>_ShotNN.png`
  and deletes the copies after the batch finishes. `--no-wait` leaves them behind on purpose
  (jobs are still queued); `--keep-input` keeps them deliberately.
- **All shots are queued up front**, which is the entire point — one Raw load for the batch.
  Roughly 3.4 min/shot → ~90 min for a full 26.
- Node roles are found by topology (which `CLIPTextEncode` feeds `FaceDetailer.positive`, …),
  never by hardcoded ids — same approach as `gen_story_sequence.py`, which this shares
  `submit()` / `wait_all()` / `_feeds_from_upscale()` with rather than copying.
- `--dry-run` deliberately works with ComfyUI **down** (it neither converts the graph nor
  queues); everything else preflights `/system_stats` and names the launcher bat if it is down.

## Files

| Path | Role |
|---|---|
| `F:\AI\Tools\Krea2StoryFaceFix.cmd` | launcher, so `.\\Krea2StoryFaceFix` works from `F:\AI\Tools` |
| `F:\AI\Tools\Krea2StoryFaceFix.py` | the batch driver (this skill) |
| `F:\AI\Tools\face_pick.py` | picks WHICH face is the character's, writes its mask (run it with ComfyUI's embedded Python) |
| `F:\AI\Models\FaceID\w600k_r50.onnx` | ArcFace, 174MB, from `public-data/insightface` on HF — required by `--faces her` |
| `F:\AI\ComfyUI\...\workflows\Krea2_RawFaceFix_Pass2_FromImage.json` | the graph it patches |
| `F:\AI\Tools\build_krea2_facefix.py` | builds that graph (and its base+face twin) |
| `F:\AI\Tools\gen_story_sequence.py` | shared submit/wait/upscale-detection |

Each run appends to `facefix_log.txt` and writes `facefix_prompt_ids.json` +
`shot_outputs.json` in the output folder, so any batch can be traced back.

## Before and during a run

- **Bonsai / `llama-server` holds ~7.8GB of VRAM when resident** and will slow this badly (a
  ~7 min job measured at 34 min under contention). `Stop-Process -Name llama-server -Force`, or
  use the `killfortrain` skill.
- **Clearing the ComfyUI queue or hitting Cancel in the GUI kills an in-flight batch** — jobs
  come back from `/history` as `execution_interrupted`, no images, no `node_errors`. That is
  someone else using the GPU, not a broken graph. Resume just reruns them.
- To stop a batch, clear the server queue rather than killing the script:
  ```bash
  curl -s -X POST http://127.0.0.1:8188/queue -H "Content-Type: application/json" -d '{"clear": true}'
  curl -s -X POST http://127.0.0.1:8188/interrupt
  ```
- Judge the result against `F:\AIOUTPUT\Krea2TrainingStuff\<Name>\` — the ground-truth reference set.
  Crop faces with the same detector FaceDetailer uses
  (`F:\AI\Models\Ultralytics\bbox\face_yolov8m.pt`) rather than by hand; hand-cropping different
  framings makes two faces look more different than they are.

## Verification status

- **2026-08-15, mechanism**: `AsianGirl8 --shots 1` → `success`; queue-inspected prompt showed
  Raw UNET, the right LoRA, the trigger swapped into the face prompt, no upscale tail.
  Detector-aligned crops vs `F:\AIOUTPUT\Krea2TrainingStuff\AsianGirl8\` showed the expected
  eyes/nose movement toward the reference, no seam or colour shift.
- **2026-08-16, first full batch (AsianGirl2, 26 shots)**: ran clean and was **damaged anyway**
  — see the two failure modes above. That batch is archived under `superseded\`.
- **2026-08-16, the fixes**: shot 20's man came back pixel-identical to the source with
  `--faces her`; shot 08's oral contact survived with the per-shot prompt at `--act-denoise
  0.35` (at 0.5 it came back weaker than the source). Both are one shot at one seed.
- **2026-08-16, corrected full batch (AsianGirl2, 26 shots)**: all 26 rendered; a detector scan
  of source vs output found **no lost or added face in any shot**. Shot 09's pick was wrong
  before the rotation fix and right after — measured against the source, the bad take changed
  *his* face by 6.4 mean-abs and hers by 0.0; the corrected take changes his by **0.0** and
  hers by 15.7. The earlier takes are in `superseded\`. Left at base resolution on purpose;
  the 4x twin was deferred to a later `--upscale-only`.
- **2026-08-16, second character (AsianGirl3, 26 shots, a *Moody*-rendered story)**: 26/26,
  no lost or added face, no `--force` needed. Two shots printed `AMBIGUOUS` (09 margin 0.035,
  25 margin 0.048) and **both picks were correct on inspection** — the warning is doing its job
  without being trigger-happy. The likeness shift is visibly smaller here than on the
  pornmaster-rendered AsianGirl2 story, which fits the premise: Moody's face prior pulls less
  hard than pornmaster's, so there is less drift to undo.

**Still unmeasured**: whether the per-shot prompt costs any likeness on act shots versus the
neutral prompt, and characters other than AsianGirl2/3/8.

## Character coverage

Every Krea2 character LoRA in `F:\AI\Models\LoRA\Character\Krea2\` is supported; `--list` is the
authoritative answer at any moment. As of 2026-08-15: `AsianGirl2/3/4/5/7/8` all have reference
sets in `F:\AIOUTPUT\Krea2TrainingStuff\`, and all but **AsianGirl5** have a rendered story to fix —
AsianGirl5 needs `Krea2StoryPornMaster AsianGirl5` run first. `hina_krea2_asianMix_v1-bf16` and
`krea2_JPwoman01_v01` are also usable but have neither reference set nor story.
---
name: partial-story-2
description: Write a new solo "partial outfit" themed Krea2 story template (one adult woman, a different themed outfit worn half undone in every shot, breasts and pussy/anus shown, varied poses, frightened/forced/unwilling expressions) via Tools\build_solo_partial_stories.py. Use for "/partial-story-2 <theme> [shots]", or when the user asks for a new story "แบบ partial-2", "แบบ partial-2 เจ้าหญิง / penthouse v2", or a new theme in that family. Writes and validates the template only; renders only when asked.
---

# /partial-story-2 <theme> [shot count] [extra wishes]

Builds a new template in the family of `krea2_penthouse_pictorial_v2_40shots`, `krea2_castle_princess_v1_30shots`
and the 8 builder themes. Full rules: the "Solo 'partial outfit' themed stories" section of `F:\AI\CLAUDE.md`.
Read it before writing.

## Defaults (the user's wishes, unless the request says otherwise)
- **30 shots** (a number in the args overrides). One adult woman alone, `age` 25. Explicit.
- **Every shot a different outfit that fits the theme, worn partial**: breasts bare, lower garment pushed up or flipped onto
  her back. **Pussy and/or anus clearly shown in every shot** except a close-up portrait (max 1-2 per story). **No panties.**
  **Mandatory: every shot must include shoes/heels/boots AND stockings/knee-socks/socks.**
- **Poses varied**: use the whole skeleton (front, rear, side, lying, kneeling, squat, bent over, legs up, fingers spread).
- **Expressions**: about 50% frightened/scared/terrified, 30% forced/unwilling/resisting, 20% tears/crying/distressed.
  If the user names a mood ("เน้นหวาดกลัว") shift the mix.
- Theme props the user names (crown, glasses, veil…) go in **every** shot's outfit text.
- 4-7 locations that fit the theme, grouped so the story moves place to place (not random hopping).
- **Do not render** unless the user asks. If they do, see "Rendering" below.

## Steps
1. Pick a theme key (snake_case) and file name `krea2_<theme>_v1_<N>shots.json`. If that file already exists, choose a new
   name (`_v2`…). Never overwrite another template.
2. Add `THEMES[\"<theme>\"]` to `F:\\AI\\Tools\\build_solo_partial_stories.py` (copy an existing theme's shape):
   - `file`, `seed` (next free block: existing ones are 981000-988000, take 989000, 990000, … and check with grep),
     `style` (goes into Q: "professional <style> erotic photography"), `intro` ("An explicit <theme> erotic photograph of
     {W} as …"), `garment` (one word/phrase used by `PART_*`: "gown", "robes", "clothes"…), `locs` ({KEY: full location text}).
   - `rows`: 30 rows `(LOC, prop, outfit, face)` lined up with `POSES` by position, **or** for any other count,
     5-element rows `(LOC, prop, outfit, face, pose_no)` with `pose_no` 1-30 (reuse poses as needed, keep rear poses ~1/3).
   - The `prop` slots into the pose sentence: check each reads right (`standing {p}`, `hands braced {p}`, `sitting {p}`,
     `kneeling {p}`, `lying on her back {p}`, `hands on {p}`, `sitting on the edge of {p}`, `bent forward over {p}`,
     `one foot raised up on {p}`, `one knee raised up onto {p}`). Pose 3 is a close-up: prop `\"\"`.
   - Face codes: X seductive, B bite, Z bliss, S sad, T teary, L longing, P pout, Q plead, K sulk, H shy
     (rear poses are switched to the over-the-shoulder variants automatically).
   - Outfit text starts with "a …" (it follows "She is wearing"). Spell out colour + material + pieces. Wet scenes end
     with ", her skin wet".
3. `cd F:\\AI\\Tools; python build_solo_partial_stories.py --only <theme>`: it asserts every placeholder resolves.
4. Spot-check 3-4 shots' text (one front, one rear, the close-up, the last) for grammar and contradictions
   (a hand given two jobs, a prop that doesn't fit the pose).
5. Add the new file to the template list at the top of the CLAUDE.md section.
6. Report in Thai: file path, locations, outfit range, mood mix, the risky shots, and the render command.

## Writing rules (from earlier renders)
- Lighting: daytime / soft natural light and "neutral white balance" in every location (night, amber or fire light
  shifted the skin colour). A lit fire or a sunset is a risk: say so in the report.
- Surfaces: write "with a clean empty top" for tables and counters (otherwise food or clutter appears). No "dining table".
  No mirrors. No school uniforms or anything that reads as under 18.
- Positive wording only (a "no X" phrase tends to draw X). Keep skirt-length / hem details out of the outfit text.
- Risky things to flag: long or full skirts (ballgown, hanfu, wedding dress, kaftan) in standing or floor-sitting shots;
  garments "pulled down around her knees"; unsnapped-crotch bodysuits; lit fire or sunset light.
- **MANDATORY: Every outfit must include shoes/heels/boots AND stockings/knee-socks/socks.** The builder script
  `build_solo_partial_stories.py` auto-adds "black high heels" and "sheer black stockings" if missing.
- Hand-written JSON (not the builder) is fine only when the user wants something the skeleton can't do. Then copy the
  anchors from `krea2_castle_princess_v1_30shots.json` and validate placeholders the same way.

## Rendering (only when asked)
```
cd F:\\AI\\Tools
python gen_story_sequence.py krea2_<theme>_v1_<N>shots.json --character <Name> --pussy hairless [--shots 1-6]
```
No `--outfit` / `--outfit-mode` (outfits are hardcoded). Needs ComfyUI running (`F:\\AI\\ComfyUI\\run_nvidia_gpu_g_output.bat`).
Output lands in a timestamped folder under `H:\\AI\\Output`. Face pass afterwards: the `Krea2StoryFaceFix` skill.

---
name: manga-page
description: Write or edit a manga page spec (JSON) and render it with Tools\manga_page.py - Thai speech balloons, Krea2 character LoRAs, one or two characters per panel. Use when the user asks for a manga, comic page, manga story, a continuation episode of one, or to render/fix panels of a manga page.
---

# Manga page

Script: `F:\AI\Tools\manga_page.py` (field reference is in its docstring).
Specs: `F:\AI\Tools\story_examples\manga_*.json`. Copy the closest existing one as a starting point.

## Writing a spec
- One file = one page. Next page of the same story: `<story>_page2.json`; continue the `"page"` number.
- Don't overwrite an existing spec; a new episode gets a new file.
- About 3 rows and 4-5 panels per page. `rows` is a list of rows; panels in a row share the width.
- Open with a wide establishing panel and a caption for place/time.
- Dialogue is Thai, short, broken with `\n`. Bubbles are listed in reading order, `side` = `left`/`right`.
- `characters`: `lora` + `desc`; keep `{hair}` in `desc` (UI default hair). State the outfit in `desc`,
  and use a separate spec page when the outfit changes.

## Panel types
- **Single**: `"character": key`, `"face": expression` (used by `--facefix`). Prompt ends with
  "medium close-up, head in the lower two thirds of the frame ... Alone in frame, only one woman."
- **Two characters**: `"twochar": {"left", "right", "left_face", "right_face"}`, no `character`.
  Two different LoRAs, `size` [1344, 640], `height` 492, alone in its row. Prompt says "exactly two adult
  women", "On the left {A}. On the right {B}", "faces clearly separated".
  Works in `photo` and `semi`, not `cartoon`. Layouts that worked (2026-12-16): standing side by side, sitting
  together on a bed, both lying on their stomachs, two separate sun loungers, standing in a pool, a close
  two-person selfie. `left_face`/`right_face` are not reliably kept: "laughing" came out calm once, so check
  the expression and re-render with another `--seed` if it matters.
- **No character** (e.g. a man watching): leave out both `character` and `twochar`; prompt ends with "Alone
  in frame, only one man." The LoRA runs at strength 0 and `--facefix` copies the panel unchanged. With no
  LoRA his face is different on every render, so don't expect the same man across pages.
  Put his description in `characters` without `lora` (e.g. `"man": {"desc": "..."}`) and write `{man}` in the
  prompt; never set `"character": "man"` (that would try to load a LoRA). Example: `manga_beach_trip_idol_page7.json`.
- **Woman + man in one panel**: `"character": key` for her, `{man}` in the prompt, and `"facefix": false`
  (the face pass details every face, so his would become hers). Also set `"facefix": false` on any panel with
  an object in her mouth (oral), per CLAUDE.md. For sex panels, crop him at the chest ("face out of frame").
  Example: `manga_beach_trip_idol_page9.json` (written 2026-12-17, not yet rendered).

## Wording that worked
- Very revealing slingshot swimsuit (rendered correctly first try, two colours): "wearing an extremely revealing
  <colour> slingshot swimsuit: two very narrow straps of fabric running up from her crotch over her chest and over
  her shoulders, each strap only just wide enough to cover her nipples, a tiny V-shaped patch barely covering her
  crotch, sides of her breasts, midriff, hips, back and buttocks completely bare". Example: `manga_beach_trip_idol_page5.json`.

## Render (ComfyUI must be running)
`python F:\AI\Tools\manga_page.py <spec.json> [--style photo|semi|cartoon] [--out DIR] [--only p2,p3] [--seed N] [--facefix] [--compose-only]`

- One command renders one style; default `photo` (best likeness).
- Output: `H:\AI\Output\Manga\<spec>_<style>_<stamp>\` with the panel PNGs and `page.png`.
- Jobs: single panel 1, two-character panel 3, `--facefix` adds 1 per single panel. About 3.5 min a job,
  so a 4-5 panel page with `--facefix` takes about 40 min. Several pages: run them one after another in one
  background loop and check each `page.png` as it lands.
- Redo a panel: delete its PNG and re-run with `--out <same folder>`.
- `expected exactly 2 faces`: re-run with `--out <same folder>` and another `--seed`.
- Text-only changes (balloons, captions): `--out <same folder> --compose-only`.
- Check `page.png` after rendering, and heed the "balloon still covers a face" warning.

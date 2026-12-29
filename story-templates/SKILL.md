---
name: story-templates
description: "Create Krea2 story templates with Painthouse hardcore torture style. 40-shot templates using torture devices, bare pussy and ass, agonizing pain expressions. Supports structured character descriptions with 3-stage clothing progression (fully clothed → partially undressed → fully nude), skirt+sweater coordination (both intact → sweater+skirt rucked up), clear proportions visible, slingshot-style bikinis with high curves, and thin fabric that barely covers nipples and buttocks."
version: 1.0
author: User
---

# Krea2 Story Templates — Painthouse Hardcore

## Scope

Create story templates for Krea2 image generation with:
- **Painthouse hardcore torture** style
- **40 shots** (configurable)
- **Torture devices** — metal torture chair, steel spikes, metal grid floor, iron collar, thick leather straps, mechanical spreader, heavy iron chains
- **Bare anatomy** — bare pussy (PUSSY_CLOSED, PUSSY_SPREAD) and bare ass (ANUS_PINK) in every shot
- **Agonizing pain** — contorted in pain, screaming in agony, distorted in extreme pain, twisted in agony
- **Natural skin tones** — pure white lighting, accurate true-to-life skin tones, no color cast

## Workflow

```bash
# Generate story
python gen_story_sequence.py --template krea2_painthouse_harcore_torture_40shots --trigger "{TRIGGER}"
```

## Template Structure

**File:** `krea2_*.json`

**Anchors** (inherited from `krea2_playboy_glamour_v2_40shots - Lighting.json`):
- `NIPPLES_` — bare breasts, small delicate nipples, baby-pink like lips
- `PUSSY_CLOSED` — tight closed slit, flat smooth outer labia, bright pale peach-pink fair skin tone
- `PUSSY_SPREAD` — wide spread legs, luminous pale skin, tight neat slit
- `ANUS_PINK` — round smooth bare ass, tiny tight closed anus, pale pastel baby-pink
- `PUBIC_HAIRLESS` — smooth hairless mound, clean pale pink-white skin
- `PUBIC_TRIMMED` — small neat short strip of fine dark hair
- `PUBIC_NATURAL` — soft natural patch of fine hair
- `TRIGGER` — placeholder for character name
- `W` — `{W_TEEN}` placeholder
- `Q` — "Alone in frame, professional portrait, 85mm lens, sharp focus on the eyes, natural skin texture, accurate true-to-life skin tones, pure white light with no color cast, accurate anatomy, photograph, correct number of arms, legs and hands, 8k"

**Shots** — distributed across anatomy types (configurable):
- PUSSY_CLOSED: 13 shots (closed pussy)
- PUSSY_SPREAD: 13 shots (spread pussy)
- ANUS_PINK: 12 shots (bare ass from behind)
- NIPPLES_: 40/40 shots (every shot)

**Lighting** — pure white, 5600K daylight-balanced, cold harsh white, harsh red emergency, dramatic red-white lighting contrast

**Shot Format (check_template.py compliant):**
- `n` — shot number as string (e.g., `"1"`)
- `text` — full shot description: `{TRIGGER}. <pose> <position> <camera_angle> <expression>`
- **relative_height_shots** — array of shots that are full-body visible (standing wide shot, etc.) — must be included for proper height rendering

**Example shot entry:**
```json
{"n": "1", "text": "{TRIGGER}. ยืนเห็นเต็มตัวทั้งคู่ในมุมกว้าง ผู้ชายยืนอยู่ด้านหน้าห้องเรียน มองลงมาที่นักเรียนหญิงที่นั่งอยู่โต๊ะเรียน มุมกว้าง (wide shot) เห็นทั้งห้องเรียน โต๊ะเรียน และหน้าต่างด้านหลัง นักเรียนหญิง: กลัวและตกใจ หลบสายตา ไม่กล้าสบตา ผู้ชาย: ยิ้มเยาะ มองลงมาจากมุมสูง"}
```

## Key Pitfalls

1. **Color accuracy** — always use pure white lighting to prevent skin tone distortion
2. **Shot distribution** — balance between PUSSY_CLOSED, PUSSY_SPREAD, and ANUS_PINK
3. **Pain expressions** — use varied pain: contorted, screaming, distorted, twisted
4. **Torture devices** — mix of metal, leather, steel, and mechanical devices
5. **Pose variety** — ensure 40 unique poses with no visual repetition; mix standing, sitting, kneeling, lying, all-fours, and bent postures
6. **Anatomy visibility** — every shot must include either pussy or ass anchors; 100% coverage required
7. **Agony clarity** — always describe pain physically: sweat, tears, shaking body, blood, ragged breaths, clawing fingers
8. **Shot specificity** — each shot must have a distinct pose; do not reuse poses across shots to avoid visual repetition
9. **Single-character scenes** — when only one character is present, describe restraint/handling without assuming multiple actors
10. **Restraint description** — for single-character scenes, describe how the character is being held or restrained (e.g., "held from behind by his hands", "hands bound behind her back", "with a collar and chain tied to a pole")
11. **Dildo positioning** — when a dildo is present, specify its distance from the pussy to control visual focus (e.g., "standing away from her pussy" to show looming threat)
12. **Fear expression** — for shots emphasizing terror, describe extreme fear: "face full of extreme terror and fear", "face full of fear and terror"
13. **Thighs bound with ropes** — when legs are pulled apart, describe ropes binding thighs, pulling them apart to stretch the pussy open
14. **Arms held from behind** — for shots where arms are restrained, describe them being held from behind (no blindfold needed unless specified)
15. **Continuous narrative** — shots 9-12 should flow continuously from shot 8, showing the same character reacting to the same dildo from different angles while remaining restrained
16. **Penis vs dildo** — when describing a male penis, use "large black penis" instead of dildo; specify its size (e.g., "about as big as the woman's thigh") and position (jutting toward pussy, impaled, or impaled deep)
17. **Spanking horse/sawhorse** — for shots where the character's bare ass is positioned on a wooden spanking horse/sawhorse torture device, describe: "her bare ass is positioned directly on the sharp edge of a wooden spanking horse/sawhorse torture device" — this creates a distinctive pose with both pussy and ass visible simultaneously, perfect for showing dual torture points (pussy on triangle, ass on horse)
18. **Thigh spreader (leather straps)** — when legs are pulled apart using thick leather straps, describe: "ankles chained, being pulled apart by thick leather straps, ass and pussy fully visible" — the straps bind the thighs and pull them wide to stretch the pussy
19. **Pole restraint (collar + chain)** — when a character is restrained to a pole, describe: "Woman with a collar and chain tied to a pole, hands bound behind her back" — collar provides neck restraint, chain secures to pole, hands bound behind for vulnerability
20. **Static pose risk (50-60% probability)** — passive verbs like "stands", "lies", "sits" without active emotion descriptors cause AI to generate static images. Mitigate by adding: "trembles with fear", "senses danger", "struggling", "trembling violently", "face contorted in agony", "tears streaming down her face" to every shot with passive pose descriptions
20a. **Shot 01 priority rule** — for opening shots, active emotion MUST come FIRST in the prompt, before any position description. Example: `{W} tenses, senses danger, trembling violently... She stands in the room...` (not `{W} stands in the room... Her body tenses...`). AI prioritizes first words for overall scene interpretation.
21. **Negative wording confusion** — AI often ignores "not her vagina" or "not her pussy". Use positive phrasing: "his cock clearly in her anus" instead of "not her vagina"
22. **Outfit consistency** — ensure all shots use the same outfit mode (`{OUTFIT_MINIMAL}` for minimal, `{OUTFIT_PARTIAL}` for partial). Mismatched tags cause visual inconsistency across the sequence
23. **Active emotion pairing** — always pair emotion + action: "body tenses, senses danger, trembling violently" (not just "stands waiting"). This creates dynamic visual context that AI can render

## References

- `krea2_playboy_glamour_v2_40shots - Lighting.json` — anchor source
- `gen_story_sequence.py` — story generation script
- `references/story-paths.md` — template locations, output paths, documentation files
- `references/static-pose-reduction.md` — technique for reducing static pose generation (50-60% → 20-30%)
- `references/shot-01-opening-priority.md` — Shot 01 active emotion priority rule
- `references/mouth-pussy-pattern.md` — **NEW**: Force mouth pussy pattern with 6-act structure (approach → resist → pinned → prep → oral → aftermath), throat-fuck positions, full-body shot requirements for `relative_height_shots`
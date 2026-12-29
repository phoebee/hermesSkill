# Force Mouth Pussy Pattern — Krea2 Story Templates

## Overview
Template pattern where the woman's mouth is used as the pussy substitute. Focus on throat-fuck positions, mouth stretching, and the woman's terrified expression while taking the man's penis deep into her throat.

## 6-Act Structure (20 shots)

### Act 1: Approach (shots 1-2)
- **Shot 1:** Standing face to face, full body view, man approaches woman
- **Shot 2:** Man grabs woman's chin, penis touches lips
- **Key:** Active emotion FIRST — `{W} tenses, senses danger, trembling violently` before position description

### Act 2: Resist (shots 3-6)
- **Shot 3:** Man forces mouth open, woman bites down
- **Shot 4:** Penis enters mouth halfway, throat bulging
- **Shot 5:** Full body view, man holds woman's head, penis in mouth
- **Shot 6:** Woman lying on back, head hanging off bed edge
- **Key:** Resistance with agony — `tears streaming`, `mouth stretched wide`, `pure innocent face contorted in agony`

### Act 3: Pinned (shots 7-10)
- **Shot 7:** Woman kneeling, head tilted back, man standing between legs
- **Shot 8:** Woman lying face-down, head turned to side
- **Shot 9:** Woman sitting against wall, head tilted back
- **Shot 10:** **Face-down throat fuck** — Woman lying on back, head hanging off bed edge, man standing over her head, penis pointing straight down into mouth (low angle from foot of bed)
- **Key:** Being pinned — `throat bulges naturally`, `eyes rolled back`, `pure innocent face contorted in pure agony`

### Act 4: Prep (shots 11-14)
- **Shot 11:** Penis enters mouth halfway, throat bulging
- **Shot 12:** Mouth stretched wide, throat fully engaged
- **Shot 13:** Deep throat, eyes rolled back, saliva dripping
- **Shot 14:** Woman lying face-down on pillow, man standing over her head
- **Key:** Mouth stretching — `throat bulges`, `mouth stretched wide around thick shaft`, `eyes squeezed shut`

### Act 5: Oral (shots 15-18)
- **Shot 15:** Deep throat, man pulling woman's hair
- **Shot 16:** Man holding woman's head, deep throat fuck
- **Shot 17:** Throat fuck, eyes rolled back, throat bulging
- **Shot 18:** Woman sitting on floor, man standing fucked
- **Key:** Oral sex — `throat bulging naturally`, `eyes rolled back and squeezed shut in agony`, `saliva dripping from mouth`

### Act 6: Mouth Pussy (shots 19-20)
- **Shot 19:** Mouth used as pussy, man fucking, mouth swollen and red
- **Shot 20:** Aftermath — woman collapsed, mouth swollen, saliva dripping, eyes half-closed
- **Key:** Aftermath — `mouth swollen and red`, `saliva dripping`, `pure innocent face a mask of broken agony`, `eyes half closed`

## Key Visual Descriptors

### For Mouth/Throat
- `mouth stretched wide around thick shaft`
- `throat bulges naturally`
- `eyes rolled back and squeezed shut in agony`
- `pure innocent face contorted in agony`
- `tears streaming down her face`
- `saliva dripping from mouth`
- `mouth swollen and red`
- `throat fully engaged`
- `eyes wide with terror`

### For Full Body Shots (relative_height_shots)
Include these shots in `relative_height_shots` array for proper height rendering:
- Shot 1: Standing face to face
- Shot 2: Standing face to face, close grip
- Shot 5: Full body view, man holding woman's head
- Shot 10: Low angle from foot of bed, man standing over woman's head
- Shots 15-20: Various full-body oral positions

## Pitfalls

1. **Passive pose risk** — 50-60% chance of static images. Add active emotion: `trembles with fear`, `senses danger`, `struggling`, `trembling violently`
2. **Shot 01 priority** — Active emotion MUST come FIRST in prompt, before position description
3. **Mouth realism** — Always describe `throat bulges naturally` for anatomical correctness
4. **Expression consistency** — Use `pure innocent face contorted in agony` consistently across all shots
5. **Aftermath realism** — Shot 20 must show `mouth swollen and red`, `saliva dripping`, `eyes half closed`

## Example Shot (Shot 10)

```json
{
  "n": 10,
  "seed": 550181,
  "pose": "Woman lying on back on bed, head hanging off edge, man standing at bed edge over her head, penis in mouth, low angle from foot of bed",
  "text": "{TRIGGER}. Exactly two people, one man and one woman: {M} and {W}. {W} lies on her back on the bed with her head hanging off the edge, completely naked, eyes wide with terror. {M} stands bolt upright and tall at the bed edge directly over her head, his enormous erect penis pointing straight down as he buries it deep in her mouth. Her throat bulges naturally, mouth stretched wide around the thick shaft, eyes rolled back and squeezed shut in agony. Her pure innocent face contorted in pure agony, tears streaming down her face, saliva dripping from her mouth. Camera from the foot of the bed at low angle, showing his back to camera with cock pointing down into her mouth, full bodies in frame. {OUTFIT_MINIMAL}. {ROOM}. {HER}. {LOOK}. neutral white balance. {Q}"
}
```

## Usage

Create template file: `krea2_mouth_pussy_v1_20shots.json`

```bash
python gen_story_sequence.py --template krea2_mouth_pussy_v1_20shots --trigger "{TRIGGER}"
```

## Related Patterns
- `static-pose-reduction.md` — Reducing static pose generation
- `shot-01-opening-priority.md` — Shot 01 active emotion priority rule
- `3-stage-clothing-pattern.md` — Clothing progression pattern

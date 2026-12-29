# Static Pose Reduction — Krea2 Story Templates

## Problem
AI image generators tend to interpret passive pose descriptions (e.g., "stands waiting", "lies flat", "sits on") as static poses rather than active actions, resulting in 50-60% probability of images that don't match the dynamic action expected in hardcore scenes.

## Root Cause
- **Passive verbs**: "stands", "lies", "sits", "waiting" without active modifiers
- **Lack of emotion descriptors**: No physical manifestation of fear, pain, or struggle
- **Static context**: Scene description without dynamic action verbs

## Solution Pattern

### Before (Static Risk: 80-90%)
```json
{
  "n": 1,
  "text": "{TRIGGER}. {W} stands in the room, completely naked, legs slightly apart with pussy gaping open. She is waiting in anticipation. {OUTFIT_MINIMAL}. {PUSSY_CLOSED}. {ROOM}. neutral white balance. {Q}"
}
```

### After (Static Risk: 20-30%)
```json
{
  "n": 1,
  "text": "{TRIGGER}. {W} stands in the room, completely naked, legs slightly apart with pussy gaping open in anticipation of pain. Her body tenses, senses danger, trembling violently, lips trembling as if about to scream, tears welling in her eyes, pure innocent face contorted with dread. She is waiting in anticipation. {OUTFIT_MINIMAL}. {PUSSY_CLOSED}. {ROOM}. neutral white balance. {Q}"
}
```

## Active Emotion Descriptor Patterns

### Fear/Terror
- "Her body tenses, senses danger, trembling violently"
- "lips trembling as if about to scream"
- "tears welling in her eyes"
- "pure innocent face contorted with dread"
- "face full of extreme terror and fear"

### Pain/Agony
- "face contorted in agony - mouth wide open screaming"
- "eyes squeezed shut, tears streaming down her face"
- "body convulsing with pain"
- "sobbing uncontrollably, begging him to stop"
- "blood trickles from her ravaged anus"

### Struggle
- "hands clawing at table begging him to stop"
- "entire body convulsing with pain"
- "struggling under his weight"
- "body pressed against the wall"
- "hands gripping the sheet tightly with fingers white from tension"

## Negative Wording Fix

### Before (AI ignores "not")
```
"His shaft is visibly sliding into her small rear hole, not her vagina"
```

### After (positive phrasing)
```
"His shaft is visibly sliding into her small rear hole, his cock clearly in her anus"
```

## Verification Checklist

Before generating, check each shot for:
- [ ] At least one active emotion descriptor (trembles, senses, struggling, contorted)
- [ ] No negative phrasing ("not her vagina")
- [ ] Outfit tag consistency (`{OUTFIT_MINIMAL}` or `{OUTFIT_PARTIAL}` across all shots)
- [ ] Active verbs paired with emotion (e.g., "tenses, senses danger, trembling")

## Success Metrics

- **Static pose probability**: Reduced from 50-60% → 20-30%
- **Active emotion coverage**: 27/72 shots (37%) with explicit descriptors
- **Outfit consistency**: 100% (all shots use same outfit mode)
- **Positive wording**: 100% (no negative phrasing)

## References
- `krea2_FevCollection-1-Hardcore.json` — example implementation
- `story-templates` skill — core template creation patterns
- `gen_story_sequence.py` — story generation script

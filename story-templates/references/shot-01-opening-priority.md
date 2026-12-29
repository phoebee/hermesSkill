# Shot 01 Opening Priority Rule

## Problem
When Shot 01 starts with a passive position verb like "stands", "lies", or "sits", the AI interprets this as the dominant visual context and generates a static pose.

## Evidence
**Before (static risk 80-90%):**
```json
"{TRIGGER}. {W} stands in the room, completely naked... Her body tenses, senses danger, trembling violently..."
```
- First verb: "stands" → AI prioritizes static standing pose
- Active emotion appears later → deprioritized

**After (static risk 20-30%):**
```json
"{TRIGGER}. {W} tenses, senses danger, trembling violently... She stands in the room, completely naked..."
```
- First verb: "tenses" → AI prioritizes dynamic action
- Position described second → secondary context

## Solution
**Rule:** For opening shots (Shot 01), active emotion/action MUST come FIRST in the prompt, before any position description.

**Pattern:**
```
{TRIGGER}. {W} [ACTIVE EMOTION + ACTION]... [POSITION/SETTING]...
```

**Active emotion descriptors to use:**
- tenses, senses danger, trembling violently
- trembling with fear, struggling
- face contorted in agony, screaming in terror
- body convulsing, crying out

**Example structure:**
```
"{TRIGGER}. {W} tenses, senses danger, trembling violently, lips trembling as if about to scream, tears welling in her eyes, pure innocent face contorted with dread. She stands in the room, completely naked..."
```

## Why This Works
AI image generators (Stable Diffusion, Krea2) weight the first words in a prompt more heavily for overall scene composition. By leading with active emotion:
1. AI establishes a dynamic visual context first
2. Position becomes secondary context
3. Result: active pose with emotional intensity

## Verification
Check that Shot 01's `text` field starts with an active emotion verb, not a position verb.

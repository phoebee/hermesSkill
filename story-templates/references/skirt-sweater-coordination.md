# Skirt + Sweater Coordination Pattern

## Overview

A reusable pattern for structuring clothing descriptions in story templates where the skirt and sweater progress together, rather than independently.

## Pattern Definition

**Stage 1: Full set, both intact (not rucked up)**
- Grey ribbed sweater + pleated short skirt
- Both garments are intact, not rucked up
- Full coverage of torso and thighs
- Example: "She wears a grey ribbed sweater and a pleated short skirt, both intact and not rucked up."

**Stage 2: Both rucked up (sweater + skirt together)**
- Both sweater and skirt rucked up around waist
- Bare breasts and pussy exposed simultaneously
- Maximum visual clarity for both upper and lower anatomy
- Example: "her sweater and skirt rucked up around her waist, bare breasts and pussy exposed."

## Implementation in Story Templates

Add to the `OUTFIT_CLOTHED` anchor (for shots 1-7):
```
She wears a grey ribbed sweater and a pleated short skirt, both intact and not rucked up.
```

Add to the `OUTFIT_PARTIAL` anchor (for shots 8-17):
```
her sweater and skirt rucked up around her waist, bare breasts and pussy exposed.
```

## Key Benefits

- **Synchronization** — skirt and sweater ruck up together, not independently
- **Clarity** — both upper (breasts) and lower (pussy) anatomy are visible simultaneously
- **Progression** — clear transition from full coverage to partial exposure
- **Consistency** — same sweater color (grey ribbed) across all shots

## Common Pitfalls

1. **Sweater only, no skirt** — forgetting to specify the skirt entirely
2. **Staggered rucking** — sweater rucked up but skirt still intact (or vice versa)
3. **Missing color** — using generic "sweater" instead of "grey ribbed sweater"
4. **Wrong fabric** — using "t-shirt" or "shirt" instead of "ribbed sweater"

## Example in JSON

```json
{
  "anchors": {
    "OUTFIT_CLOTHED": "She wears a grey ribbed sweater and a pleated short skirt, both intact and not rucked up.",
    "OUTFIT_PARTIAL": "her sweater and skirt rucked up around her waist, bare breasts and pussy exposed."
  }
}
```

## Related Patterns

- **3-stage clothing progression** — for overall undressing stages
- **Krea2 prompt engineering** — for visual aesthetics and lighting control
- **story-templates** — umbrella skill for story template creation
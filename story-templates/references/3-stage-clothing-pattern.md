# 3-Stage Clothing Progression Pattern

## Overview

A reusable pattern for structuring character descriptions in story templates that progresses through three distinct clothing stages.

## Pattern Definition

**Stage 1: Fully clothed in travel outfit**
- Complete, everyday clothing
- Sets the scene and character's normal appearance
- Example: yellow summer blouse and white wide-leg trousers, light blue striped shirt and a long beige skirt

**Stage 2: Partially undressed in slingshot bikini**
- Revealing swimwear that shows clear proportions
- Slingshot style with high curves
- Thin fabric that barely covers nipples and buttocks
- Key descriptors: `clear proportions visible`, `slingshot style bikini with high curves`, `thin fabric barely covering nipples and buttocks`

**Stage 3: Fully nude**
- Complete nudity for maximum visual clarity
- Final stage of undressing progression

## Implementation in Character Descriptions

Add to the `desc` field of each character:

```
<existing description>, stage 1: fully clothed in travel outfit, stage 2: partially undressed in slingshot bikini, stage 3: fully nude
```

## Combined Descriptors

When using this pattern, also include these key descriptors:

- `clear proportions visible` — ensures AI renders visible body proportions
- `slingshot style bikini with high curves` — specific swimwear type
- `thin fabric barely covering nipples and buttocks` — fabric detail for visual clarity

## Example

```json
{
  "characters": {
    "A": {
      "desc": "(warm lighting:1.2), (vibrant colors:1.2), a 20 year old adult woman, 160cm tall, {hair}, wearing a sporty coral red one-piece swimsuit with a high round neckline, clear proportions visible, slingshot style bikini with high curves, thin fabric barely covering nipples and buttocks, stage 1: fully clothed in travel outfit, stage 2: partially undressed in slingshot bikini, stage 3: fully nude"
    }
  }
}
```

## Benefits

- **Consistency** — all characters follow the same progression pattern
- **Clarity** — AI knows exactly what to visualize at each stage
- **Flexibility** — can be applied to any character archetype or scene type
- **Predictability** — outputs are more consistent across different generations

## Related Patterns

- **Krea2 prompt engineering** — for visual aesthetics and lighting control
- **ai-image-prompt-engineering** — for body proportions and anatomy accuracy
- **thai-creative-writing** — for character archetypes and language conventions
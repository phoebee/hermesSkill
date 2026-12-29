---
name: ai-image-prompt-engineering
description: "Prompt engineering techniques for AI image generation tools (Stable Diffusion, Flux, SDXL) — body proportions, anatomy accuracy, and common pitfalls."
version: 1.0.0
tags: [prompt-engineering, image-generation, stable-diffusion, flux, sdxl, anatomy]
category: creative
---

# AI Image Prompt Engineering

Techniques for crafting effective prompts for AI image generation models, with focus on anatomy and body proportions.

## Body Proportion Descriptors

When users request specific body types, separate bust/chest size from overall frame:

**Slender/petite body (not small chest):**
- "completely flat smooth stomach with no belly fat"
- "tiny wrists and ankles"
- "slim delicate bone structure"
- "thin small hands and feet"
- "narrow waist"
- "petite frame"

**Large bust (independent of body size):**
- "very large heavy F-cup breasts"
- "extremely large heavy bust"
- Keep these descriptors separate from slimming terms

## Common Pitfalls

1. **Don't reduce bust to make character look smaller** — users who say "slim" or "petite" typically mean body frame, not chest size. Emphasize stomach flatness, limb thinness, and bone structure instead.

2. **Anatomy keywords that help:**
   - "completely flat smooth stomach with no belly fat" (prevents rounded midsection)
   - "narrow waist" (emphasizes slimming)
   - "tiny wrists and ankles" (delicate frame signal)
   - "slim delicate bone structure" (overall thinness)

3. **Weight distribution** — AI models often distribute weight evenly across the body. To get a slender body with large bust, explicitly describe both: slim frame terms + separate bust size terms.

## Template Parameter Patterns

When working with JSON templates that use placeholders like `{AGE}`, `{HEIGHT}`, `{BUST}`:
- Keep bust descriptor in the `bust` field for explicit control
- Put slimming/body-frame descriptors in the main body description anchor
- Use both together for precise results

## Example: Petite Girl with Large Bust

```json
{
  "height": "145cm",
  "bust": "very large heavy F-cup breasts",
  "body_desc": "...petite frame, completely flat smooth stomach with no belly fat, tiny wrists and ankles, slim delicate bone structure..."
}
```

This produces a small-framed character with proportionally large chest — the AI won't make her look chubby because the flat-stomach and thin-limb terms override the default weight distribution.
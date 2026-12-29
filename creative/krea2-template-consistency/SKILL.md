---
name: krea2-template-consistency
description: "Analyze Krea2 story templates for character appearance descriptions that override reference images, and identify consistency issues across multiple generated frames."
version: 1.0.1
tags: [krea2, template-analysis, character-consistency, image-generation]
category: creative
---

# Krea2 Template Consistency Analysis

Techniques for analyzing JSON story templates to find character appearance descriptions that will override Krea2's reference images and cause inconsistent results across frames.

## Problem

When generating a multi-frame sequence using Krea2 with a character reference image, the generated images should maintain consistent facial features from frame to frame. However, if the template includes detailed physical appearance descriptors (face shape, eye style, hair color/length), these text instructions override the reference image and cause:
- Inconsistent faces between frames
- Results that don't match the uploaded character model

## Key Descriptors That Override Character Models

Scan templates for these common problematic patterns:

**Face:** `delicate oval face`, `her face pale`, `round face`
**Eyes:** `almond eyes`, `wide eyes`, `large dark eyes`  
**Hair:** `long straight black hair`, `short brown bob`
**Skin:** `pale smooth skin`, `fair complexion`

## Analysis Method

### 1. Scan Anchors First (Most Impactful)

The `{W}` and `{M}` anchors define the character's base appearance for every frame:

```bash
# Check if anchor contains physical descriptors
grep -l 'almond eyes' *.json      # Found in 29 templates
grep -l 'long straight black hair' *.json  # Found in 30 templates  
grep -l 'delicate oval face' *.json       # Found in 10+ templates
```

### 2. Scan Individual Shots (Less Critical)

Shot-level descriptors affect only that frame:

```bash
# Find shots with face/eye expressions
grep -h '"text"' template.json | grep -i 'her face'
grep -h '"text"' template.json | grep -i 'eyes wide'
```

## Fix Strategy

**Remove physical trait descriptions from anchors and shot texts:**

- Keep: pose, action, emotion, clothing, camera angle
- Remove: face shape, eye style/shape, hair color/length, skin tone
- Exception: If user explicitly wants specific traits that differ from reference image

**Good anchor example (no appearance override):**
```json
"W": "a terrified {AGE} Asian woman standing, {HEIGHT} tall, petite build..."
```

**Bad anchor example (overrides model):**
```json  
"W": "...delicate oval face with almond eyes, long straight black hair..."
```

## Pose Differentiation

Every shot must have a distinct pose to avoid visual repetition. Shots 2-6 should cover oral, vaginal, and anal focus with completely different body positions (e.g., sitting twisted, lying on back, all fours, standing between, lying on side, upright standing). Shots 8,9,18,19 need unique poses even when they share similar "lying" or "standing" themes—vary the body angle, table interaction, and limb positioning to create visual variety.

**Crucially, every shot that mentions the male character must describe his pose and action as explicitly as the female's.** A shot that says "A rough forced sex photograph of {M} and {W}" is functionally equivalent to "A rough forced sex photograph of {W}" — the male is implied but not rendered. The model's character prior (merged NSFW LoRAs in pornmasterKrea2) pulls the female face and body away from sparse instructions.

**Good examples of explicit male pose descriptions:**
- "He kneels in front of her, his cock in her mouth, his back to camera"
- "She squats on top of him, lowering her pussy onto his cock, reverse cowgirl style" 
- "He lies flat on his back and she straddles him facing away, lowering her asshole onto his upright cock"
- "She kneels at the bed edge, lips wrapped around the head of his cock, his hands cradling her head"
- "He stands between her knees, gripping her hips and thrusting into her pussy from the side"

**When to apply:** Any template where the male character consistently disappears from the output. This is the #1 cause of "male missing" bugs across all Krea2 checkpoints, especially when using merged NSFW LoRA checkpoints (pornmasterKrea2, moodyKrea2Mix).

## Verification

After editing templates:
1. Generate a 3-frame sequence with edited template
2. Compare facial features across frames - should match reference image
3. Check that pose/action/emotion are still being captured correctly
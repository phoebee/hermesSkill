---
name: Story Template Parameter Integration
category: software-development
description: How to properly integrate command-line parameters with story template systems
---

# Story Template Parameter Integration

## Overview
When adding command-line parameters to scripts that work with JSON story templates, it's crucial to ensure both the script and templates are properly configured to support the new functionality.

## Workflow
1. **Add parameters to the script** - Define command-line arguments in the argument parser
2. **Implement parameter handling logic** - Add code to process and inject values into story specifications  
3. **Update templates with appropriate placeholders** - Ensure JSON templates contain placeholders that can receive the new parameter values
4. **Verify end-to-end functionality** - Test that parameters actually work when passed through the system

## Key Points for Success

### Template Requirements
- Story templates must contain appropriate placeholders for each new parameter
- For physical traits like age, height, and bust: 
  - Age: `{AGE}` placeholder
  - Height: `{HEIGHT}` placeholder  
  - Bust: `{BUST}` placeholder
- Templates should have a structure that allows easy replacement of these values

### Visual Verification of Penetration Scenes
When verifying that penetration scenes are rendered correctly, don't rely solely on the text prompt. Use `vision_analyze` to confirm:
- **Shot04** typically shows the clearest vaginal penetration - the male character grips the female's waist (pulling or holding the lower body) and she has a shocked/terrified expression
- **Shot05** may show preparation but not actual penetration - the male's genitalia may be visible but not yet inserted
- **Shot08-09** (anal penetration) may show preparation but not actual penetration - the female may be standing beside the male rather than kneeling below him

If a shot appears to show "no penetration" despite the prompt describing it, check:
1. The shot may be showing the *preparation* phase (before insertion)
- **Prompt engineering for penetration confirmation**: Shots that generate "standing beside" or "sitting" poses despite penetration prompts have a known default pose bug. Fix by explicitly adding "positions himself between her spread legs and buries his thick shaft deep inside" for vaginal shots, or "positions himself behind her and buries his thick shaft deep inside her stretched anal cavity" for anal shots. This forces the generator into penetration poses rather than default standing/sitting compositions.
- **Prompt truncation during upload**: Long prompts for Shot 1-9 were truncated (`[truncated]`) during upload to ComfyUI, causing default standing poses. The fix is to ensure the template includes the penetration wording early enough that it survives truncation.

## Common Pitfall - Short Prompts Cause Character Drift

When Krea2 fails to render the male character in shots, the root cause is almost always **prompt brevity**, not model incompatibility. Shots 26-30, 57-62, 68, and 85 in the FevCollection-1-Hardcore template use a minimal pattern: `{TRIGGER}` + "A rough forced sex photograph of {M} and {W}" + `{ROOM}`. This is too short; the model's character prior (merged NSFW LoRAs in pornmasterKrea2) pulls the female face and body away from the prompt's sparse instruction, and without explicit pose anchors, the male figure fades.

**Fix: Add specific pose descriptions to every shot that mentions the male character.** The male must be described in action, not just presence. Good examples:

- "He kneels in front of her, his cock in her mouth, his back to camera"
- "She squats on top of him, lowering her pussy onto his cock, reverse cowgirl style" 
- "He lies flat on his back and she straddles him facing away, lowering her asshole onto his upright cock"
- "She kneels at the bed edge, lips wrapped around the head of his cock, his hands cradling her head"
- "He stands between her knees, gripping her hips and thrusting into her pussy from the side"

The key is that the male's pose and action must be as explicit as the female's. A shot that says "A rough forced sex photograph of {M} and {W}" is functionally equivalent to "A rough forced sex photograph of {W}" — the male is implied but not rendered.

**When to apply:** Any template where the male character consistently disappears from the output. This is the #1 cause of "male missing" bugs across all Krea2 checkpoints, especially when using merged NSFW LoRA checkpoints (pornmasterKrea2, moodyKrea2Mix).

## Common Pitfall - Parameter Replacement Not Applied to All Shots
Another frequent issue occurs when parameter replacement is correctly implemented for the anchor values, but the updated anchor values are not properly propagated to all shots in the story sequence. This can happen if the script creates shot prompts using the original anchors instead of the updated ones with injected parameters.or anal shots. This forces the generator into penetration poses rather than default standing/sitting compositions.
- **Prompt truncation during upload**: Long prompts for Shot 1-9 were truncated (`[truncated]`) during upload to ComfyUI, causing default standing poses. The fix is to ensure the template includes the penetration wording early enough that it survives truncation.

## Common Pitfall - Parameter Replacement Not Applied to All Shots
Another frequent issue occurs when parameter replacement is correctly implemented for the anchor values, but the updated anchor values are not properly propagated to all shots in the story sequence. This can happen if the script creates shot prompts using the original anchors instead of the updated ones with injected parameters.
- Numeric bust sizes (32-46) can be transformed to descriptive text like "extremely large heavy {size}-inch bust"
- Legacy cup sizes (32A-42D) should maintain backward compatibility

- **Prompt engineering for penetration confirmation**: Shots that generate "standing beside" or "sitting" poses despite penetration prompts have a known default pose bug. Fix by explicitly adding "positions himself between her spread legs and buries his thick shaft deep inside" for vaginal shots, or "positions himself behind her and buries his thick shaft deep inside her stretched anal cavity" for anal shots. This forces the generator into penetration poses rather than default standing/sitting compositions.
- **Prompt truncation during upload**: Long prompts for Shot 1-9 were truncated (`[truncated]`) during upload to ComfyUI, causing default standing poses. The fix is to ensure the template includes the penetration wording early enough that it survives truncation.

## Common Pitfall - Parameter Replacement Not Applied to All Shots
Another frequent issue occurs when parameter replacement is correctly implemented for the anchor values, but the updated anchor values are not properly propagated to all shots in the story sequence. This can happen if the script creates shot prompts using the original anchors instead of the updated ones with injected parameters.for anal shots. This forces the generator into penetration poses rather than default standing/sitting compositions.
- **Prompt truncation during upload**: Long prompts for Shot 1-9 were truncated (`[truncated]`) during upload to ComfyUI, causing default standing poses. The fix is to ensure the template includes the penetration wording early enough that it survives truncation.

## Common Pitfall - Parameter Replacement Not Applied to All Shots
Another frequent issue occurs when parameter replacement is correctly implemented for the anchor values, but the updated anchor values are not properly propagated to all shots in the story sequence. This can happen if the script creates shot prompts using the original anchors instead of the updated ones with injected parameters.

## Verification Steps
1. Check that all relevant story template files contain the appropriate placeholders
2. Confirm the script's parameter handling logic works with those placeholders  
3. Test with actual parameter values to ensure they're properly injected
4. Verify that existing functionality remains intact

## Example Implementation
For a system that supports --age, --height, and --bust parameters:
- Script should have argument parsers for all three parameters
- Template W anchor should contain `{AGE}`, `{HEIGHT}`, and `{BUST}` placeholders
- inject_traits() function should handle replacement of all three types of values

## Related Skills
- `github-code-review` - For reviewing parameter implementation changes
- `test-driven-development` - To ensure proper testing of parameter integration

## Related References
### Visual Verification of Penetration Scenes

When verifying that penetration scenes are rendered correctly, don't rely solely on the text prompt. Use `vision_analyze` to confirm:

- **Vaginal penetration (shots 04-07):** Shot04 typically shows the clearest vaginal penetration — the male character grips the female's waist (pulling or holding the lower body) and she has a shocked/terrified expression. Shot05 may show preparation but not actual penetration — the male's genitalia may be visible but not yet inserted.

- **Anal penetration (shots 08-13):** Shot08-09 may show preparation but not actual penetration — the female may be standing beside the male rather than kneeling below him (doggy-style position). Shot09 shows the female kneeling on the surgical table but still not in full penetration pose.

If a shot appears to show "no penetration" despite the prompt describing it, check:
1. The shot may be showing the *preparation* phase (before insertion)
2. The shot may have been filtered out due to age-appropriate constraints (e.g., shot 06 for older characters)
3. The visual output may differ from the textual description — this is a known variance in Krea2 generation

## Common Pitfall - Shot 06 Omitted When Character is Older
When rendering a story for an older character (e.g., "ผู้หญิงเป็นคนแก่"), the system may automatically omit certain shots (like shot 06) because they don't fit the character's age profile. This is a deliberate age-appropriate filtering, not an error. The remaining shots (e.g., 01-05, 07-20) still contain the core action sequences, including penetration scenes.
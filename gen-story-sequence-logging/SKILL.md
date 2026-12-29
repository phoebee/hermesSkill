---
name: gen-story-sequence-logging
description: Add detailed logging to gen_story_sequence.py to capture command, parameters, and replaced prompts
---

# gen-story-sequence-logging

This skill describes how to add detailed logging to the `gen_story_sequence.py` script to capture command information, parameters, and replaced prompts.

## What This Enhancement Does

The enhancement adds a new log file called `command_and_parameters.log` that is created alongside each story generation run. This file contains:

1. **Command Line**: Complete command with all arguments used
2. **Parameters**: All parameter values passed to the script  
3. **Replaced Prompts**: Final prompts after placeholder substitution
4. **Story Information**: Details about the story specification and generation settings
5. **Parameter Replacement Behavior**: Documentation of how character traits are substituted

## Implementation Details

The modification is made in the `main()` function of `gen_story_sequence.py`:

1. After all parameter processing but before workflow loading, a new log file is created
2. The file captures:
   - The exact command line invocation
   - All parameter values (character, UNet, recipe, seed, etc.)
   - Final prompts with placeholders replaced
   - Story metadata including workflow and recipe details
   - Details about parameter replacement behavior

## Parameter Replacement Behavior

The system supports dynamic replacement of character traits through placeholders in story templates:

- **Placeholders**: `{AGE}`, `{HEIGHT}`, `{BUST}` 
- **Replacement Process**: Parameters passed via CLI arguments (`--age`, `--height`, `--bust`) are substituted for their respective placeholders
- **Key Point**: The replacement must be applied consistently across all shots to ensure parameter values appear correctly in generated prompts

**Example:**
```
Command: python gen_story_sequence.py story.json --age 16 --height 148 --bust 42D
Template: A {AGE} year old woman with {HEIGHT} height and {BUST} size
Result:   A 16 year old woman with 148 height and 42D size
```

**Important Note**: The original implementation had a bug where updated parameter values were not consistently applied to all shots. This has been fixed in the current version.

## Parameter Replacement Behavior

The system supports dynamic replacement of character traits through placeholders in story templates:

- **Placeholders**: `{AGE}`, `{HEIGHT}`, `{BUST}` 
- **Replacement Process**: Parameters passed via CLI arguments (`--age`, `--height`, `--bust`) are substituted for their respective placeholders
- **Key Point**: The replacement must be applied consistently across all shots to ensure parameter values appear correctly in generated prompts

**Example:**
```
Command: python gen_story_sequence.py story.json --age 16 --height 148 --bust 42D
Template: A {AGE} year old woman with {HEIGHT} height and {BUST} size
Result:   A 16 year old woman with 148 height and 42D size
```

**Important Note**: The original implementation had a bug where updated parameter values were not consistently applied to all shots. This has been fixed in the current version.

## Example Output

```
Command Line:
  python gen_story_sequence.py story.json --character AsianGirl2 --seed 99999 --age 20 --height 165cm --bust C-cup

Parameters:
  Story: story.json
  Character: AsianGirl2
  UNet: None
  Recipe: krea2_raw
  Seed: 99999
  Size: [512, 768]
  No Wait: True
  No Upscale: False
  Smoke: None

Replaced Prompts:
  Shot 01: A beautiful young woman with A young 20 year old Asian girl with 165cm height and C-cup bust size standing in a garden with flowers, cinematic lighting
  Shot 02: The same girl looking at the camera with a gentle smile, soft focus background

Story Information:
  Name: story
  Workflow: workflow.json
  Recipe: krea2_raw
  Unet: (workflow default)
  Lora: Character\Krea2\AsianGirl2.safetensors
  Negative: low quality, blurry, bad anatomy
  Recipe details: sampler=euler, scheduler=simple, steps=30, cfg=2.0
```

## Benefits

- **Debugging**: Easily see exactly how a run was configured
- **Audit Trail**: Track parameter changes across different runs  
- **Reproducibility**: Recreate exact conditions for troubleshooting
- **Analysis**: Useful for performance analysis and optimization
- **Parameter Understanding**: Clear documentation of how character traits are substituted

This enhancement follows the existing code patterns and maintains backward compatibility.
# Shot Indexing

## Overview

When working with JSON story templates and `gen_story_sequence.py`, the `shots` array uses **1-based shot numbers** (`n`) and **seed** fields, and requires passing the **full file path** to the template.

## Key Points

### Shot Structure

Each shot in the template JSON has this structure:

```json
{
  "n": 1,              // 1-based shot number (required)
  "seed": 910017,      // seed for reproducibility (optional, -1 for random)
  "text": "Full prompt text with {TRIGGER}, {AGE}, etc."
}
```

The `gen_story_sequence.py` script:
- Parses the `shots` array
- Injects `{TRIGGER}`, `{AGE}`, `{HEIGHT}`, `{BUST}` into the `text` field
- Generates the actual API prompt for each shot

### Template File Path

**Must pass the full file path**, not just the filename:

```bash
# ✅ Correct - full path
python gen_story_sequence.py --template F:\AI\Tools\story_templates\krea2_constrained_victim_20shots.json

# ❌ Incorrect - just filename
python gen_story_sequence.py --template krea2_constrained_victim_20shots.json
```

This is because the script needs to read and parse the JSON file to extract the shot data.

### Parameter Injection Flow

1. User passes `--age 14 --bust "small petite" --height "petite"`
2. Script reads the template JSON file
3. For each shot, replaces placeholders in the `text` field with actual values
4. Builds the API prompt with all injected parameters
5. Sends to ComfyUI for generation

## Common Pitfall

The template JSON uses **1-based shot numbers** (`n: 1, 2, 3, ...`) which are required for proper shot indexing in the generation pipeline. Shots without a value for `n` may be skipped or indexed incorrectly.

## Related
- [Parameter Replacement Bug](references/parameter-replacement-bug.md) - Details on a common pitfall where parameter values are injected but not properly propagated to all shots in a story sequence
- [ComfyUI](comfyui) - The target generation engine for story templates
---
name: json-template-parameter-update
version: 0.1.1
description: Process for updating JSON story templates to support command-line and GUI parameter placeholders
tags: [json, template, configuration, placeholder, gui]
category: software-development
---

# JSON Template Parameter Update

This skill covers the process of updating JSON story template files to support command-line and GUI parameters through placeholder injection.

## Workflow

1. **Identify template files**: Locate all JSON story template files that need parameter placeholders
2. **Analyze existing structure**: Examine W anchor content for physical description patterns
3. **Add placeholders**: Insert `{AGE}`, `{HEIGHT}`, and `{BUST}` placeholders where appropriate
4. **Verify consistency**: Ensure all templates follow the same pattern

## Key Techniques

### Placeholder Replacement Strategy
When updating templates, replace hardcoded values with placeholders:
- Replace "155cm tall" → "{HEIGHT} tall"
- Replace "39-inch bust" → "{BUST}"
- Maintain existing `{AGE}` placeholder where present

### Implementation Approaches
There are multiple ways to implement parameter handling:
1. **Command-line interface** - Using argparse to accept parameters and inject them into templates
2. **GUI interface** - Using tkinter or similar frameworks with combo boxes for intuitive parameter selection
   - Age: 14-25 years (combo box)
   - Height: 145-165 cm (combo box) 
   - Bust Size: 32A to 42D (combo box)

The GUI approach provides a user-friendly way to select parameters, especially when dealing with discrete value ranges like age and height.

### File Processing Approach
Use systematic batch processing for multiple files:
```bash
# Process all JSON templates in directory
for file in story_templates/*.json; do
  # Update placeholders in each file
done
```

## Anchor Propagation Pattern

When one template file becomes the canonical source for anchor definitions, propagate those anchors to all other template files:

1. **Read the source template's anchors**: Load and extract the `anchors` object from the reference file
2. **Update each target template's anchors**: Replace or add missing anchors in every other JSON template file
3. **Replace hardcoded descriptions with anchor references**: Search shots for hardcoded physical descriptions (e.g., "large bust", "very short stature") and replace them with appropriate anchor tokens like `{BUST}`, `{HEIGHT}`
4. **Ensure consistent suffix across all shots**: Every shot should end with the standard suffix pattern including outfit, pussy state, pubic hair, and quality anchors: ` {OUTFIT_CLOTHED}. {PUSSY_CLOSED} {PUBIC} {Q}` (or appropriate variants like `{OUTFIT_PARTIAL}`, `{PUSSY_SPREAD}`)

### Python Implementation Example
```python
import json
import os

# Load source anchors from reference template
with open('reference_template.json', 'r') as f:
    source = json.load(f)
source_anchors = source['anchors']

for filepath in os.listdir('.'):
    if not filepath.endswith('.json'):
        continue
    
    with open(filepath, 'r') as f:
        data = json.load(f)
    
    # Update anchors
    for anchor_name, anchor_value in source_anchors.items():
        data['anchors'][anchor_name] = anchor_value
    
    # Add suffix to shots missing it
    for shot in data['shots']:
        text = shot['text']
        has_suffix = '{Q}' in text[-200:] and ('{OUTFIT_CLOTHED}' in text or '{OUTFIT_PARTIAL}' in text)
        if not has_suffix:
            shot['text'] = text + " {OUTFIT_CLOTHED}. {PUSSY_CLOSED} {PUBIC} {Q}"
    
    with open(filepath, 'w') as f:
        json.dump(data, f, indent=2)
```

### Verification Pattern
After updating, verify every shot across all files has the complete suffix pattern by checking for `{OUTFIT_*}`, `{PUSSY_*}`, and `{Q}` in the last 200 characters of each shot text. Do not assume a single pass completed everything — always run a verification pass before declaring success.

## Pitfalls to Avoid

1. **Incomplete replacement**: Ensure all physical description patterns are updated consistently
2. **Missing placeholders**: Verify that all three required placeholders (`{AGE}`, `{HEIGHT}`, `{BUST}`) are present
3. **Template-specific variations**: Some templates may have different wording that needs careful handling during replacement
4. **Inconsistent parameter handling**: Make sure both CLI and GUI implementations handle the same parameters consistently
5. **Single-pass assumption**: Batch updates often miss edge cases on the first pass — always verify after applying changes
6. **Don't confuse template files with scripts**: Story templates live in `story_templates/*.json`, not in a script file called `gen_story_sequence.py`. The actual generator script is separate and reads these JSON files as input. Always clarify which layer you're working on (template vs script vs server).

## Related Tools

- `read_file`: To examine template content
- `patch`: To update JSON files with new placeholder patterns
- `search_files`: To locate all relevant template files
- `execute_code`: For batch processing of multiple files

## Verification Steps

1. Confirm each template contains `{AGE}`, `{HEIGHT}`, and `{BUST}` placeholders
2. Verify the Python script has corresponding command-line arguments
3. Test parameter injection functionality works correctly with updated templates
4. Validate that GUI applications can properly select and pass parameters
5. Run verification pass after batch updates to catch any shots missing suffix patterns

## Related Tools

- `read_file`: To examine template content
- `patch`: To update JSON files with new placeholder patterns
- `search_files`: To locate all relevant template files
- `execute_code`: For batch processing of multiple files
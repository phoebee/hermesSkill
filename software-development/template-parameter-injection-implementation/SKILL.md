---
name: template-parameter-injection-implementation
version: 0.1.0
description: Best practices for implementing parameter injection in scripts that work with JSON templates containing placeholders
category: software-development
---

# Template Parameter Injection Implementation

## Overview
When implementing parameter injection functionality in scripts that process JSON story templates containing placeholders, it's essential to use the correct approach for replacing placeholder values.

## Key Insight
A common mistake is using regex patterns designed for natural language text to replace template placeholders. This fails when templates use simple placeholder formats like `{AGE}`, `{HEIGHT}`, `{BUST}` instead of natural language patterns like "27-year-old" or "165cm tall".

## Problem Pattern
In scripts like `gen_story_sequence.py`, the original implementation used regex:
```python
# INCORRECT - for placeholder templates
desc = re.sub(r'\b\d{1,3}-year-old\b', f'{age}-year-old', desc)
```

But JSON templates contain placeholders like:
```json
"W": "A {AGE}-year-old woman with {HEIGHT} height and {BUST} bust."
```

## Solution Pattern
Use string replacement instead of regex for placeholder templates:
```python
# CORRECT - for placeholder templates  
if age is not None and age != "":
    desc = desc.replace('{AGE}', str(age))
if height is not None and height != "":
    desc = desc.replace('{HEIGHT}', str(height))
if bust is not None and bust != "":
    desc = desc.replace('{BUST}', str(bust))
```

## Best Practices

1. **Match the template format**: Use string replacement for `{PLACEHOLDER}` formats
2. **Handle edge cases**: Check for `None` or empty values before replacing
3. **Type conversion**: Convert parameter values to strings as needed
4. **Preserve original**: Only replace when actual values are provided
5. **Parameter transformation**: Consider transforming parameter values for better clarity (e.g., converting "39A" to "39A cup breast size") before injection

For examples of parameter transformation, see `references/bust-size-transformation.md`.

## Advanced Pattern: Numeric Range Transformation

In some cases, parameters may use numeric ranges that need to be converted to descriptive text for better clarity. For example:
- When a numeric value from 32-46 is provided, it should be transformed to "extremely large heavy {size}-inch bust"
- This allows the parameter to be more user-friendly while producing clear descriptive output

Example implementation:
```python
# Convert numeric bust sizes (32-46) to descriptive text
if bust_value.isdigit() and 32 <= int(bust_value) <= 46:
    return f"extremely large heavy {bust_value}-inch bust"
For examples of parameter transformation, see `references/bust-size-transformation.md` and `references/numeric-bust-size-transformation.md`.

## Related Skills
- `json-template-parameter-update` - For updating templates with placeholders
- `github-code-review` - For reviewing implementation changes
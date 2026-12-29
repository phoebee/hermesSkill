# Example Fix for Parameter Injection

## Problem
In `gen_story_sequence.py`, the `inject_traits()` function was using regex patterns designed for natural language text instead of placeholder replacement.

**Original (broken) code:**
```python
def inject_traits(description, age=None, height=None, bust=None):
    desc = description
    
    # Age: replace patterns like "27-year-old", "a 35 year old", "age 40"
    if age:
        desc = re.sub(r'\b\d{1,3}-year-old\b', f'{age}-year-old', desc)
        desc = re.sub(r'\ba \d{1,3} year old\b', f'a {age} year old', desc)

    # Height: replace patterns like "165cm tall", "170 cm tall"
    if height:
        desc = re.sub(r'\b\d{2,3}\s?cm\s+tall\b', f'{height}', desc)

    # Bust: complex insertion logic
    if bust:
        # ... complex regex logic

    return desc
```

**Fixed code:**
```python
def inject_traits(description, age=None, height=None, bust=None):
    desc = description
    
    # Replace placeholders like {AGE}, {HEIGHT}, {BUST}
    if age is not None and age != "":
        desc = desc.replace('{AGE}', str(age))
    if height is not None and height != "":
        desc = desc.replace('{HEIGHT}', str(height))
    if bust is not None and bust != "":
        desc = desc.replace('{BUST}', str(bust))

    return desc
```

This change ensures that parameters like `--age 14`, `--height 146`, `--bust 32A` are properly injected into templates containing `{AGE}`, `{HEIGHT}`, `{BUST}` placeholders.
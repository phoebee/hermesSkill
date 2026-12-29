# Bust Size Parameter Transformation Example

In some cases, parameter values may need transformation for better clarity or compatibility before injection into templates.

## Example: Bust Size Conversion

When working with parameters like bust sizes, raw values such as "39A" might be less descriptive than transformed values like "39A cup breast size".

### Implementation Pattern:
```python
def get_bust_size_description(bust_value):
    """Convert bust size value to descriptive text"""
    if not bust_value:
        return ""
    
    # Map bust sizes to descriptive strings
    bust_descriptions = {
        '32A': '32A cup breast size',
        '32B': '32B cup breast size',
        # ... other sizes
        '42D': '42D cup breast size'
    }
    
    return bust_descriptions.get(bust_value, bust_value)

# In main function:
if args.bust:
    args.bust = get_bust_size_description(args.bust)
```

This approach allows raw parameter values to be transformed into more descriptive text for better clarity in generated prompts.
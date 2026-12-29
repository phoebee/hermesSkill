# Numeric Bust Size Transformation

A specific case where numeric parameter values (32-46) are transformed to descriptive text for better clarity in generated prompts.

## Problem
When users select numeric bust sizes from a dropdown, raw numeric values like "39" don't provide clear context in generated prompts. The system needs to convert these into descriptive text.

## Solution Pattern
Convert numeric bust sizes to descriptive format: "extremely large heavy {size}-inch bust"

### Implementation Example:
```python
def get_bust_size_description(bust_value):
    """Convert bust size value to descriptive text"""
    if not bust_value:
        return ""
    
    # For single digit values (32-46), create the required descriptive text
    if bust_value.isdigit() and 32 <= int(bust_value) <= 46:
        return f"extremely large heavy {bust_value}-inch bust"
    
    # For legacy cup sizes, keep original behavior
    bust_descriptions = {
        '32A': '32A cup breast size',
        '32B': '32B cup breast size',
        '32C': '32C cup breast size',
        '32D': '32D cup breast size',
        '34A': '34A cup breast size',
        '34B': '34B cup breast size',
        '34C': '34C cup breast size',
        '34D': '34D cup breast size',
        '36A': '36A cup breast size',
        '36B': '36B cup breast size',
        '36C': '36C cup breast size',
        '36D': '36D cup breast size',
        '38A': '38A cup breast size',
        '38B': '38B cup breast size',
        '38C': '38C cup breast size',
        '38D': '38D cup breast size',
        '40A': '40A cup breast size',
        '40B': '40B cup breast size',
        '40C': '40C cup breast size',
        '40D': '40D cup breast size',
        '42A': '42A cup breast size',
        '42B': '42B cup breast size',
        '42C': '42C cup breast size',
        '42D': '42D cup breast size'
    }
    
    return bust_descriptions.get(bust_value, bust_value)
```

## Usage
When a user selects "39" from the dropdown:
1. Frontend sends "39" as the parameter
2. Python script converts to "extremely large heavy 39-inch bust"
3. This descriptive text is injected into the story template

This pattern allows numeric user input while producing clear, descriptive output in prompts.
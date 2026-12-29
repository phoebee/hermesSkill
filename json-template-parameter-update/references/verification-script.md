# Template Verification Script

This script verifies that all JSON story templates contain the required placeholders.

## Usage

```python
import json

def verify_placeholders(template_file):
    with open(template_file, 'r') as f:
        data = json.load(f)
    
    w_text = data['anchors']['W']
    has_age = '{AGE}' in w_text
    has_height = '{HEIGHT}' in w_text
    has_bust = '{BUST}' in w_text
    
    return has_age and has_height and has_bust
```

## Verification Process

1. Check all JSON files in template directory
2. For each file, verify W anchor contains all three placeholders
3. Report any files missing required placeholders
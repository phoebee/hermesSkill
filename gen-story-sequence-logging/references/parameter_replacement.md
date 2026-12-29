# Parameter Replacement Behavior

## Overview
The parameter replacement functionality allows dynamic substitution of character traits (age, height, bust) into story templates. This system enables generation of variations with different physical characteristics without modifying the base template files.

## How It Works

### Template Placeholders
Story templates use specific placeholders in their anchor definitions:
- `{AGE}` - for character age
- `{HEIGHT}` - for character height  
- `{BUST}` - for character bust size/description

### Replacement Process
When command-line parameters are provided, the system performs replacement as follows:

**Input:** 
```
--age 16 --height 148 --bust 42D
```

**Process:**
1. The system identifies placeholders in the template's W anchor
2. It replaces `{AGE}` with "16"
3. It replaces `{HEIGHT}` with "148" 
4. It replaces `{BUST}` with "42D"

**Example Before/After:**
```
Before: A {AGE} year old woman with {HEIGHT} height and {BUST} size
After:  A 16 year old woman with 148 height and 42D size
```

### Special Handling
The system handles several edge cases:
- **Partial replacement**: Only provided parameters are replaced
- **Empty values**: Empty string values result in empty replacements
- **No parameters**: If no parameters are provided, original placeholders remain

## Benefits of This Approach
1. **Consistent behavior**: All shots in a sequence use the same parameter values
2. **Template reusability**: Same template can generate multiple variations
3. **Dynamic generation**: No need to maintain separate templates for each variation
4. **Clean prompts**: Parameters are directly substituted without additional formatting

## Usage Example
```
python gen_story_sequence.py krea2_bedroom_newposes30_landscape.json --age 16 --height 148 --bust 42D
```

This will generate a story sequence where all shots reference a 16-year-old woman who is 148cm tall with a 42D bust size.

## Important Implementation Note
The original implementation had a bug where updated parameter values were not consistently applied to all shots. This has been fixed in the current version of the script.
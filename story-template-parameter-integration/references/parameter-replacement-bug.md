# Parameter Replacement Bug in Story Template Systems

## Problem Description
When integrating command-line parameters with story template systems, a common bug occurs where parameter values are correctly parsed and injected into anchor values but aren't properly propagated to all shots in the story sequence. This results in the same parameter values being used across all shots instead of different values for each shot.

## Root Cause Analysis
In the specific case analyzed, the `gen_story_sequence.py` script was correctly implementing parameter injection into the W anchor using the `inject_traits()` function. However, when creating shot prompts, it was still using the original `anchors["W"]` value instead of the updated value with injected parameters.

## Fix Strategy
The solution involves ensuring that:
1. All parameter values are properly injected into the anchor templates
2. The updated anchor values (with injected parameters) are used when generating prompts for all shots
3. The parameter replacement logic correctly handles all placeholders in the template

## Example of Problematic Code
```python
# Before fix - problematic approach
anchors["W"] = inject_traits(anchors.get("W", ""), age, height, bust)
shots = [(s["n"], s["text"].format(**anchors), s.get("seed", seed)) for s in spec["shots"]]
```

## Example of Corrected Code
```python
# After fix - proper approach  
updated_w = anchors.get("W", "")
if any([age, height, bust]):
    updated_w = inject_traits(updated_w, age, height, bust)
    
updated_anchors = anchors.copy()
updated_anchors["W"] = updated_w
shots = [(s["n"], s["text"].format(**updated_anchors), s.get("seed", seed)) for s in spec["shots"]]
```

## Verification Steps
1. Test with different parameter values (age, height, bust) 
2. Verify that each shot shows the correct parameter values
3. Confirm that the generated prompts contain the expected replaced values
4. Ensure existing functionality remains intact
---
name: json-patch-quirks
description: |
  Specialized patterns for patching JSON files with the Hermes patch tool.
  Captures the `{"n": ...}` malformed structure quirk and best practices.
version: 1.0.0
metadata:
  hermes:
    tags: [json, patch, editing, file-operations]
    category: file-editing
---

# JSON Patch Quirks & Best Practices

## The `{"n": ...}` Malformed Pattern

When reading JSON files with pagination (`read_file` with `offset`/`limit`), you may encounter lines that start with `{"n":` instead of `"n":`. This is a **malformed line** where an extra `{` was inserted.

**Example:**
```json
"n": 25, "seed": 1234,
{"n": 26, "seed": 5678,  ← malformed: starts with {"n":
"text": "..."
}
```

**Fix:** Patch with `mode='replace'` using the full malformed line as `old_string`:

```
{"n": 26, "seed": 5678, "text": "..."}
→
"n": 26, "seed": 5678, "text": "..."
```

The patch engine will match this exactly and replace it correctly.

## Key Pitfall: Always Include Surrounding Context

When using `mode='replace'`, the `old_string` MUST be unique in the file. Include 2-3 lines of context before and after the target line to avoid accidental replacements in similar-looking fields.

**Good:**
```
old_string = '{\n  "n": 26, "seed": 5678, "text": "..." }\n'
```

**Bad (fragile):**
```
old_string = '"n": 26, "seed": 5678, "text": "..."'
```

## Batch Patching Multiple Shots

When you need to patch N similar lines, use `write_file` for the final result rather than looping patches. The patch tool works well for 1-3 edits, but `write_file` is more reliable for larger changes.

## Workaround for Duplicate Strings

If `old_string` appears multiple times in the file and you want to replace all occurrences, use `replace_all=True`. This is safe because JSON objects are unique — the same shot object won't appear twice.

Example:
```python
patch(mode='replace', path=path, old_string='...full shot 1 text...', new_string='...modified text...', replace_all=True)
```

This is useful when you need to modify the same pattern across multiple shots (e.g., adding spanking horse to shots 1-2).

## Verification Pattern

After patching, always verify with a quick JSON load:

```python
import json
with open(path) as f:
    json.load(f)  # raises JSONDecodeError if malformed
```

## Anchor Tags for Krea2 Templates

When generating Krea2 story templates, ensure every shot (especially critical ones) includes these anchors:
- `{OUTFIT}` — outfit description
- `{ROOM}` — room/environment
- `{HER}` — character appearance
- `{LOOK}` — camera angle/view

Missing anchors cause Krea2 to forget characters or skip shots.
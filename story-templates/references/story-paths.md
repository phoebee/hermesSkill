# Story Template and Output Paths

## File Locations

### Story Templates
```
F:\AI\Tools\story_templates\
```
Contains JSON template files (35+ files):
- `krea2_bedroom_newposes30.json`
- `krea2_classroom_junitor_v5_20shots.json`
- `krea2_allholes_pornmaster_v3_62poses.json`
- `krea2_anal_pornmaster_v4_30poses.json`
- `krea2_3p_pornmaster_v6_45poses.json`
- ...etc.

### Output Directory
```
H:\AI\Output\
```
Each run creates timestamped folder:
```
H:\AI\Output\Story_<name>_<timestamp>\
├── Shot01_00001_.png
├── Shot02_00001_.png
├── ...
├── story_prompts.txt       # All prompts used
└── shot_prompt_ids.json    # API job IDs
```

## Documentation Files

Three separate MD files serve different purposes:

### 1. CLAUDE.md (133 lines)
**Path**: `F:\AI\CLAUDE.md`
**Purpose**: Prompt engineer rules for Krea2 prompts and story templates
**Contents**:
- Krea2 rules (cfg 1.0, no negative prompts, prompt structure)
- Template format (JSON structure)
- Scenes with man guidelines
- Checklist before answering
- 2 verified examples

### 2. CLAUDE.full-backup-2026-09-23.md (834 lines)
**Path**: `F:\AI\CLAUDE.full-backup-2026-09-23.md`
**Purpose**: Full stack documentation (backup)
**Contents**:
- Local AI stack configuration
- ComfyUI model paths
- Custom nodes installed
- Krea2 base models
- Character LoRAs
- GUI workflows
- Face pass workflow
- Pose transfer
- Story generation
- LoRA training

### 3. .hermes.md (23 lines)
**Path**: `F:\AI\.hermes.md`
**Purpose**: Hermes Agent-specific rules
**Contents**:
- Machine specs (Windows 11, RTX 4070 12GB)
- Main structure (ComfyUI, Models, Tools, Docs)
- Working rules (view real files first, hide tokens)
- Workflow format (GUI vs API)
- Git structure (ComfyUI has nested .git)

## Key Commands

### Generate story sequence
```bash
python F:\AI\Tools\gen_story_sequence.py <story.json> [--character AsianGirl2] [--smoke 1,8,17] [--no-wait]
```

### Check template validity
```bash
python F:\AI\Tools\Fable\check_template.py <file.json>
```

## Common Pitfalls

1. **Don't confuse the 3 MD files** — each serves different purpose
2. **Output goes to H: drive** (not F:), reformatted 2026-11-16
3. **Each run creates new timestamp folder** — originals untouched
4. **story_prompts.txt** contains all prompts used for that run
5. **shot_prompt_ids.json** maps shots to API job IDs for tracking

## Related Files

- `gen_story_sequence.py` — main story generation script (981 lines)
- `Krea2StoryMoody.py` — Moody checkpoint wrapper
- `Krea2StoryPornMaster.py` — Pornmaster checkpoint wrapper
- `Krea2StoryFaceFix.py` — Face re-pass tool
- `Krea2StoryDarkBeast.py` — DarkBeast checkpoint wrapper

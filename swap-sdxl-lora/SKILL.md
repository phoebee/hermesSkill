---
name: swap-sdxl-lora
description: Swap the character LoRA in a ComfyUI workflow in this stack (F:\AI / F:\AIOUTPUT), deriving the checkpoint and trigger word from the LoRA's own safetensors metadata rather than the workflow's labels, then verifying with a test generation. Use when the user asks to change/swap the model, LoRA, or character in a workflow, or names a LoRA (AsianGirl4, KRGRL, Ills_GoYounJung, ...) and a workflow to use it with.
---

# Swap the LoRA in a ComfyUI workflow

Run `F:\AI\Tools\swap_sdxl_lora.py`. It edits the workflow in place, backs it up, validates
the graph, and queues one test image through ComfyUI's `/prompt` API.

```
python F:\AI\Tools\swap_sdxl_lora.py <LoRAName> --workflow <Name.json> [--seed N] [--no-test]
```

`<LoRAName>` is a bare name — `AsianGirl4`, not a path. The script searches all of
`F:\AI\Models\LoRA` for it, so it works across `Character\SDXL\`, `Character\Illustrious\`,
`Character\Pony\`, and so on.

Test generations are the point of the tool, not a nicety. Do not pass `--no-test` unless the
user says they will run it in the GUI themselves, or ComfyUI is not running.

## Why this tool exists

Both of the things a LoRA swap has to get right **fail silently** — no error, no warning, a
perfectly plausible image that is simply wrong:

- **Checkpoint.** A LoRA trained on `bigasp_v20` patches cleanly into `sd_xl_base_1.0`: same
  SDXL family, identical tensor shapes. The only symptom is "the face doesn't look like the
  reference."
- **Trigger word.** If the prompt's trigger doesn't match the tag the LoRA was trained on, the
  LoRA's CLIP side barely fires. The MODEL side still works, so you get *something*.

Neither can be read off the workflow's node titles, filename, or `MarkdownNote` — all of those
have drifted in this repo before, and "fixing" a node to match a stale label has broken a
working workflow. The authoritative sources are inside the LoRA's safetensors header:

| Header field | What it settles |
|---|---|
| `ss_sd_model_name` | the exact checkpoint the LoRA was trained on |
| `ss_tag_frequency` | the real trigger tag |

The script reads both and rewrites `CheckpointLoaderSimple.ckpt_name`, `LoraLoader.lora_name`,
and the trigger token in the positive prompt to agree with them.

## What it changes, and what it deliberately does not

Changes: `lora_name`, `ckpt_name`, the `LoraLoader` node title, and **only the trigger token**
inside the positive prompt.

Leaves alone: the rest of the prompt body, the negative prompt, sampler settings, latent size,
and the `SaveImage` prefixes. The prompt is the user's writing — don't rewrite it. Note the
consequence: after a swap, output files still carry the old prefix. Point this out rather than
silently renaming it.

Trigger rewriting is a targeted substitution, not a prepend: it looks up the *outgoing* LoRA's
trigger tag, finds that token in the prompt, and replaces it in place, so the token keeps its
position at the front of the prompt where SDXL's CLIP actually weights it. It only prepends when
the outgoing trigger isn't present at all.

## Guard rails (the script aborts before touching anything)

- **Clip-skip family boundary.** Pony and Illustrious are NAI-lineage and need
  `CLIPSetLastLayer` at `-2`; bigASP, plain SDXL, and SD1.5 do not. Moving a LoRA across that
  boundary would need the graph rewired, not a widget changed, so the script refuses and tells
  you to use a workflow built for that family. It does **not** rewire the graph itself.
- **Checkpoint not installed.** If `ss_sd_model_name` names a checkpoint that isn't under
  `F:\AI\Models\Checkpoints`, it stops rather than leaving the workflow pointed at the wrong one.
- **Graph validation.** After editing, every link's origin/target slot must resolve both ways and
  no non-widget, non-optional input may be left unconnected. It also refuses any file that isn't
  in GUI workflow format (`nodes`/`links`), since writing API-prompt JSON into the workflows
  folder makes the GUI open a blank canvas with no error.

Aborts happen before the backup is written, so a rejected swap leaves the file byte-identical.

## Missing metadata

Some LoRAs have no usable header — the Stellar Blade Pony LoRAs report `ss_sd_model_name` as an
obfuscated `hollowstrawberry/67AB2F`, and several older ones carry no `ss_tag_frequency`. The
script prints a `WARNING` and leaves the checkpoint or prompt untouched rather than guessing.
When you see that warning, tell the user the swap could not be verified and that they should
confirm the checkpoint from the LoRA's Civitai page.

For trigger extraction it prefers the tag matching the LoRA's filename over the most frequent
tag, because generic tags (`1girl`, `solo`, `long hair`, `realistic`) usually outrank the real
trigger in `ss_tag_frequency`.

## After the swap

The script prints the test image paths under `F:\AIOUTPUT\Output\`. **Read the base (non-upscaled)
image** and check two things: the face matches the LoRA's character, and there is exactly one
subject. Report both to the user.

bigASP in particular twins the subject — two people in one frame — when the prompt contains
contradictions the model can only resolve by painting two figures. Two known causes, both
prompt-side: a scene element that implies a second body (`a large mirror ... reflecting her
figure`), and contradictory clothing states in one sentence (`wearing a t-shirt` + `full nude`).
Adding weighted `(solo:1.5), (1girl:1.5)` at the front helps, but only after the contradiction
itself is removed. If the test image comes back with two subjects, look at the prompt text
before touching cfg, sampler, or LoRA weight.

The ComfyUI GUI will not re-read a workflow file edited on disk while its tab is open — it
restores its own cached copy and a later GUI save silently reverts the swap. Tell the user to
push the file into the live graph from the browser console:

```js
const p = "workflows/<Name>.json";
const g = await (await fetch(`/api/userdata/${encodeURIComponent(p)}`)).json();
await window.app.loadGraphData(g);
```

## Auditing every workflow at once

To find existing mismatches rather than fix one, read each workflow's `CheckpointLoaderSimple`
and `LoraLoader` widgets and compare them against the LoRA header the same way. A 2026-07-10
sweep of this repo found five workflows with a wrong checkpoint or a stale trigger word — this
class of bug is common here, so audit after any manual edit session.
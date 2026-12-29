# Manga Page Panel Flow Pattern (User's Preferred Style)

## Core Principles
- **Wide → Narrow → Close → Action** — Establish context, then focus on character, then environmental tension, then resolution
- **4-6 panels per page** — Optimal pacing for storytelling; avoids rushing or thinness
- **Use single-character shots** — Isolate each character to build emotional clarity
- **Environmental storytelling** — Show tension through props (door knock), lighting, and spatial blocking

## JSON Structure Convention
```json
{
  "page": N,
  "scene": "description of setting",
  "characters": {
    "A": { "lora": "character_name", "desc": "full prompt" },
    "B": { "lora": "character_name", "desc": "full prompt" }
  },
  "rows": [
    [ { "id": "p1", "prompt": "...", "twochar": { "left": "A", "right": "B", "left_face": "...", "right_face": "..." } } ],
    [ { "id": "p2", "character": "A", "prompt": "...", "face": "..." } ],
    [ { "id": "p3", "character": "B", "prompt": "...", "face": "..." } ],
    [ { "id": "p4", "prompt": "...", "caption": "..." } ]
  ]
}
```

## Bubble Placement Rules
- Never place bubbles over faces
- Use `side: "left"` or `side: "right"` to anchor to character side
- For ambient sound/dialogue (e.g., "KNOCK KNOCK KNOCK"), use `side: "center"`
- Keep speech bubbles within one row of panels

## Threat/Dread Pattern (Pages 8-11)
1. **Disruption** — Wide shot: character enters aggressively with knife, enormous anatomy visible
2. **Reaction** — Character pushed backward, forced onto sofa
3. **Escalation** — Knife pressed against vulva, ready to thrust
4. **Climax** — Character straddles victim, knife in hand
5. **Climax continued** — Penis shoved into mouth, eyes bulging
6. **Resolution** — Victim sprawled on bed, eyes bulging, barely breathing

## Key Principles
- **Start wide, narrow down** — Establish context, then focus on faces/expressions for emotional impact
- **6-8 panels** — Tight pacing without rushing; 6 feels focused, 7-8 allows escalation, 9+ dilutes tension
- **Warm ambient light** — Consistently specify lighting (warm ambient, sunset glow) to maintain mood across panels
- **Explicit anatomy** — Clear vulva/vaginal descriptors when relevant
- **All characters defined upfront** — Even one-off characters need `lora` and `desc` in `characters` section
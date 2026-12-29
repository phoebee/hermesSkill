---
name: browser-tool-patterns
description: |
  Proven patterns and workarounds for using browser_* tools in Hermes.
  Captures transient errors, retry patterns, and tool-specific quirks.
version: 1.0.0
tags: [browser, tools, patterns, workarounds]
metadata:
  category: tools
  related_skills: [computer-use]
---

# Browser Tool Patterns (Hermes)

## Core pattern: First-call transient error for `npx` and `npm run`

When using `npx` to run CLI tools (Vite, Vercel CLI, etc.) or running
`npm run <script>` for the first time in a session, the call often fails
with an error about "foreground command" or "long-lived process". This
is because the package manager must pull and cache the package before
executing — a transient setup step, not a real failure.

### The pattern:

1. **Retry once** — run the same command again
2. **It works** — the package is now cached and runs normally

### Example from session:

```bash
# First call (fails)
npx vite --port 4040 --host
# → "Foreground command appears to start a long-lived server/watcher process"

# Retry (succeeds)
npx vite --port 4040 --host
# → Server starts at http://localhost:4040
```

This applies to all `npx` commands that need to download and cache
packages from the npm registry, as well as `npm run dev` after npm
install.

### For long-lived processes, use `background=true`:

When the command will run indefinitely (dev server, watcher, daemon),
always set `background=true` and `notify_on_complete=true`:

```bash
npm run dev --background=true notify_on_complete=true
```

## Local file URL pattern for `browser_navigate`

When working with local files on Windows, use `file:///` protocol to navigate
to files. This works reliably for:
- `.jpeg`, `.jpg` images
- `.png` images
- PDF files (if browser supports)
- Any file path

### Pattern:

```python
# Correct
browser_navigate(url="file:///C:/Development/examreviw/chinese/attachments/image0.jpeg")

# Also works on Windows with native paths (but forward slashes are safer)
browser_navigate(url="file:///c:/Development/examreviw/chinese/attachments/image0.jpeg")
```

### Snapshot behavior with images:

After `browser_navigate` to a local image file, `browser_snapshot` may return
`"(empty page)"` — **this is normal and expected**. The browser may not render
image content in the snapshot view, but the image is still fully accessible.

### Vision-first pattern for images (ESSENTIAL):

When the task is to read/analyze image content, use this sequence:
1. **`browser_navigate`** to the file URL (loads the image in browser context)
2. **`browser_vision`** to see and extract content visually
3. **`browser_vision`** (again) for additional visual details if needed

**Do NOT rely on `browser_snapshot`** — it may be empty for images.

### Vision-first pattern demonstrated:

```python
# From session: reading scanned Chinese vocabulary sheets
browser_navigate(url="file:///C:/Development/examreviw/chinese/attachments/image0.jpeg")
browser_vision(question="อ่านและสรุปเนื้อหาในภาพนี้ - มีตารางศัพท์ภาษาจีน, ข้อสอบ, หรือแบบฝึกหัดอะไรบ้าง?")
```

This works because `browser_vision` renders the page fully (lazy images load)
and extracts visual content, while `browser_snapshot` may show empty for images.

### For multiple images in sequence:

When processing multiple images from a folder:
1. Navigate to each image URL sequentially
2. Use `browser_vision` after each navigate
3. This is more reliable than trying to parse image URLs from `browser_get_images`
   when the images are just file paths

### Example workflow for scanning documents:

```python
# 1. Navigate to image
browser_navigate(url="file:///path/to/image0.jpeg")

# 2. Extract content visually
content = browser_vision(question="สรุปเนื้อหาในภาพนี้")

# 3. Continue to next image
browser_navigate(url="file:///path/to/image1.jpeg")
content += browser_vision(question="สรุปเนื้อหาในภาพนี้")
```

This lets you poll for output or wait for a completion signal while
doing other work.

This pattern is essential for: scanned documents, image-based PDFs, photos of text,
and any content where the visual information is the key data source.

This lets you poll for output or wait for a completion signal while
doing other work.

### Example from session:

```bash
# First call (fails)
npx vite --port 4040 --host
# → "Foreground command appears to start a long-lived server/watch process"

# Retry (succeeds)
npx vite --port 4040 --host
# → Server starts at http://localhost:4040
```

This applies to all `npx` commands that need to download and cache
packages from the npm registry.

## When to use `browser_*` tools vs `terminal`

| Task | Best tool | Why |
|---|---|---|
| Clicking, typing, scrolling in browser | `browser_click`, `browser_type`, `browser_scroll` | Native browser automation, more reliable |
| Inspecting page state / DOM | `browser_console` (with expression) | Direct DOM access |
| Getting list of images | `browser_get_images` | Built-in |
| Taking screenshot | `browser_vision` | Visual context |
| File operations on disk | `terminal` or `read_file`/`write_file` | Faster, simpler |
| Shell commands / builds | `terminal` | Full shell access |
| Driving native apps (Chrome, VS Code, etc.) | `computer_use` | GUI automation |

## Key technique discovered (2026-12-09): When web pages block simple requests (bot detection, rate limiting), the most reliable approach is:
1. Use `browser_navigate` to load the page first
2. Use `browser_vision` to see the content visually (bypasses HTML parsing issues)
3. Use `browser_get_images` to get image URLs directly from the page

This pattern works better than trying to parse HTML with BeautifulSoup/requests for lazy-loaded or bot-protected sites.

### Example workflow:

```python
# Instead of:
# requests.get(url) + BeautifulSoup parsing → fails on lazy loading

# Use:
browser_navigate(url)  # Load page
browser_vision(question="What images are on this page?")  # See visually
browser_get_images()  # Get direct URLs
```

### Why this works:
- `browser_vision` renders the page fully (lazy images load)
- `browser_get_images` extracts URLs from the rendered DOM
- No need to deal with bot detection or rate limiting

**Windows path handling:** Always use `os.path.join()` for cross-platform paths. Never hardcode `C:\\temp\\path` — it causes double-slash issues. The pattern `os.path.join(save_dir, filename)` produces correct paths.

**srcset parsing:** When encountering `data-srcset`, `srcset`, or multi-value image attributes, always take the first URL: `src.split(' ')[0]` (or handle `None` if no space).

After calling `browser_navigate`, you often don't need `browser_snapshot`
again — the navigate response already contains a compact page snapshot
with interactive elements and ref IDs. Use `browser_snapshot` with `full=true`
only when you need complete page content or after interactions that change
the page.

## DOM inspection via `browser_console`

Use `browser_console(expression="...")` to evaluate JavaScript in the
page context — full access to DOM, window, document. This is equivalent
to DevTools console and returns the result serialized as JSON.

Examples:
- `document.title`
- `document.querySelectorAll("a").length`
- `document.body.innerHTML` (careful with size)

## Visual debugging with `browser_vision`

When text snapshot misses important visual information (CAPTCHAs, visual
verification, complex layouts), use `browser_vision` with annotate=true
to get numbered overlay labels on interactive elements.

## Batch vision analysis pattern (NEW)

When the task is to compare multiple images against a set of expected prompts (e.g., verifying Krea2 story generation output), use this pattern:

1. **Navigate to first image** → `browser_navigate(url="file:///path/to/Shot01.png")`
2. **Analyze visually** → `browser_vision(question="Compare this image to the prompt: [prompt text]")`
3. **Repeat** for each image sequentially
4. **Summarize mismatches** → aggregate findings

**Key insight:** Each `browser_vision` call provides a complete visual analysis against the prompt, but the agent must explicitly state what to look for in the question parameter.

### Example workflow:

```python
# Batch verify 85 images against story template prompts
for i in range(1, 86):
    image_url = f"file:///path/to/Shot{i:02d}.png"
    prompt = f"Shot {i} prompt: [insert prompt text]"
    
    browser_navigate(url=image_url)
    result = browser_vision(question=f"Compare Shot {i:02d} to prompt: {prompt}. Note mismatches in character positioning, background details, facial expression, and presence of blood.")
    
    # Accumulate results for final summary
```

### Why this works:
- `browser_vision` renders each image and can be directed to look for specific elements
- The question parameter is the key — it must be specific enough to extract the needed comparison
- Sequential processing is more reliable than trying to batch multiple images at once

### Common mismatches to look for:
- Character positioning (centered vs offset)
- Background details (tree line, furniture placement)
- Facial expression (calm vs agony)
- Presence/absence of blood
- Action being performed (oral vs vaginal vs anal)
- Surface type (bed vs metal table)

This pattern is essential for: batch verification of AI-generated image sequences, quality assurance for story templates, and comparative analysis across multiple shots.
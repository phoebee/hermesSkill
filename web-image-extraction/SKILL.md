---
name: web-image-extraction
description: |
  Extract and download images from web pages for ML model training (Krea2, Stable Diffusion, etc.)
  Handles bot detection, rate limiting, and lazy loading patterns.
version: 1.0.0
tags: [web, images, scraping, extraction]
metadata:
  category: tools
  related_skills: [browser-tool-patterns]
---

# Web Image Extraction for ML Model Training

## Purpose

Extract 50+ images of specific characters/actors from web sources for training Krea2 or other diffusion models. Handle bot detection and rate limiting that block simple requests.

## Core Pattern (Discovered 2026-12-09)

1. **`browser_navigate(url)`** — Load page first
2. **`browser_vision(question)`** — See content visually (bypasses lazy loading)
3. **`browser_get_images()`** — Get direct URLs from rendered DOM

This pattern works better than BeautifulSoup/requests for:
- Lazy-loaded images (data-src, data-lazy-src)
- Client-side rendering
- Bot-protected sites
- Rate-limited APIs

## Sources Used in Session 2026-12-09

| Source | Status | Notes |
|---|---|---|
| Wikipedia | ✅ Success | 11 images (mostly thumbnails, but usable) |
| Netflix | ⚠️ Path issues | `data-srcset` with malformed URLs |
| Wikimedia Commons | ❌ HTTP 404 | File URL not valid |
| IMDb | ⚠️ HTTP 202 | Page not fully loaded |
| Pinterest | ⚠️ Requires login | Search returned empty |

## Key Techniques

### 1. srcset parsing
```python
# Always take first URL
src = src.split(' ')[0] if ' ' in src else src
# Handle missing 'https:' prefix
if not src.startswith('https'):
    src = 'https:' + src
```

### 2. Windows path handling
```python
# Use os.path.join — never hardcode
filepath = os.path.join(save_dir, filename)
# Never: "C:\\temp\\path\\file.jpg"
```

### 3. Error handling for file downloads
```python
try:
    with open(filepath, 'wb') as f:
        for chunk in resp.iter_content(chunk_size=8192):
            if chunk:
                f.write(chunk)
except Exception as e:
    print(f"File write error: {e}")
```

## Trigger Conditions

Use this skill when:
- Need 50+ images for ML model training
- Target is a specific character/actor from anime, series, or media
- Simple requests fail due to bot detection or lazy loading
- Need to compare multiple sources for coverage

## Workflow

1. Identify the actor/character and their known sources (Wikipedia, IMDb, Netflix, official sites)
2. Use browser tools to load each source
3. Extract image URLs via `browser_get_images()`
4. Download with proper error handling
5. Validate file sizes > 0

## Session Reference

- **Date:** 2026-12-09
- **Task:** Extract 50 images of Kento Yamazaki (Dr. Amamiya) from Alice in Borderland
- **Result:** 11 images successfully downloaded from Wikipedia
- **Key insight:** Browser tools bypass bot detection by simulating human interaction
---
name: web-image-search-and-download
description: |
  Search and download images from the internet using browser automation and
  Python scripting. Used for gathering training data for Krea2/SDXL models,
  creating reference images, and visual asset collection.
version: 1.0.0
tags: [web, images, download, browser, automation]
metadata:
  category: tools
  related_skills: [browser-tool-patterns, computer-use]
---

# Web Image Search and Download

## Core pattern

When you need images from the internet, use this two-pronged approach:

1. **Browser tools** — `browser_navigate`, `browser_vision` for visual inspection
2. **Python scripts** — `execute_code` with `requests`/`BeautifulSoup` for batch scraping

## Common pitfalls

- **reCAPTCHA** — Google Images and many sites trigger reCAPTCHA after 1-2 requests. This is normal; just try another site or use Wayback Machine.
- **403/404 on direct image URLs** — Many sites serve images with CORS restrictions or dynamic paths. Use Wayback Machine as fallback.
- **Single-page vs multi-page results** — Some sites load images via JavaScript (lazy load). Browser tools can't always extract these; use a Python script with `Selenium` instead.

## Recommended sources

| Source | Pros | Cons |
|---|---|---|
| Pinterest | Great for artistic styles, easy to find character references | Requires login for full results |
| Unsplash | High quality, free commercial use | Less variety for anime-style |
| Wayback Machine | Always accessible, historical snapshots | May not have the exact page you want |
| DeviantArt | Dedicated fan art, character-specific | Need to filter by user ratings |
| Google Images | Most comprehensive | reCAPTCHA, paywall on some results |

## Workflow

1. **Browser reconnaissance** — Navigate to a search page, capture with `browser_vision(annotate=True)` to see available images
2. **Extract URLs** — Use `browser_console(expression="document.querySelectorAll('img').forEach(i => console.log(i.src))")` to list image sources
3. **Batch download** — Use Python to fetch all images in parallel
4. **Verify** — Use `browser_vision` on each image to confirm quality

## Python script pattern

```python
import requests
from bs4 import BeautifulSoup
import os

def download_images(urls, output_dir="images"):
    os.makedirs(output_dir, exist_ok=True)
    for url in urls:
        try:
            resp = requests.get(url, timeout=10)
            if resp.status_code == 200:
                filename = os.path.join(output_dir, f"img_{url.split('/')[-1]}")
                with open(filename, "wb") as f:
                    f.write(resp.content)
                print(f"Saved: {filename}")
        except Exception as e:
            print(f"Failed: {url} - {e}")

# Usage
urls = [...]  # from browser_console or manual list
download_images(urls)
```

## Session-specific references

- `references/google-images-recaptcha.md` — When Google Images blocks you
- `references/wayback-machine-urls.md` — Archived URLs that still work
- `templates/image-downloader.py` — Boilerplate script for scraping
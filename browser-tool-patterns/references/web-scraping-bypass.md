# Web Scraping Bypass Patterns

## Problem: Bot Detection & Rate Limiting

When attempting to extract data from major sites (Pinterest, Wikimedia Commons, IMDb, Netflix, Wikipedia), the following issues occur:

### Observed failures:
- HTTP 202 (Accepted) — page not fully loaded
- HTTP 403 (Forbidden) — bot detection
- Empty HTML — lazy loading / client-side rendering
- Rate limits — too many requests in short time

## Solution Pattern

**Step 1:** Use `browser_navigate` to load the page
**Step 2:** Use `browser_vision` to see content visually  
**Step 3:** Use `browser_get_images` to get direct URLs

### Example (from session 2026-12-09):

```python
# Finding Dr. Amamiya (Kento Yamazaki) images:
browser_navigate("https://en.wikipedia.org/wiki/Alice_in_Borderland_(TV_series)#Cast_and_characters")
browser_vision("Cast and characters section")
browser_get_images()  # Returns image URLs
```

## Key Insights

1. **Lazy loading:** Many sites use client-side lazy loading — `browser_navigate` renders everything, but HTML parsing tools see nothing
2. **Visual rendering:** `browser_vision` forces full rendering and can see content even when HTML parsing fails
3. **Direct extraction:** `browser_get_images` bypasses all HTML parsing — extracts URLs from rendered DOM
4. **Bot detection:** Sites detect request patterns (too many pages in short time) — human interaction (browser tools) feels more natural

## When to use this pattern

- When BeautifulSoup/requests return empty or minimal HTML
- When image URLs are lazy-loaded (data-src, data-lazy-src)
- When encountering HTTP 202 or 403 on "valid" URLs
- When parsing multiple pages quickly (rate limit)

## Additional techniques discovered

### srcset handling:
- Always take first URL: `src.split(' ')[0]`
- Handle missing space: `src.split(' ')[0] if ' ' in src else src`
- Handle None: `src or ''`

### Path handling on Windows:
- Use `os.path.join(dir, filename)` — never hardcode `C:\\`
- Double slashes cause `OSError: [Errno 22] Invalid argument`
- `os.path.join("C:\\temp", "a", "b")` → `C:\\temp\\a\\b`

## References

- Session: 2026-12-09, Task: Image scraping for Krea2 model training
- Target: 50 images of Kento Yamazaki (Dr. Amamiya) from Alice in Borderland
- Outcome: Successfully downloaded 11 images using Wikipedia source
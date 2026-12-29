# Google Images reCAPTCHA

## Problem

When searching via `browser_navigate` → Google search → press Enter, you often hit a reCAPTCHA page instead of actual results. This happens after 1-2 requests and is a bot-detection mechanism.

## Solutions

1. **Try Pinterest first** — `https://www.pinterest.com/search/pins/?q=...` (requires login but works)
2. **Use Wayback Machine** — `https://web.archive.org/web/...` (no login needed)
3. **Direct image URLs** — Find .png, .jpg endpoints and fetch via Python
4. **Unsplash** — `https://unsplash.com/s/photos/...` (occasionally works)

## Example from session

```
Query: "alice in borderland Dr. Amamiya"
Result: reCAPTCHA page (no images shown)
Fallback: Wayback Machine → 302 redirect (no content)
Fallback: Pinterest → requires login
Fallback: Unsplash → 403 error
```

## Workaround

Use multiple sources in parallel:
- Browser for visual inspection
- Python for batch downloading known URLs
- Wayback Machine for historical snapshots
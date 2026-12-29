# Local File Navigation with Browser Tools

## Core Pattern

When working with local files (images, PDFs, scanned documents), use:

```python
browser_navigate(url="file:///C:/path/to/file.jpeg")
browser_vision(question="...")
```

## Key Findings from Session

1. **`browser_snapshot` may return "(empty page)" for local images** — this is normal. The content is still accessible via `browser_vision`.

2. **Vision-first approach for image content:**
   - Navigate to file URL
   - Use `browser_vision` to see content
   - `browser_vision` renders the image and extracts text visually

3. **Forward slashes are safer than backslashes** in file URLs on Windows:
   - ✅ `file:///C:/path/file.jpeg`
   - ✅ `file:///c:/path/file.jpeg`
   - Both work reliably

## Common Pitfalls

- **Snapshot is empty for images** — don't rely on it; use vision instead
- **Multiple calls needed** — sometimes the first `browser_vision` call doesn't render the image fully; retry if needed
- **Large images** — very large images (2000+ px) may take longer to render; patience is key

## Best Practice Sequence

```python
# For image-based content (scanned docs, photos of text):
browser_navigate(url="file:///path/to/image.jpeg")
browser_vision(question="Summarize the content in this image")
# ... extract data ...
browser_vision(question="...")  # Second call if needed
```

This pattern is essential for: exam review materials, scanned worksheets, image-based textbooks, and any visual content that needs text extraction.
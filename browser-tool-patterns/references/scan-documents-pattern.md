# Scan Documents Pattern (Images from Files)

## Overview

When the task involves reading/analyzing scanned documents, photos of text, or image-based content stored as individual files, use this pattern:

## Pattern Steps

1. **Navigate to each image file** using `file:///` protocol
2. **Extract content** using `browser_vision` with a specific question
3. **Continue** to the next image in sequence

## Example

```python
# Reading scanned Chinese vocabulary sheets
images = [
    "file:///C:/Development/examreviw/chinese/attachments/image0.jpeg",
    "file:///C:/Development/examreviw/chinese/attachments/image1.jpeg",
    "file:///C:/Development/examreviw/chinese/attachments/image2.jpeg",
]

for img_url in images:
    content = browser_vision(
        question="อ่านและสรุปเนื้อหาในภาพนี้ - มีตารางศัพท์ภาษาจีน, ข้อสอบ, หรือแบบฝึกหัดอะไรบ้าง?"
    )
    print(f"--- {img_url} ---")
    print(content)
```

## Key Insights

- `browser_snapshot` returns `"(empty page)"` for images — this is **normal**, not an error
- `browser_vision` is the primary tool for extracting content from images
- This pattern is more reliable than parsing image URLs from `browser_get_images` when images are simple file paths
- Each `browser_vision` call renders the page fully (handles lazy loading)

## When to Use

- Scanned documents (photos of printed text)
- Image-based PDFs split into individual images
- Photos of exam papers, worksheets, or printed materials
- Any content where visual information is the key data source

## Common Pitfalls

- **Relying on `browser_snapshot`** — it shows `"(empty page)"` for images
- **Not using `file:///`** — local file URLs must use this protocol
- **Not sequencing** — navigating to each image sequentially is more reliable than batch processing
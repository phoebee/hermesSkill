---
name: image-analysis
description: Analyze images (size, color, EXIF, pixel structure) and extract text via OCR using pytesseract
version: 1.0.0
tags: [image-analysis, ocr, pytesseract, computer-vision]
---

# Image Analysis & OCR with pytesseract

## Overview
Skills for analyzing images (size, color, EXIF, pixel structure) and extracting text via OCR using pytesseract.

## Steps
1. **Image Analysis**: Use PIL/OpenCV to read image metadata and pixel data
2. **OCR**: Use pytesseract to extract text from images
3. **Setup**: Ensure tesseract binary is in PATH; on Windows, install via `winget install UB-Mannheim.TesseractOCR` or `scoop install tesseract`; set `pytesseract.tesseract_cmd` to the correct path

## Pitfalls
- pytesseract requires tesseract binary in PATH; on Windows, the default path `tesseract` may not work
- Must set `pytesseract.tesseract_cmd` to the correct path (e.g., `C:\Program Files\Tesseract-OCR\Tesseract.exe`)
- tesseract binary may need to be installed separately via winget, scoop, or direct download

## References
- [pytesseract GitHub](https://github.com/UB-Mannheim/pytesseract)
- [Tesseract OCR](https://github.com/tesseract-ocr/tesseract)
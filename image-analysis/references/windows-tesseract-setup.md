## Windows Tesseract Setup Guide

### Problem
pytesseract requires tesseract binary in PATH. On Windows, the default path `tesseract` may not work.

### Solution
1. Install tesseract via winget:
   ```bash
   winget install UB-Mannheim.TesseractOCR
   ```

2. Or via scoop:
   ```bash
   scoop install tesseract
   ```

3. Set pytesseract path:
   ```python
   import pytesseract as pt
   tesseract_path = r"C:\Program Files\Tesseract-OCR\Tesseract.exe"
   pt.pytesseract.tesseract_cmd = tesseract_path
   ```

### Verification
```python
import subprocess
result = subprocess.run([tesseract_path, "--list-langs"], capture_output=True, text=True)
print(result.stdout)
```

Expected output:
```
List of available languages in "C:\Program Files\Tesseract-OCR/tessdata/" (2):
eng
osd
```
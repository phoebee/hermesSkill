## OCR Error Handling

### Common Error: "tesseract is not installed or it's not in your PATH"
**Cause**: pytesseract cannot find the tesseract binary executable.

**Solutions**:
1. Install tesseract (see `windows-tesseract-setup.md`)
2. Set the correct path: `pt.pytesseract.tesseract_cmd = r"C:\Program Files\Tesseract-OCR\Tesseract.exe"`
3. Verify with: `subprocess.check_output([tesseract_cmd, "--list-langs"], text=True)`

### Common Error: "Command returned non-zero exit status 1" for `--list-engines`
**Cause**: The `--list-engines` flag is not available in all tesseract versions.

**Workaround**: Use `--list-langs` or `--list-words` instead:
```python
result = subprocess.run([tesseract_cmd, "--list-langs"], capture_output=True, text=True)
```
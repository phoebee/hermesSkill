# Horizontal Layout Pattern

## Format

When creating documents with options/choices, use **horizontal layout** (inline, single line) to save vertical space:

### Example

**ตัวเลือก:**
1. รัก, ชอบ
2. รักจริงใจ
3. รักใคร่

**คำตอบที่ถูกต้อง:** 1

## Rationale

- **Saves vertical space** — options are compact and don't consume extra line breaks
- **Improves readability** — all options are visible at a glance without scrolling
- **Cleaner appearance** — the document looks more professional and organized
- **Better for scanning** — users can quickly compare all options side-by-side

## When to use vertical

Only use vertical stacking when:
- Options are very long (multiple paragraphs)
- Options contain complex formatting (tables, nested lists)
- Options have very different visual elements (images, code blocks)

## Common patterns

### Part 1: Multiple choice (泰文)
```
## ข้อที่ 1
**คำถาม:** 爱 (ài)

**ตัวเลือก:**
1. รัก, ชอบ
2. รักจริงใจ
3. รักใคร่

**คำตอบที่ถูกต้อง:** 1
```

### Part 2: Reverse multiple choice (泰文→จีน)
```
## ข้อที่ 2
**คำถาม:** รัก, ชอบ

**ตัวเลือก:**
1. 爱
2. 八
3. 爸爸

**คำตอบที่ถูกต้อง:** 1
```

### Part 3: Fill-in-the-blank
```
## ข้อที่ 3
**ประโยค:** 我____妈妈。 (Wǒ ài māma.)

**ตัวเลือก:**
1. 爱
2. 八
3. 爸爸

**คำตอบที่ถูกต้อง:** 1
```

## Summary

| Pattern | Format | When to use |
|---------|--------|-------------|
| Horizontal | Inline, single line | Default — most cases |
| Vertical | Stacked, multiple lines | Very long options only |
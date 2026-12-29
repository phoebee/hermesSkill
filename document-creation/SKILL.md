---
name: document-creation
description: "Create structured documents with horizontal layout options to save vertical space."
version: 1.0.0
category: productivity
author: Hermes Agent
license: MIT
metadata:
  hermes:
    tags: [document, structured-text, productivity, layout]
    category: productivity
    related_skills: [sketch]
---

# Document Creation

This skill governs creating structured text, documents, quizzes, and any content with options/choices.

## Core principle

**Use horizontal layout for options/choices** (list them inline separated by pipes `|` or in a single line) to save vertical space and improve readability.

## Format

### Options/Choices
```
**ตัวเลือก:**
1. A
2. B
3. C
```

### Questions
```
## ข้อที่ X
**คำถาม:** [question text]

**ตัวเลือก:**
1. [option 1]
2. [option 2]
3. [option 3]

**คำตอบที่ถูกต้อง:** 1
```

## Pitfall

**Vertical stacking** of options consumes unnecessary vertical space and makes documents longer than needed. Use horizontal layout unless the content is very long.

## Techniques

- **Single-line options** for compact lists
- **Pipe-separated inline** for even shorter content
- **Numbered vertical** only for very long options (e.g., multiple paragraphs)
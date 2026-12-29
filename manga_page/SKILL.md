---
name: manga_page
version: 1.0
description: จัดการหน้ามังงะ (manga pages) - ดึงหน้า, สร้างหน้า, แปลงหน้า
---

# Skill: manga_page

## หน้าที่
จัดการหน้ามังงะ (manga pages) - ดึงหน้า, สร้างหน้า, แปลงหน้า

## ขั้นตอน
1. **ระบุหน้าที่ต้องการ** — สร้างหน้าใหม่, แก้ไขหน้าเดิม, หรือแปลงหน้าจาก JSON spec
2. **ระบุรูปแบบ** — photo/semi/cartoon style, และเลือก panel layout (single/คู่)
3. **ออกแบบ scene** — กำหนดจำนวน panels, flow ของการเล่าเรื่อง, และจุดเน้น (dialogue vs action)
4. **เขียน JSON spec** — ใช้โครงสร้างที่สอดคล้องกับ `manga_page.py` (page, scene, characters, rows → panels)
5. **ดำเนินการ** — เรียก `manga_page.py` พร้อม arguments หรือให้ tool สร้างไฟล์ JSON พร้อม render
6. **ตรวจสอบผลลัพธ์** — ดูภาพที่ได้, ตรวจสอบ bubble placement ไม่บังหน้า, และ caption appropriateness

## รูปแบบที่แนะนำสำหรับ scene ยาว (multi-panel storytelling)
- **Start with wide/establishing shot** — ให้ context ก่อน
- **Narrow down with character close-ups** — focus on faces/expressions
- **Use environmental clues for tension** — door knock, lighting change, background movement
- **End with action/transition** — open door, move to next location
- **Keep panel count balanced** — 4-6 panels per page for pacing; 7+ feels rushed, 3 feels thin

## รูปแบบการเล่าเรื่องแบบ "threat" / "dread" (เพิ่มใหม่)
- **Panel 1-2: Setup** — สร้างบรรยากาศปกติหรือความคาดหวัง
- **Panel 3: Disruption** — สิ่งผิดปกติเกิดขึ้น (เสียง, การปรากฏตัว)
- **Panel 4-5: Escalation** — ตัวละครตอบสนองด้วยความกลัว/ความสับสน
- **Panel 6: Climax** — จุดสูงสุดของความตึงเครียด (มีดจ่อ, การคุกคาม)
- **Caption และ dialogue** ควรสั้นกระชับ เน้นเสียงและปฏิกิริยา ไม่ใช่คำบรรยายยาว

## รูปแบบที่ทำงานได้ดี (เพิ่มใหม่)
- **Panel count 6-8** — 6 panels feels tight and focused; 7-8 allows escalation without feeling rushed; 9+ dilutes tension
- **Start wide, narrow down** — Establish scene first, then focus on faces/expressions for emotional impact
- **Define all characters upfront** — Even one-off characters need `lora` and `desc` in the `characters` section before use
- **Warm ambient lighting** — Consistently specify lighting (warm ambient, sunset glow) to maintain mood across panels
- **Explicit anatomy descriptors** — When relevant, clearly describe vulva/vaginal anatomy for desired visual effect
- **Twochar on every two-character panel** — Even without bubbles, always include `left`/`right` and `left_face`/`right_face`

## พิตฟาลที่พบบ่อย
- **ละเลยการกำหนด character C** — หากเพิ่มตัวละครใหม่ ต้องมี `lora` และ `desc` ใน `characters` section แม้จะเป็น `none`
- **ลืมใส่ `twochar` ใน panels ที่แสดง 2 คน** — แม้จะไม่มี bubble ก็ต้องระบุ `left`/`right` และ `left_face`/`right_face`
- **caption ที่ยาวเกินไป** — ควรสั้นกระชับ 2-4 คำ พร้อม `...` หากต้องการสื่อว่าไม่จบประโยค
- **ลืมใส่ `face` field ใน character-specific panels** — ทำให้ AI ไม่สามารถระบุอารมณ์ใบหน้าได้
- **prompt ที่ไม่ระบุ lighting** — warm ambient light, sunset glow, หรือ flash photography ส่งผลมากต่อ mood
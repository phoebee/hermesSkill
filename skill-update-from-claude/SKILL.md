---
name: skill-update-from-claude
version: 1.0
description: Copy หรือ update skill จากโฟลเดอร์ F:\AI\.claude\skills ทั้งหมด
---

# Skill: skill-update-from-claude

## หน้าที่
Copy หรือ update skill จากโฟลเดอร์ `F:\AI\.claude\skills` ทั้งหมดมาสู่ Hermes

## ขั้นตอน
1. ระบุโฟลเดอร์ต้นทางใน `F:\AI\.claude\skills`
2. ระบุ skill ใหม่ที่ต้องการสร้างหรือ update ใน Hermes
3. คัดลอกหรืออัปเดตไฟล์ SKILL.md และไฟล์ที่เกี่ยวข้อง (references/, templates/, scripts/)

## การใช้งาน
- ใช้ `skill_view(name='...')` เพื่อดู skill ที่สร้างแล้ว
- ใช้ `skill_manage(action='patch', ...)` เพื่ออัปเดต skill ที่มีอยู่แล้ว
- ใช้ `skill_manage(action='write_file', ...)` เพื่อสร้างไฟล์ใน skill

## โฟลเดอร์ที่ใช้
- Hermes skills: `C:\Users\gsmad\AppData\Local\hermes\skills\`
- โฟลเดอร์ต้นทาง: `F:\AI\.claude\skills\`
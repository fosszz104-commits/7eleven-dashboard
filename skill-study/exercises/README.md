# แบบฝึกหัด

ทำใน Claude Code (เปิด repo 7eleven-dashboard) ติ๊ก ✅ เมื่อเสร็จ

## ระดับ 1 — ใช้สกิลสำเร็จรูป
- [ ] **1. `/init`** — พิมพ์ `/init` ให้ Claude สร้าง `CLAUDE.md` ของ dashboard
      แล้วอ่านดูว่า Claude เข้าใจโปรเจคถูกไหม
- [ ] **2. `xlsx` + `dataviz`** — อัปโหลดไฟล์ยอดขายจริง แล้วพิมพ์
      "ตรวจไฟล์นี้ว่าคอลัมน์ตรงกับที่ dashboard ต้องการไหม และแนะนำกราฟที่เหมาะ"
      สังเกตว่า Claude เรียกสกิลไหนบ้าง

## ระดับ 2 — แก้และติดตั้งสกิล
- [ ] **3. อ่าน + แก้** — เปิด `example-skills/sales-summary/SKILL.md`
      เพิ่มหัวข้อ "สาขาที่ต่ำกว่าเป้า" ในรูปแบบผลลัพธ์
- [ ] **4. ติดตั้ง** — คัดลอกไปไว้ที่ราก repo:
      ```bash
      mkdir -p .claude/skills && cp -r skill-study/example-skills/sales-summary .claude/skills/
      ```
      เปิด session ใหม่ → พิมพ์ "สรุปยอดขายปี 2568 ให้หน่อย" ดูว่าสกิลถูกเรียกเองไหม
      แล้วลอง `/sales-summary` ตรงๆ

## ระดับ 3 — สร้างสกิลของตัวเอง
- [ ] **5. `/skill-creator`** — สร้างสกิล "add-dashboard-page" ที่สอน Claude
      เพิ่มหน้าใหม่ใน dashboard (สร้าง `PageXxx.jsx` + เพิ่มเมนูใน `Sidebar.jsx` + route ใน `App.jsx`)
      — ดูตัวอย่างจากตอนเพิ่มหน้า MT (`git show 90aa67c d0952e0`)
- [ ] **6. ทดสอบ description** — เขียนคำขอ 5 แบบ (3 แบบควรเรียกสกิล, 2 แบบไม่ควร)
      แล้วให้ `skill-creator` ช่วยวัดและปรับ description

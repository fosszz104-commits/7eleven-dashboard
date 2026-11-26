# 03 — เขียนสกิลเอง

## หลักสำคัญ 5 ข้อ

1. **description บอก "เมื่อไหร่" ไม่ใช่แค่ "อะไร"**
   - ❌ `description: สรุปยอดขาย`
   - ✅ `description: ใช้เมื่อผู้ใช้ขอสรุปยอดขาย/เทียบเป้า/หาสินค้าขายดีจากไฟล์ Excel หรือ src/data.js ของ 7-ELEVEN dashboard`
2. **สั้นใน SKILL.md, ยาวใน references/** — เนื้อหาหลักไม่ควรเกิน ~500 บรรทัด
3. **เขียนเป็นขั้นตอนที่ทำตามได้** — มี checklist, รูปแบบผลลัพธ์ชัดเจน
4. **ใส่ตัวอย่าง input → output** — Claude เลียนแบบตัวอย่างได้ดีกว่าคำอธิบาย
5. **ทดสอบจริง** — ลองพิมพ์คำขอ 3–5 แบบ ดูว่าสกิลถูกเรียกไหม ผลตรงไหม

## ขั้นตอนสร้าง

```bash
mkdir -p .claude/skills/my-skill
$EDITOR .claude/skills/my-skill/SKILL.md
# เปิด session ใหม่ → พิมพ์ /my-skill หรือคำขอที่ตรง description
```

หรือให้ Claude ช่วย: พิมพ์ `/skill-creator อยากได้สกิลที่ ...`
สกิลนี้จะช่วยร่าง, สร้าง test prompt, รัน eval และปรับ description ให้

## ดูตัวอย่าง
`../example-skills/sales-summary/SKILL.md` — อ่านแล้วลองแก้ตามแบบฝึกหัดข้อ 3

#!/usr/bin/env python3
"""ตรวจรายการต้นฉบับใน 01-ต้นฉบับ/ : เรียงตามเลขตอน นับความยาว หาตอนขาด/ซ้ำ
เขียนผลลง 02-วิเคราะห์/รายการต้นฉบับ.md

ใช้: python3 scripts/inventory.py
รองรับชื่อไฟล์แบบ "ตอนที่ 12 ชื่อตอน.md", "012.md", "Chapter 12.md", "บทที่ ๑๒.md" (เลขไทยได้)
ไฟล์อยู่ในโฟลเดอร์ย่อยได้ (เช่น แยกเล่ม)
"""
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SRC = ROOT / "01-ต้นฉบับ"
OUT = ROOT / "02-วิเคราะห์" / "รายการต้นฉบับ.md"
THAI_DIGITS = str.maketrans("๐๑๒๓๔๕๖๗๘๙", "0123456789")
CHAPTER_WORDS = re.compile(r"(?:ตอนที่|ตอน|บทที่|บท|chapter|ch\.?|ep\.?|episode)\s*(\d+)", re.I)


def chapter_number(path: Path):
    name = path.stem.translate(THAI_DIGITS)
    m = CHAPTER_WORDS.search(name)
    if m:
        return int(m.group(1))
    nums = re.findall(r"\d+", name)
    return int(nums[0]) if nums else None


def body_length(text: str) -> int:
    text = re.sub(r"^---\n.*?\n---\n", "", text, flags=re.S)  # frontmatter
    return len(re.sub(r"\s+", "", text))


def main():
    files = sorted(p for p in SRC.rglob("*.md") if p.is_file())
    if not files:
        sys.exit(f"ไม่พบไฟล์ .md ใน {SRC.relative_to(ROOT)}/ — วางต้นฉบับก่อน")

    rows, unnumbered = [], []
    for p in files:
        n = chapter_number(p)
        (rows if n is not None else unnumbered).append((n, p))
    rows.sort(key=lambda r: (r[0], str(r[1])))

    nums = [n for n, _ in rows]
    dupes = sorted({n for n in nums if nums.count(n) > 1})
    missing = sorted(set(range(min(nums), max(nums) + 1)) - set(nums)) if nums else []
    lengths = [body_length(p.read_text(encoding="utf-8", errors="replace")) for _, p in rows]
    total = sum(lengths)

    lines = [
        "# รายการต้นฉบับ",
        "",
        f"- ไฟล์ทั้งหมด: **{len(files)}** · มีเลขตอน: {len(rows)} · ไม่มีเลขตอน: {len(unnumbered)}",
        f"- ช่วงตอน: {min(nums) if nums else '-'} – {max(nums) if nums else '-'}",
        f"- ตอนที่ขาด: {', '.join(map(str, missing)) or 'ไม่มี'}",
        f"- เลขตอนซ้ำ: {', '.join(map(str, dupes)) or 'ไม่มี'}",
        f"- ความยาวรวม: {total:,} ตัวอักษร (ไม่นับช่องว่าง) · เฉลี่ย {total // max(len(rows), 1):,} ต่อตอน",
        "",
        "> ความยาวนับเป็นตัวอักษร เพราะภาษาไทยไม่เว้นวรรคระหว่างคำ",
        "",
    ]
    if unnumbered:
        lines += ["## ⚠️ ไฟล์ที่หาเลขตอนไม่เจอ", ""]
        lines += [f"- [[{p.relative_to(ROOT).with_suffix('').as_posix()}]]" for _, p in unnumbered]
        lines.append("")
    lines += ["## ลำดับตอน", "", "| ตอน | ไฟล์ | ตัวอักษร |", "|---:|---|---:|"]
    for (n, p), length in zip(rows, lengths):
        link = p.relative_to(ROOT).with_suffix("").as_posix()
        lines.append(f"| {n} | [[{link}\\|{p.stem}]] | {length:,} |")

    OUT.write_text("\n".join(lines) + "\n", encoding="utf-8")
    print(f"ไฟล์ {len(files)} · ตอน {min(nums) if nums else '-'}–{max(nums) if nums else '-'} · "
          f"ขาด {len(missing)} · ซ้ำ {len(dupes)} · ไม่มีเลข {len(unnumbered)}")
    print(f"บันทึกแล้ว: {OUT.relative_to(ROOT)}")


if __name__ == "__main__":
    main()

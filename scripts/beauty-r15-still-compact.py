#!/usr/bin/env python3
"""บิวตี้ r15 (24 ธ.ค. · เกณฑ์หัวหน้าแผนก 17:44): หมวดแป้ง ตลับปิดนิ่งฉลากชัดถึงเฟรมสุดท้าย + บทห้ามแต่งผลเรื่องลุค
เหตุ: r14 มือครบแล้ว แต่คลิป 2 แสงขาวทับฉลาก ~0.8 วิ และบทเขียน "เข้ากับทุกลุค" ทั้งที่ลูกค้าไม่ได้ให้มา
ใช้: python3 scripts/beauty-r15-still-compact.py beauty-dev.json"""
import json, sys
SAY = 'พูดถึงส่วนที่มองทะลุได้ ให้ใช้ "ตลับใส" เช่น ตลับใสเห็นสีชัด'
SUBS = [
    (SAY, SAY + '\n- สินค้าแป้ง คุชชัน รองพื้น ที่ผู้ใช้ไม่ได้ให้จุดเด่นมา: ov1-ov5, vo1-vo5, synopsis และ caption พูดได้แค่ สี ตลับหรือขวดที่เห็นในรูป วิธีใช้ และชวนซื้อ '
     'ห้ามพูดผลลัพธ์หรือลุค เช่น ลุคสวย ลุคธรรมชาติ ดูเป็นธรรมชาติ เข้ากับทุกลุค กลมกลืน เนียน แต่งง่าย · ฉาก 4 ให้พูดวิธีใช้หรือสีแทน เช่น แตะพัฟเบา ๆ', 1),
    ('· ฉาก 5 มือพัฟออกทางขวาไปแล้ว เหลือมือเดียวถือสินค้า ·', '· ฉาก 5 มือพัฟออกทางขวาไปแล้ว เหลือมือเดียวถือสินค้าปิดสนิทนิ่ง ๆ ฉลากชัด ·', 1),
    ('The applicator hand comes from the RIGHT edge, wrist visible, and pats one cheek spot above the product, never behind, beside or below it; '
     'in the last beat it exits right and never returns. The other hand always holds the whole product in frame.',
     'Applicator hand enters from the RIGHT edge, wrist visible, pats one cheek spot above the product, never behind or below; '
     'last beat: exits right for good. Other hand holds the whole product, shut and still; label sharp to the last frame, no glare.', 3),
]
for p in sys.argv[1:]:
    assert 'public' not in p, 'ยังไม่อนุญาตขึ้นตัวขาย'
    raw = open(p, encoding='utf-8').read()
    for old, new, n in SUBS:
        a, b = json.dumps(old, ensure_ascii=False)[1:-1], json.dumps(new, ensure_ascii=False)[1:-1]
        assert raw.count(b) == 0 and raw.count(a) == n, (old[:50], raw.count(a), n)
        raw = raw.replace(a, b)
    json.loads(raw); open(p, 'w', encoding='utf-8').write(raw); print(p, 'แก้แล้ว')

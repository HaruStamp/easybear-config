#!/usr/bin/env python3
"""บิวตี้ r14 (24 ธ.ค.): หมวดแป้ง/คุชชัน/รองพื้น มือถือพัฟต้องเข้าจากขอบขวา เห็นแขนต่อ อยู่เหนือสินค้า
เหตุ: คลิปแป้ง r13 ภาพเปิดซ่อนมือพัฟหลังตลับ พอเลื่อนออกมานิ้วขาดเป็นท่อน (คลิปที่เห็นแขนตั้งแต่ภาพเปิดไม่ขาด)
     อีกคลิปพัฟออกขวาแล้วโผล่ใหม่ซ้ายล่างตอนท้าย
ใช้: python3 scripts/beauty-r14-puff-hand.py beauty-dev.json"""
import json, sys
SUBS = [  # (เดิม, ใหม่, จำนวนที่ต้องเจอ)
    # บท btPlan
    ('แป้ง/คุชชัน/รองพื้น = พัฟหรือหัวแต่งแตะแก้ม มืออีกข้างถือตลับหรือขวดตลอด ห้ามเขียนให้สินค้าลอยหรือวางเอง',
     'แป้ง/คุชชัน/รองพื้น = พัฟหรือหัวแต่งแตะแก้มจุดเดิมตั้งแต่ฉาก 1 ถึงฉาก 4 มือที่ถือพัฟเข้ามาจากขอบขวา เห็นข้อมือ อยู่สูงกว่าสินค้า ห้ามอยู่หลังสินค้า '
     's1en-s4en เขียน puff hand entering from the right edge, wrist visible, above the product · ฉาก 5 มือพัฟออกทางขวาไปแล้ว เหลือมือเดียวถือสินค้า · '
     'มืออีกข้างถือตลับหรือขวดตลอด ห้ามเขียนให้สินค้าลอยหรือวางเอง', 1),
    # บอร์ด 3 ขนาด
    (' · มีมือถือสินค้าทุกช่อง ห้ามลอย', ' · มีมือถือสินค้าทุกช่อง ห้ามลอย · มือพัฟเข้าจากขอบขวา เห็นข้อมือ อยู่เหนือสินค้า ห้ามซ่อนหลังสินค้า', 3),
    # ภาพเปิด
    ('from the nose tip down to the jawline; the applicator touches the cheek. The whole product sits inside the frame',
     'from the nose tip down to the jawline. TWO HANDS, clearly apart: the applicator hand reaches in from the RIGHT edge, its fingers, back of the hand and wrist '
     'all visible and running out of the frame, and presses the applicator on the cheek in the upper half; the other hand holds the product in the lower half. '
     'The applicator and its fingers are never behind the product and never overlap it. The whole product sits inside the frame', 1),
    # วิดีโอ 3 ขนาด
    ('The applicator pats the cheek; a hand always holds the product, never floating. Whole product stays in frame.',
     'The applicator hand comes from the RIGHT edge, wrist visible, and pats one cheek spot above the product, never behind, beside or below it; '
     'in the last beat it exits right and never returns. The other hand always holds the whole product in frame.', 3),
]
for p in sys.argv[1:]:
    assert 'public' not in p, 'ยังไม่อนุญาตขึ้นตัวขาย'
    raw = open(p, encoding='utf-8').read(); json.loads(raw)
    for old, new, n in SUBS:
        a, b = json.dumps(old, ensure_ascii=False)[1:-1], json.dumps(new, ensure_ascii=False)[1:-1]
        assert raw.count(b) == 0 and raw.count(a) == n, (old[:50], raw.count(a), n)
        raw = raw.replace(a, b)
    json.loads(raw); open(p, 'w', encoding='utf-8').write(raw); print(p, 'แก้แล้ว')

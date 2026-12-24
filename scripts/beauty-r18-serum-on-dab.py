#!/usr/bin/env python3
"""บิวตี้ r18 (25 ธ.ค.): เซรั่ม/ครีม นิ้วต้องลงบนก้อนเนื้อแล้วเกลี่ยจนก้อนหาย
เหตุ: คลิปเซรั่ม r17 นิ้วลูบมุมปากกับกราม ไม่แตะก้อน ก้อนอยู่รูปเดิมจนจบ (หัวหน้าแผนก my1zij0uca12) · ก้อนอยู่ชิดหู ขวดบังทางนิ้ว และคำสั่งไม่บอกว่านิ้วลงตรงไหน
ใช้: python3 scripts/beauty-r18-serum-on-dab.py beauty-dev.json"""
import json, sys
SUBS = [
    # ภาพเปิด: ก้อนกลางแก้ม มีที่ให้นิ้ว ขวดอยู่ต่ำกว่า
    ("a small fresh glossy dab of the product's own texture is clearly visible on the cheek. The whole product sits",
     "one small fresh glossy dab of the product's own texture sits in the MIDDLE of the cheek, in the upper half of the photo, with bare skin all around it. The product is lower than the dab and never beside or in front of it. The whole product sits", 1),
    # วิดีโอ: นิ้วลงบนก้อน เกลี่ยจนหาย
    ("The product's glossy texture is clearly seen on the cheek, then smoothed in.",
     "One fingertip of the free hand lands exactly ON the glossy dab and smears it outward until the dab is gone; only thin dewy sheen remains to the end. It never rubs mouth or jaw.", 3),
    # บท: ฉาก 3-5
    ("ฉาก 3 เกลี่ยเนื้อนั้นช้า ๆ ยังเห็นเนื้อ · ฉาก 4 ซึมจนผิวฉ่ำ ·",
     "ฉาก 3 ปลายนิ้วมืออีกข้างวางลงบนก้อนเนื้อพอดี ปาดออกช้า ๆ ก้อนบางลง s3en ต้องเขียน fingertip exactly on the glossy dab, smearing it outward, dab getting thinner · ฉาก 4 ก้อนหายหมด เหลือผิวฉ่ำบาง ๆ s4en ต้องเขียน no dab left, thin dewy sheen · ฉาก 5 ห้ามเขียนว่ายังมีก้อนหรือเนื้อค้าง ·", None),
]
for p in sys.argv[1:]:
    assert 'public' not in p, 'ยังไม่อนุญาตขึ้นตัวขาย'
    raw = open(p, encoding='utf-8').read()
    for old, new, n in SUBS:
        c = raw.count(old)
        assert c >= 1 and (n is None or c == n) and raw.count(new) == 0, (old[:60], c)
        raw = raw.replace(old, new); print(c, 'จุด')
    json.loads(raw); open(p, 'w', encoding='utf-8').write(raw); print(p, 'แก้แล้ว')

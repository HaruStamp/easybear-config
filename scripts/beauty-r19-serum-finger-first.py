#!/usr/bin/env python3
"""บิวตี้ r19 (25 ธ.ค.): เซรั่ม/ครีม ปลายนิ้วอยู่บนเนื้อตั้งแต่ภาพแรก เนื้อเป็นปื้นบางไม่ใช่ก้อน
เหตุ: r18 นิ้วไปถึงบริเวณก้อนแล้ว แต่ก้อนค้างรูปเดิมจนจบ เพราะภาพเปิดเป็นก้อนเปล่าไม่มีนิ้ว โมเดลเก็บก้อนตามภาพเปิด
วิธีเดียวกับพัฟแป้ง r16 (ของที่แตะอยู่ในภาพแรก = วิดีโอทำต่อ)
ใช้: python3 scripts/beauty-r19-serum-finger-first.py beauty-dev.json"""
import json, sys
SUBS = [
    ("one small fresh glossy dab of the product's own texture sits in the MIDDLE of the cheek, in the upper half of the photo, with bare skin all around it. The product is lower than the dab and never beside or in front of it.",
     "TWO HANDS, clearly apart: the free hand reaches in from the side edge opposite the product, wrist visible, and its index fingertip is already pressed ON the MIDDLE of the cheek, in the upper half of the photo, spreading a thin wet streak of the product's own texture; the streak is short, flat and partly under the fingertip, never a thick blob. The product is lower than the fingertip and never beside or in front of it.", 1),
    ("One fingertip of the free hand lands exactly ON the glossy dab and smears it outward until the dab is gone; only thin dewy sheen remains to the end. It never rubs mouth or jaw.",
     "The fingertip is ON the wet streak from frame 1 and rubs that one cheek spot in small circles; by second 7 the streak is fully gone, plain softly dewy skin to the end. Never mouth or jaw.", 3),
    ("ฉาก 2 เห็นเนื้อสินค้าเป็นหยดหรือปื้นเงาชัดบนแก้ม s2en ต้องเขียน clearly visible glossy texture on the cheek ·",
     "ฉาก 1-2 ปลายนิ้วมืออีกข้างแตะอยู่บนปื้นเนื้อบาง ๆ กลางแก้มแล้ว s1en s2en ต้องเขียน fingertip already on a thin glossy streak on the cheek ห้ามเขียนหยดหรือก้อน ·", 1),
    ("ฉาก 3 ปลายนิ้วมืออีกข้างวางลงบนก้อนเนื้อพอดี ปาดออกช้า ๆ ก้อนบางลง s3en ต้องเขียน fingertip exactly on the glossy dab, smearing it outward, dab getting thinner · ฉาก 4 ก้อนหายหมด เหลือผิวฉ่ำบาง ๆ s4en ต้องเขียน no dab left, thin dewy sheen · ฉาก 5 ห้ามเขียนว่ายังมีก้อนหรือเนื้อค้าง ·",
     "ฉาก 3 ปลายนิ้ววนเกลี่ยที่จุดเดิม เนื้อบางลง s3en ต้องเขียน fingertip rubbing the same cheek spot in small circles, streak fading · ฉาก 4 เนื้อหายหมด เหลือผิวฉ่ำบาง ๆ s4en ต้องเขียน streak fully gone, softly dewy skin · ฉาก 5 ห้ามเขียนว่ายังมีเนื้อค้าง ·", 1),
]
for p in sys.argv[1:]:
    assert 'public' not in p, 'ยังไม่อนุญาตขึ้นตัวขาย'
    raw = open(p, encoding='utf-8').read()
    for old, new, n in SUBS:
        c = raw.count(old); assert c == n and raw.count(new) == 0, (old[:60], c)
        raw = raw.replace(old, new)
    json.loads(raw); open(p, 'w', encoding='utf-8').write(raw); print(p, 'แก้แล้ว')

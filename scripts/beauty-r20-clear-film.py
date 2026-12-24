#!/usr/bin/env python3
"""บิวตี้ r20 (25 ธ.ค.): เซรั่ม/ครีม ภาพเปิดเป็นฟิล์มใสบางเกือบซึม ไม่ใช่ปื้นขาว · ข้อความอยู่ใต้แก้ม
เหตุ: r19 เซรั่มใสผ่าน แต่ครีมถูกวาดเป็นปื้นขาวหนาในภาพเปิด (คำว่า product's own texture) วิดีโอจึงเก็บปื้นไว้จนจบ และข้อความทับเนื้อ
ใช้: python3 scripts/beauty-r20-clear-film.py beauty-dev.json"""
import json, sys
SUBS = [
    ("spreading a thin wet streak of the product's own texture; the streak is short, flat and partly under the fingertip, never a thick blob.",
     "rubbing in a last trace of product: a small, see-through wet film, mostly hidden under the fingertip, almost absorbed. Even a white cream looks CLEAR here: no white or opaque patch, swoosh, raised edge or blob anywhere on the skin.", 1),
    ("The fingertip is ON the wet streak from frame 1 and rubs that one cheek spot in small circles; by second 7 the streak is fully gone, plain softly dewy skin to the end. Never mouth or jaw.",
     "From frame 1 the fingertip rubs the clear wet film on that cheek spot in small circles; gone by second 6: plain dewy skin to the end, no white cream. Text below the cheek. Never mouth or jaw.", 3),
    ("fingertip already on a thin glossy streak on the cheek ห้ามเขียนหยดหรือก้อน ·",
     "fingertip already on a thin clear wet film on the cheek ห้ามเขียนหยด ก้อน หรือปื้นขาว แม้สินค้าเป็นครีม ·", 1),
    ("fingertip rubbing the same cheek spot in small circles, streak fading ·", "fingertip rubbing the same cheek spot in small circles, clear film fading ·", 1),
    ("s4en ต้องเขียน streak fully gone, softly dewy skin ·", "s4en ต้องเขียน film fully gone, softly dewy skin ·", 1),
]
for p in sys.argv[1:]:
    assert 'public' not in p, 'ยังไม่อนุญาตขึ้นตัวขาย'
    raw = open(p, encoding='utf-8').read()
    for old, new, n in SUBS:
        c = raw.count(old); assert c == n and raw.count(new) == 0, (old[:60], c)
        raw = raw.replace(old, new); print(len(new) - len(old), end=' ')
    json.loads(raw); open(p, 'w', encoding='utf-8').write(raw); print(p, 'แก้แล้ว')

#!/usr/bin/env python3
"""บิวตี้ r9h: r9g เห็นลวด 10/15 ช่อง (Dev 3 ภาพ 23 ธ.ค. ~22:52) · 3 ช่องที่ปากปิด 2 ช่องคือฉาก 4 ที่ s4th เขียน "เม้มปากแล้วยิ้ม" ภาพนิ่งวาดตอนเม้ม
 · ฉากแปรงแตะปากหลุด 3 ช่อง (ปากเผยอ ฟันโผล่นิดเดียว) ⇒ รีเทนเนอร์ห้ามเม้มปาก + แปรงแตะปากล่างขณะยิ้ม
ใช้หลัง beauty-r9g-plan-smile-th.py: python3 scripts/beauty-r9h-no-press.py beauty-dev.json"""
import json, sys
A = 'smiling, upper teeth fully visible · ฉากเม้มปากเม้มสั้นมากแล้วยิ้มต่อ'
B = 'smiling, upper teeth fully visible · ห้ามเขียนเม้มปากทุกฉาก (ฉาก 4 ใช้ยิ้มกว้างโชว์สีแทน) · ฉากแปรงแตะปากให้แตะปากล่างขณะยิ้มกว้าง'
for p in sys.argv[1:]:
    assert 'public' not in p, 'ยังไม่อนุญาตขึ้นตัวขาย'
    s = open(p, encoding='utf-8').read()
    assert s.count(A) == 1, s.count(A)
    s = s.replace(A, B); json.loads(s)
    open(p, 'w', encoding='utf-8').write(s); print(p, 'แก้แล้ว')

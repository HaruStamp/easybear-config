#!/usr/bin/env python3
"""บิวตี้ r9g: r9f สั่งยิ้มแค่ s*en แต่บอร์ดวาดตาม s*th (Dev 3 ภาพ 23 ธ.ค. ~19:50: ช่องที่ s*th มีคำว่ายิ้ม = เห็นลวด 9/9 · ช่องที่ไม่มี = ไม่เห็น 6/6)
 ⇒ บังคับ s*th ทุกฉากที่เห็นปากเขียน ยิ้มเห็นฟันบน ด้วย
ใช้หลัง beauty-r9f-plan-smile.py: python3 scripts/beauty-r9g-plan-smile-th.py beauty-dev.json"""
import json, sys
A = 'ทุกฉากที่เห็นปากให้ s*en เขียน smiling, upper teeth fully visible'
B = 'ทุกฉากที่เห็นปาก รวมฉาก 1-3 ให้ s*th เขียน ยิ้มเห็นฟันบน และ s*en เขียน smiling, upper teeth fully visible'
for p in sys.argv[1:]:
    assert 'public' not in p, 'ยังไม่อนุญาตขึ้นตัวขาย'
    s = open(p, encoding='utf-8').read()
    assert s.count(A) == 1, s.count(A)
    s = s.replace(A, B); json.loads(s)
    open(p, 'w', encoding='utf-8').write(s); print(p, 'แก้แล้ว')

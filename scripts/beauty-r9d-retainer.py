#!/usr/bin/env python3
"""บิวตี้ r9d: r9c ตัดคำว่า "รีเทนเนอร์" ออกจากบอร์ด ⇒ ภาพกลายเป็นเหล็กจัดฟัน 3/3 (23 ธ.ค.)
 ⇒ ใส่คำ รีเทนเนอร์ คืน + ลวดเดียว + ห้าม bracket · เพดาน btBoard เหลือให้บรรทัดนี้ไม่เกิน 47 ตัว
ใช้หลัง beauty-r9c-wire.py: python3 scripts/beauty-r9d-retainer.py beauty-dev.json"""
import json, sys
A, B = 'ฟัน: เผยอปากเห็นฟันบน ลวดเงินเงาชัดพาดกลางซี่', 'ฟัน: เผยอปาก รีเทนเนอร์ 1 ลวดกลางฟัน ไร้bracket'
for p in sys.argv[1:]:
    assert 'public' not in p, 'ยังไม่อนุญาตขึ้นตัวขาย'
    s = open(p, encoding='utf-8').read(); assert s.count(A) == 3, s.count(A)
    s = s.replace(A, B); json.loads(s); open(p, 'w', encoding='utf-8').write(s); print(p, 'แก้แล้ว')

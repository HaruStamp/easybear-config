#!/usr/bin/env python3
"""บิวตี้ r9e: r9d ไม่มีแบร็กเก็ตแล้วแต่ลวดบางแทบไม่เห็น ปากเผยอแคบ (Dev 3 ภาพ 23 ธ.ค.)
 ⇒ ยิ้มเห็นฟันบน + ลวดเงินเส้นเดียวพาดกลางซี่ · ตัดวงเล็บอังกฤษที่ซ้ำคำไทยในสไตล์บอร์ดเพื่อเปิดที่ (เพดาน 3900)
ใช้หลัง beauty-r9d-retainer.py: python3 scripts/beauty-r9e-smile.py beauty-dev.json"""
import json, sys
R = [('ฟัน: เผยอปาก รีเทนเนอร์ 1 ลวดกลางฟัน ไร้bracket', 'ฟัน: เผยอปาก ยิ้มเห็นฟันบน ใส่รีเทนเนอร์ลวดเงินชัดเส้นเดียวพาดกลางซี่ฟัน ไร้bracket', 3),
     ('เส้นสายเรียบง่าย (Clean Layout), แสงธรรมชาตินุ่ม (Soft Natural Light)', 'เส้นสายเรียบง่าย, แสงธรรมชาตินุ่ม', 6)]
for p in sys.argv[1:]:
    assert 'public' not in p, 'ยังไม่อนุญาตขึ้นตัวขาย'
    s = open(p, encoding='utf-8').read()
    for a, b, n in R:
        assert s.count(a) == n, (a, s.count(a)); s = s.replace(a, b)
    json.loads(s); open(p, 'w', encoding='utf-8').write(s); print(p, 'แก้แล้ว')

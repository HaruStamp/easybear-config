#!/usr/bin/env python3
"""บิวตี้ r9c: ลวดรีเทนเนอร์บางและชิดขอบปากบนจนแทบไม่เห็น (บอร์ดตัวขาย 23 ธ.ค.)
 ⇒ สั่งลวดเงาเห็นชัด พาดกลางซี่ฟันบน + ยกปากบนให้เห็นฟันเต็มซี่ · จัดฟันไม่แตะ
ใช้หลัง beauty-r9b-evenlips.py: python3 scripts/beauty-r9c-wire.py beauty-dev.json"""
import json, sys
R = [('TEETH: lips parted all clip; upper teeth show a retainer: one thin silver wire, no brackets.',
      'TEETH: lips open all clip; bold shiny retainer wire across MIDDLE of upper teeth, no brackets.', 3),
     ('ฟัน: เผยอปากทุกช่อง เห็นลวดรีเทนเนอร์พาดฟันบน',
      'ฟัน: เผยอปากเห็นฟันบน ลวดเงินเงาชัดพาดกลางซี่', 3)]
for p in sys.argv[1:]:
    assert 'public' not in p, 'ยังไม่อนุญาตขึ้นตัวขาย'
    s = open(p, encoding='utf-8').read()
    for a, b, n in R:
        assert s.count(a) == n, (a, s.count(a)); s = s.replace(a, b)
    json.loads(s); open(p, 'w', encoding='utf-8').write(s); print(p, 'แก้แล้ว')

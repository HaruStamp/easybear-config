#!/usr/bin/env python3
"""บิวตี้ r9b: บอร์ดรีเทนเนอร์ 23 ธ.ค. ช่อง 2 ปากซีดมีแต้มสีกลางปาก 1 ใน 3 ภาพ (บทสั่ง "แตะแท่ง" = โมเดลวาดเป็นการเริ่มทา)
 ⇒ ฉาก 2 = วางแท่งแนบปากที่สีเต็มแล้ว · บอร์ดสั่งสีเข้มเท่ากันทุกช่อง ห้ามแต้มจุด
ใช้หลัง beauty-r9-lipteeth.py: python3 scripts/beauty-r9b-evenlips.py beauty-dev.json"""
import json, sys
R = [('ปากทุกช่องทาลิปเต็มแล้ว สีตรงเนื้อลิปในรูป ห้ามปากเปล่า/ซีด', 'ปากทุกช่องสีเข้มเต็มเท่ากัน ตรงเนื้อลิปในรูป ห้ามซีด/แต้มจุด', 3),
     ('ฉาก 2 แตะแท่งเบา ๆ กลางปากล่างที่มีสีอยู่แล้ว · ', 'ฉาก 2 แท่งแนบปากล่างที่สีเต็มเท่าฉาก 1 แล้ว ห้ามเขียนแตะ/แต้ม/tap/dab s2en เขียน wand resting on evenly fully coated lips · ', 1)]
for p in sys.argv[1:]:
    assert 'public' not in p, 'ยังไม่อนุญาตขึ้นตัวขาย'
    s = open(p, encoding='utf-8').read()
    for a, b, n in R:
        assert s.count(a) == n, (a, s.count(a)); s = s.replace(a, b)
    json.loads(s); open(p, 'w', encoding='utf-8').write(s); print(p, 'แก้แล้ว')

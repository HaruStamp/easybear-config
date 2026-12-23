#!/usr/bin/env python3
"""บิวตี้ r9f: บท (btPlan) สั่ง lips slightly parted ทุกฉาก ขัดกับบอร์ดที่สั่งยิ้ม ลวดรีเทนเนอร์จึงเห็นแค่ช่องที่ยิ้ม
 ⇒ แยกบรรทัดฟันในบท: จัดฟัน = ข้อความเดิม · รีเทนเนอร์ = ยิ้มเห็นฟันบนเต็มซี่
ใช้หลัง beauty-r9e-smile.py: python3 scripts/beauty-r9f-plan-smile.py beauty-dev.json"""
import json, sys
OLD = r'''{"when": {"op": "not", "a": {"op": "eq", "a": "{values.svTeeth}", "b": ""}}, "value": "- ผู้ใช้เลือกจัดฟันหรือรีเทนเนอร์: ฉากที่เห็นปากให้ s*en เขียน lips slightly parted, upper teeth visible · ฉากเม้มปากเม้มสั้นมากแล้วเผยอต่อ ห้ามพูดถึงฟันในบทพูด\n"}'''
def part(val, text):
    return r'{"when": {"op": "eq", "a": "{values.svTeeth}", "b": "%s"}, "value": "%s\n"}' % (val, text)
NEW = (part('metal braces on teeth', '- ผู้ใช้เลือกจัดฟัน: ฉากที่เห็นปากให้ s*en เขียน lips slightly parted, upper teeth visible · ฉากเม้มปากเม้มสั้นมากแล้วเผยอต่อ ห้ามพูดถึงฟันในบทพูด')
       + ', ' + part('clear retainer on teeth', '- ผู้ใช้เลือกรีเทนเนอร์: ทุกฉากที่เห็นปากให้ s*en เขียน smiling, upper teeth fully visible · ฉากเม้มปากเม้มสั้นมากแล้วยิ้มต่อ ห้ามพูดถึงฟันในบทพูด'))
for p in sys.argv[1:]:
    assert 'public' not in p, 'ยังไม่อนุญาตขึ้นตัวขาย'
    s = open(p, encoding='utf-8').read()
    assert s.count(OLD) == 1, s.count(OLD)
    s = s.replace(OLD, NEW); json.loads(s)
    open(p, 'w', encoding='utf-8').write(s); print(p, 'แก้แล้ว')

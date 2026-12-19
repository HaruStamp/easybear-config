#!/usr/bin/env python3
# beauty r4b (19 ธ.ค. 2569 · เทสสด r4 เซรั่ม: 7 วิแรกไม่เห็นตา · วิ 8-10 ฉากชวนซื้อถอยเห็นตา/หน้า)
#   ⇒ วิดีโอแก้ม เขียนแบบลิป r3: สินค้าอยู่ที่แก้มจนจบ · ห้ามเห็นตา/คิ้ว · Never zoom out (ข้อความสั้นกว่าเดิม · เพดาน 3900)
#   รันซ้ำได้ · ใช้: python3 scripts/beauty-r4b-cheek.py [beauty-dev.json|beauty-public.json]
import json, os, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PATH = os.path.join(ROOT, sys.argv[1] if len(sys.argv) > 1 else 'beauty-dev.json')
raw = open(PATH, encoding='utf-8').read()
REP = [
    ('\\nFRAMING: extreme macro of ONE CHEEK only (nose tip to chin, side-on), fingertips and product; no eyes, face, body or room; pastel blur. Stay this close: never zoom out or show the face.',
     '\\nFRAMING: extreme macro of ONE CHEEK only (nose tip to chin, side-on), product held at the cheek to the very end, even the last shot; no eyes, brows or face; pastel blur. Never zoom out.', 3, True),
]
n = 0
for a, b, cnt, shorter in REP:
    if shorter: assert len(b) <= len(a), (len(a), len(b))
    if b in raw: continue
    assert raw.count(a) == cnt, (a[:50], raw.count(a))
    raw = raw.replace(a, b); n += 1
json.loads(raw)
open(PATH, 'w', encoding='utf-8').write(raw)
print('ok', PATH, 'แก้', n)

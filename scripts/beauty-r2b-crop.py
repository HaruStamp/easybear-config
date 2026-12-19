#!/usr/bin/env python3
# beauty r2b (19 ธ.ค. 2569): เทสสด r2 — ลิป (มีขอบ "จมูกถึงคาง") วิดีโอเห็นแค่ปากทั้งคลิป ✅ · เซรั่ม (แก้ม) วิดีโอยังเห็นตาทุกเฟรม ทั้งที่บอร์ดไม่เห็นตา
#   ⇒ ให้แก้ม/ตา มีขอบเขตเฟรมชัดแบบเดียวกับลิป (ขอบบน/ล่างของเฟรม) · รันซ้ำได้ (เจอข้อความใหม่แล้ว = ข้าม)
import json, os, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PATH = os.path.join(ROOT, sys.argv[1] if len(sys.argv) > 1 else 'beauty-dev.json')
raw = open(PATH, encoding='utf-8').read()
REP = [
    ('\\nFRAMING: extreme macro of ONE CHEEK only, fingertips and product; no eyes, lips, face, body or room; pastel blur.',
     '\\nFRAMING: extreme macro of ONE CHEEK only (frame top below the eye, bottom at the jaw; eyes cropped out), fingertips and product; no face, body or room; pastel blur.'),
    ('\\nFRAMING: extreme macro of ONE EYE and BROW only, fingertips and product; no lips, face, body or room; pastel blur.',
     '\\nFRAMING: extreme macro of ONE EYE and BROW only (frame top above the brow, bottom at the cheekbone; lips cropped out), fingertips and product; no face, body or room; pastel blur.'),
]
n = 0
for a, b in REP:
    if b in raw: continue
    assert raw.count(a) == 3, (a[:50], raw.count(a))   # btVideo/2/3
    raw = raw.replace(a, b); n += 1
json.loads(raw)
open(PATH, 'w', encoding='utf-8').write(raw)
print('ok', PATH, 'แก้', n)

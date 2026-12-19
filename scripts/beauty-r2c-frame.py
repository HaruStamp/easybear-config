#!/usr/bin/env python3
# beauty r2c (19 ธ.ค. 2569): เทสสด r2b — เซรั่ม (แก้ม "ใต้ตาถึงกราม") วิดีโอยังเห็นตาทุกเฟรม · มาสคาร่าเกือบผ่าน (ปากโผล่ขอบล่าง 3/10 เฟรม)
#   ลิปผ่านเพราะกรอบเป็นจุดบนหน้า 2 จุดชัด "(nose to chin)" ⇒ แก้ม/ตา เขียนรูปแบบเดียวกับลิป
#   แก้ม = จมูกถึงคาง (ตรงกับบอร์ดแก้มที่เป็นครึ่งหน้าล่าง) · ตา = คิ้วถึงโหนกแก้ม · ข้อความใหม่สั้นกว่าเดิม ⇒ ไม่ชนเพดาน 3900
#   รันซ้ำได้ (เจอข้อความใหม่แล้ว = ข้าม) · ใช้: python3 scripts/beauty-r2c-frame.py [beauty-dev.json|beauty-public.json] (public ต้องผ่าน r2b ก่อน)
import json, os, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PATH = os.path.join(ROOT, sys.argv[1] if len(sys.argv) > 1 else 'beauty-dev.json')
raw = open(PATH, encoding='utf-8').read()
REP = [
    ('\\nFRAMING: extreme macro of ONE CHEEK only (frame top below the eye, bottom at the jaw; eyes cropped out), fingertips and product; no face, body or room; pastel blur.',
     '\\nFRAMING: extreme macro of ONE CHEEK only (nose tip to chin, side-on), fingertips and product; no eyes, face, body or room; pastel blur.'),
    ('\\nFRAMING: extreme macro of ONE EYE and BROW only (frame top above the brow, bottom at the cheekbone; lips cropped out), fingertips and product; no face, body or room; pastel blur.',
     '\\nFRAMING: extreme macro of ONE EYE and BROW only (brow to cheekbone), fingertips and product; no lips, face, body or room; pastel blur.'),
]
n = 0
for a, b in REP:
    assert len(b) < len(a)
    if b in raw: continue
    assert raw.count(a) == 3, (a[:50], raw.count(a))   # btVideo/2/3
    raw = raw.replace(a, b); n += 1
json.loads(raw)
open(PATH, 'w', encoding='utf-8').write(raw)
print('ok', PATH, 'แก้', n)

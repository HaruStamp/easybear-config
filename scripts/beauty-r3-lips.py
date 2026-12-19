#!/usr/bin/env python3
# beauty r3 (19 ธ.ค. 2569 · feedback ทีม "เกือบดีแล้ว แต่ชอบซูมออก นักเรียนอยากให้เห็นแค่ริมฝีปาก")
#   คลิปทีม 2 ตัว (ลิป · โหมดโคลสอัพมาโคร): 0-5 วิ อยู่ที่ปาก · 6-10 วิ ถอยเห็นหน้า ถือสินค้าข้างหน้ายิ้มปิดท้าย (ฉาก Versatility/CTA)
#   ⇒ วิดีโอ: กรอบลิปแคบลง (ริมฝีปากบนถึงคาง ไม่เห็นจมูก) + สินค้าอยู่ที่ปากทุกฉากจนจบ · บท: ฉาก 4-5/ชวนซื้อในโหมดมาโครห้ามโชว์หน้า/ยิ้ม/ถือคู่หน้า
#   ข้อความวิดีโอใหม่ไม่ยาวกว่าเดิม (เพดาน 3900) · รันซ้ำได้ · ใช้: python3 scripts/beauty-r3-lips.py [beauty-dev.json|beauty-public.json]
import json, os, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PATH = os.path.join(ROOT, sys.argv[1] if len(sys.argv) > 1 else 'beauty-dev.json')
raw = open(PATH, encoding='utf-8').read()
REP = [
    ('\\nFRAMING: extreme macro of the LIPS only (nose to chin), fingertips and product; no eyes, face, body or room; pastel blur. Stay this close: never zoom out or show the face.',
     '\\nFRAMING: extreme macro of the LIPS only (upper lip to chin, nose out), product held at the lips to the very end; no eyes, nose or face; pastel blur. Never zoom out.', 3, True),
    ('camN ห้ามใช้ ซูมออก/ซูมเอาท์/ถอยกล้อง/เผยทั้งหน้า · ',
     'camN ห้ามใช้ ซูมออก/ซูมเอาท์/ถอยกล้อง/เผยทั้งหน้า · ฉาก 4-5 และฉากชวนซื้อก็อยู่จุดเดิม: ถือสินค้าชิดจุดนั้น ห้ามยิ้มโชว์หน้า ห้ามถือคู่หน้า (ลิป = เห็นแค่ริมฝีปาก ไม่เห็นจมูก) · ', 1, False),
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

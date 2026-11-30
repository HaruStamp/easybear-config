#!/usr/bin/env python3
"""minimal-v71 — ปุ่ม "โหลดสินค้า" รับไฟล์สินค้าจากแอปอื่น (crossApp) · พี่หมีสั่ง 2026-11-30 "ทำ"
(คำถาม: "โปรแกรมมินิมอล กับ ขายดุ สามารถทำให้ไฟล์เซฟสินค้าใช้งานร่วมกันได้ไหม")

engine มี crossApp อยู่แล้ว (app-handlers-load.tsx crossAppFile · ทีม hardsell ขอ 2026-09-14) — hardsell เปิดไว้แล้ว
⇒ minimal เปิดบ้าง = 2 ทาง · รับเฉพาะไฟล์ที่มี collection products ชุดเดียว (ไฟล์ "เซฟสินค้า") · ทิ้ง values/cursor ของแอปอื่น
ไฟล์โปรเจกต์ทั้งงานยังกันข้ามแอปเหมือนเดิม · โครงสินค้า 2 แอปเหมือนกัน (10 fields + image..image5)
ใช้: python3 scripts/minimal-v71-crossapp-products.py [ไฟล์ · ค่าเริ่ม minimal-dev.json]
"""
import json, sys
P = sys.argv[1] if len(sys.argv) > 1 else 'minimal-dev.json'
RAW = open(P, encoding='utf-8').read()
IND = 2 if RAW.startswith('{\n  "') else 1
c = json.loads(RAW)
H = json.load(open('hardsell-dev.json', encoding='utf-8'))
assert c['collections']['products']['fields'] == H['collections']['products']['fields'], 'fields ต่างจาก hardsell'
assert c['collections']['products']['slots'] == H['collections']['products']['slots'], 'slots ต่างจาก hardsell'


def walk(n):
    yield n
    if isinstance(n, dict):
        for v in n.values(): yield from walk(v)
    elif isinstance(n, list):
        for v in n: yield from walk(v)


btns = [n for n in walk(c) if isinstance(n, dict) and n.get('el') == 'load-button' and n.get('expect') == 'products']
assert len(btns) == 1, len(btns)
if btns[0].get('crossApp') is True:
    print('มีอยู่แล้ว ไม่แก้'); sys.exit(0)
btns[0]['crossApp'] = True
NL = chr(10)
open(P, 'w', encoding='utf-8').write(json.dumps(c, ensure_ascii=False, indent=IND) + (NL if RAW.endswith(NL) else ''))
print('+ crossApp ที่ปุ่มโหลดสินค้า (1 จุด)')

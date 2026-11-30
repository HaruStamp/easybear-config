#!/usr/bin/env python3
"""showhow-v150 — เพิ่มสไตล์ตัวอักษร "ลายมือ + ไอคอน" (พี่หมีสั่ง 2026-11-30 "ทำเลย" · ลูกค้าอยากได้ตัวหนังสือน่ารักแบบแอปมินิมอล)

= ลายมือน่ารัก + ลายเส้นวาดมือเล็ก ๆ (หัวใจ ดาว) แบบ "ลายมือ + ไอคอน" ของมินิมอล
เป็นตัวเลือกเพิ่ม (ลูกค้าเลือกเอง) — ตัวเลือก "ลายมือน่ารัก" เดิมไม่แตะ (v98b ตัดคำ doodle ออกเพราะโมเดลวาดลายเส้นเพิ่มลงคลิป
⇒ ตัวเลือกนี้ตั้งใจให้มีลายเส้น จึงใช้คำว่า tiny ... beside the text ให้อยู่ข้างตัวหนังสือ ไม่ลามทั้งฉาก)
กติกา: ค่าอังกฤษล้วน (G6) · ไม่ยาวกว่าสไตล์ที่ยาวสุด (77) — งบ prompt บอร์ดวัดด้วยสไตล์ยาวสุด · ค่าเริ่มไม่เปลี่ยน
ใช้: python3 scripts/showhow-v150-handwriting-doodle.py [ไฟล์ · ค่าเริ่ม showhow-dev.json]
"""
import json, sys
P = sys.argv[1] if len(sys.argv) > 1 else 'showhow-dev.json'
c = json.load(open(P, encoding='utf-8'))
NEW = {'value': 'cute round Thai handwriting, white, soft shadow, tiny hearts and stars beside',
       'label': 'ลายมือ + ไอคอน', 'desc': 'น่ารัก มีหัวใจ ดาว แต่งข้างตัวหนังสือ'}


def walk(n):
    yield n
    if isinstance(n, dict):
        for v in n.values(): yield from walk(v)
    elif isinstance(n, list):
        for v in n: yield from walk(v)


g = next(n for n in walk(c['phases']) if isinstance(n, dict) and n.get('field') == 'svText' and n.get('options'))
labels = [o['label'] for o in g['options']]
if NEW['label'] in labels:
    print('มีอยู่แล้ว ไม่แก้'); sys.exit(0)
assert len(g['options']) == 6, labels
longest = max(len(o['value']) for o in g['options'])
assert NEW['value'].isascii() and len(NEW['value']) <= longest, (len(NEW['value']), longest)
i = labels.index('ลายมือน่ารัก')
g['options'].insert(i + 1, NEW)
print(f'+ ลายมือ + ไอคอน · value {len(NEW["value"])} ตัวอักษร (ยาวสุด {longest}) · {len(g["options"])} ตัวเลือก')
open(P, 'w', encoding='utf-8').write(json.dumps(c, ensure_ascii=False, indent=1) + '\n')

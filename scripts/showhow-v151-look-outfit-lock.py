#!/usr/bin/env python3
"""showhow-v151 — 🐛 คนเปลี่ยนหน้า/ชุดข้ามช่วงในคลิป 20-30 วิ (ลูกค้า 1-2 ธ.ค. "ตัดแต่งกิ่งไม้ในสวน": ช่วง 1 เสื้อลายสก็อต ช่วง 2 อีกคน)

ราก: บทสั่ง look = "ไม่มีรูปใบหน้า = ส่งค่าว่าง" (ตั้งแต่ v81) ⇒ ค่าตั้งต้น (ไม่แนบรูปหน้า) ไม่มีคำบรรยายคนเลย
   · กล่อง PERSON: {item.look} (v111) ว่างทุกช่วง · mnFace วาดหน้าโดยไม่มีลุค · ช่วงหลังพึ่งภาพบอร์ดอย่างเดียว
   · ผู้แสดง "อัตโนมัติ" (people='') ไม่ผ่านเกต PERSON เลย แม้บทเลือกให้เห็นคนเต็มตัว
แก้:
 1) บท: look = คนหลักของคลิป อังกฤษสั้น (เพศ วัย ผม ชุด+สี) ทุกคลิปที่มีคน · มีรูปหน้า = บรรยายจากรูป · ไม่มีคน/ทีมงาน = ว่าง
 2) เกต PERSON (บอร์ด 6 + วิดีโอ 6): people ∈ {เต็มตัว, เห็นตัวไม่เห็นหน้า, อัตโนมัติ('')} (เดิมไม่มีอัตโนมัติ)
ใช้: python3 scripts/showhow-v151-look-outfit-lock.py [ไฟล์ config]   (ค่าเริ่ม showhow-dev.json · รันซ้ำได้)
"""
import json, sys
P = sys.argv[1] if len(sys.argv) > 1 else 'showhow-dev.json'
raw = open(P, encoding='utf-8').read()
c = json.loads(raw)
J = lambda x: json.dumps(x, ensure_ascii=False)

OLD_LOOK = 'มีรูปใบหน้าแนบมาเป็นรูปสุดท้าย = บรรยายคนในรูปนั้นเป็นอังกฤษ **4-6 คำ สั้นที่สุด** (เพศ ช่วงอายุ ทรงผม) เช่น Thai woman late 20s brown bob · ไม่มีรูปใบหน้า = ส่งค่าว่าง'
NEW_LOOK = 'คนหลักของคลิป (คนเดียวกันทุกฉาก) เป็นอังกฤษ **6-10 คำ** เพศ ช่วงอายุ ทรงผม ชุด+สี เช่น Thai man 40s short hair, blue plaid shirt, straw hat · มีรูปใบหน้าแนบมาเป็นรูปสุดท้าย = บรรยายคนในรูปนั้น · คลิปไม่มีคน หรือเป็นทีมงานหลายคน = ส่งค่าว่าง'
n1 = 0
def fix_str(n):
    global n1
    if isinstance(n, dict):
        for k, v in n.items():
            if isinstance(v, str) and OLD_LOOK in v: n[k] = v.replace(OLD_LOOK, NEW_LOOK); n1 += 1
            else: fix_str(v)
    elif isinstance(n, list):
        for i, v in enumerate(n):
            if isinstance(v, str) and OLD_LOOK in v: n[i] = v.replace(OLD_LOOK, NEW_LOOK); n1 += 1
            else: fix_str(v)
fix_str(c)

def walk(n):
    yield n
    if isinstance(n, dict):
        for v in n.values(): yield from walk(v)
    elif isinstance(n, list):
        for v in n: yield from walk(v)

FULL = {'op': 'eq', 'a': '{item.people}', 'b': 'คนเดียวเต็มตัว'}
BODY = {'op': 'eq', 'a': '{item.people}', 'b': 'เห็นตัว ไม่เห็นหน้า'}
AUTO = {'op': 'eq', 'a': '{item.people}', 'b': ''}
OLD_OR = {'op': 'or', 'a': FULL, 'b': BODY}
NEW_OR = {'op': 'or', 'list': [FULL, BODY, AUTO]}
n2 = 0
for o in c['ops']:
    if not o['id'].startswith(('mnBoard', 'mnVideo')): continue
    for x in walk(o['prompt']):
        if not (isinstance(x, dict) and isinstance(x.get('when'), dict) and '{item.look}' in J(x.get('value'))): continue
        for y in walk(x['when']):
            if isinstance(y, dict) and y.get('op') == 'and' and y.get('a') == OLD_OR:
                y['a'] = NEW_OR; n2 += 1

already = J(c).count(J(NEW_OR))
print(f'{P}: บท look {n1} จุด · เกต PERSON +อัตโนมัติ {n2} จุด (รวมที่มีแล้ว {already})')
assert J(c).count(OLD_LOOK) == 0 and already == 12, (J(c).count(OLD_LOOK), already)
ind = 2 if raw.startswith('{\n  "') else 1
open(P, 'w', encoding='utf-8').write(json.dumps(c, ensure_ascii=False, indent=ind) + ('\n' if raw.endswith('\n') else ''))

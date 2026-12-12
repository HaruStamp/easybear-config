#!/usr/bin/env python3
"""minimal-v72 (12 ธ.ค. 2569 · พี่หมีแจ้งบั๊ก: เลือก 360p แล้วทำคลิปเกิน 10 วิไม่ได้)
  เดิม: 360p ผูกกับความยาว 10 วิเท่านั้น (ปุ่มความยาวเหลือ "10 วิ" + op ส่ง 360p เฉพาะ svSec=10 · ค้าง 20/30 วิ = ส่ง 720p)
  แต่ minimal ไม่ใช้ startFrame (ทุกช่วงใช้ refs ล้วน · ช่วงละ 10 วิ) ⇒ 360p ใช้ได้ทุกช่วง ไม่มีเหตุต้องจำกัด
  แก้: ① เงื่อนไข "360p และ 10 วิ" → "360p" อย่างเดียว (op วิดีโอ 3 ตัว + บรรทัดสรุปเครดิต 2 จุด · เครดิตคิดตามความยาว ×segments ตามสูตรเดิม)
       ② ปุ่มความยาว 10/20/30 แสดงเสมอ · ถอดปุ่ม "10 วิล้วน" ของ 360p + ข้อความเตือน "360p ทำได้แค่คลิป 10 วิ"
  ใช้: python3 scripts/minimal-v72-360p-long.py <ไฟล์ config>…   (แก้ในที่ · รันซ้ำ = ไม่เปลี่ยน · ไม่เจอจุดที่คาด = หยุดไม่เขียน)
"""
import json, sys

IS360 = {'op': 'eq', 'a': '{values.svRes}', 'b': '360p'}
OLD = {'op': 'and', 'list': [IS360, {'op': 'eq', 'a': '{values.svSec}', 'b': '10'}]}
NOT360 = {'op': 'not', 'a': IS360}
WARN_PREFIX = '360p ทำได้แค่คลิป 10 วิ'


def fix(c):
    n = {'cond': 0, 'grid': 0, 'note': 0}

    def walk(o):
        if isinstance(o, dict):
            for k, v in list(o.items()):
                if v == OLD:
                    o[k] = json.loads(json.dumps(IS360)); n['cond'] += 1
            for v in o.values(): walk(v)
        elif isinstance(o, list):
            for v in list(o): walk(v)
    walk(c)

    def prune(o):
        if isinstance(o, dict):
            for k, v in o.items(): prune(v)
        elif isinstance(o, list):
            for x in list(o):
                if isinstance(x, dict) and x.get('el') == 'grid-select' and x.get('field') == 'svSec' and x.get('when') == IS360:
                    o.remove(x); n['grid'] += 1
                elif isinstance(x, dict) and x.get('el') == 'text' and str(x.get('value', '')).startswith(WARN_PREFIX):
                    o.remove(x); n['note'] += 1
                else:
                    prune(x)
    prune(c)

    def show(o):
        if isinstance(o, dict):
            if o.get('el') == 'grid-select' and o.get('field') == 'svSec' and o.get('when') == NOT360:
                del o['when']; n['grid'] += 1
            for v in o.values(): show(v)
        elif isinstance(o, list):
            for v in o: show(v)
    show(c)
    return n


for p in sys.argv[1:]:
    c = json.load(open(p))
    n = fix(c)
    done = n['cond'] == 5 and n['grid'] == 2 and n['note'] == 1
    again = n == {'cond': 0, 'grid': 0, 'note': 0}
    print(p, n, 'OK' if done else ('ทำไว้แล้ว' if again else 'ผิดคาด — ไม่เขียน'))
    if not done: continue
    open(p, 'w').write(json.dumps(c, ensure_ascii=False, indent=2))

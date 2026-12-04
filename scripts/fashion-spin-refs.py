#!/usr/bin/env python3
"""fashion: หมุนโชว์รอบตัว 20 วิขึ้นไป ลายเสื้อด้านหลังเพี้ยน (E37 · นักเรียนแจ้ง 23 พ.ย. + 4 ธ.ค.)
ต้นเหตุ: หมุนโชว์อยู่ในกลุ่มที่ใช้เฟรมเริ่ม (startFrame) — ช่วง 2+ เริ่มจากเฟรมท้ายของช่วงก่อน
  และ engine ส่ง startFrame แล้วทิ้ง refs ทั้งชุด ⇒ รูปชุดด้านหลังไม่ถึงวิดีโอ โมเดลวาดลายหลังเอง
แก้: ถอด "spin" ออกจากกลุ่มเฟรมเริ่มของ mnVideo* ทุกช่วง ⇒ หมุนโชว์ใช้ refs (บอร์ด + รูปชุดหน้า/หลัง + หน้านางแบบ) ทุกช่วง
  พร้อมเงื่อนไขกลับด้านใน E48 (บรรทัด "Image 1 = the board") ให้ตรงกัน
dev ได้แก้นี้แล้วตั้งแต่ f54a377 (build-fashion.py E37) · สคริปต์นี้ใช้ยกขึ้นตัวขาย
ใช้: python3 scripts/fashion-spin-refs.py fashion-public.json
"""
import json, sys

SPIN = {"op": "eq", "a": "{item.clipStyle}", "b": "spin"}
SIG = {"mirror", "walk", "live", "street"}


def apply(c):
    n = 0
    def w(o):
        nonlocal n
        if isinstance(o, dict):
            if o.get('op') == 'or' and isinstance(o.get('list'), list) and SPIN in o['list']:
                bs = {x.get('b') for x in o['list'] if isinstance(x, dict) and x.get('a') == '{item.clipStyle}'}
                if SIG <= bs:
                    o['list'] = [x for x in o['list'] if x != SPIN]; n += 1
            for v in o.values(): w(v)
        elif isinstance(o, list):
            for v in o: w(v)
    for op in c['ops']:
        if op['id'].startswith('mnVideo'):
            w(op)
    return n


if __name__ == '__main__':
    for P in sys.argv[1:]:
        raw = open(P, encoding='utf-8').read()
        c = json.loads(raw)
        n = apply(c)
        out = json.dumps(c, ensure_ascii=False, indent=1) + ('\n' if raw.endswith('\n') else '')
        open(P, 'w', encoding='utf-8').write(out)
        print(P, 'แก้', n, 'จุด')

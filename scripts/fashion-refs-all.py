#!/usr/bin/env python3
"""fashion: เซลฟี่กระจก · เดิน · ไลฟ์ · สตรีท ที่ 720p สินค้าเพี้ยน (VC-7185 · VC-4116/4137 · หัวหน้าแผนก my1un12bzh59 25 ธ.ค.)
ต้นเหตุ: 4 แบบนี้ส่ง startFrame (บอร์ด/เฟรมท้ายช่วงก่อน) ⇒ engine ทิ้ง refs ทั้งชุด รูปสินค้าไม่ถึงวิดีโอเลยสักช่วง
แก้: ถอด startFrame จาก mnVideo* ทุกช่วง ⇒ ทุกแบบคลิปใช้ refs (บอร์ด + หน้านางแบบ + รูปสินค้า) เหมือนหมุนโชว์ (fashion-spin-refs.py)
  + บรรทัด "Image 1 = the board" (E48) ใส่ทุกกรณี + ข้อความแบบคลิปเลิกอ้างเฟรมเปิด + ถอดหมายเหตุ 360p ที่ไม่จริงแล้ว
แลก: ช่วง 2+ ไม่ได้เริ่มจากเฟรมท้ายช่วงก่อน รอยต่ออาจกระโดด (ใส่เฟรมท้ายเป็น ref ผ่าน config ไม่ได้: lookupRefs คืน mediaId ของวิดีโอ)
รันหลัง fashion-bg-lock.py · รันซ้ำได้ · ใช้: python3 scripts/fashion-refs-all.py fashion-dev.json
"""
import json, sys

ADD = " Image 1 = the board: same place and background all clip."
OLD = "The opening frame is supplied — continue from exactly that image."
NEW = "Match the photos."   # สั้นเพราะ prompt เดิน/กระจก 20 วิ จ่อเพดาน 3900 · "Image 1 = the board" มีในบรรทัด Refs แล้ว
NEW_SPIN = "Image 1 is a look reference, not a frame; match outfit photos."   # คำเดียวกับ dev ที่เทสสดผ่าน 4 ธ.ค.
NOTE = "360p: เซลฟี่ / เดิน / หมุน / ไลฟ์ ใช้ภาพเปิดคลิปเป็นภาพอ้างอิง"


def apply(c):
    n = {'startFrame': 0, 'board': 0, 'text': 0, 'note': 0}
    def w(o):
        it = list(o.items()) if isinstance(o, dict) else list(enumerate(o)) if isinstance(o, list) else []
        if isinstance(o, list):
            k = [x for x in o if not (isinstance(x, dict) and str(x.get('value', '')).startswith(NOTE))]
            if len(k) != len(o): n['note'] += len(o) - len(k); o[:] = k; it = list(enumerate(o))
        for k, v in it:
            if isinstance(v, str) and OLD in v: o[k] = v.replace(OLD, NEW_SPIN if k == 'spin' else NEW); n['text'] += 1
            elif isinstance(v, dict) and v.get('op') == 'block' and len(v.get('parts') or []) == 1 and isinstance(v['parts'][0], dict) and v['parts'][0].get('value') == ADD:
                o[k] = ADD; n['board'] += 1
            else: w(v)
    for op in c['ops']:
        if op['id'].startswith('mnVideo') and op.pop('startFrame', None) is not None: n['startFrame'] += 1
    w(c)
    vids = [o for o in c['ops'] if o['id'].startswith('mnVideo')]
    s = json.dumps(c, ensure_ascii=False)
    assert len(vids) == 6 and not any('startFrame' in o for o in vids) and OLD not in s and NOTE not in s
    assert all(json.dumps(o['prompt'], ensure_ascii=False).count(ADD) == 1 for o in vids)
    return n


if __name__ == '__main__':
    for P in sys.argv[1:]:
        raw = open(P, encoding='utf-8').read(); c = json.loads(raw)
        n = apply(c)
        open(P, 'w', encoding='utf-8').write(json.dumps(c, ensure_ascii=False, indent=1) + ('\n' if raw.endswith('\n') else ''))
        print(P, 'แก้', n)

#!/usr/bin/env python3
"""podcast: ภาพประกอบแบบ "พิธีกรเปิด-ปิด" (พี่หมีสั่ง 4 ธ.ค. 2569 · นักเรียนขอ)
เปิดคลิปด้วยหน้าพิธีกร → ช่วงเล่าเรื่องเป็นภาพประกอบ → ปิดคลิปด้วยหน้าพิธีกร

ใช้ค่า broll ใหม่ `frame` — ทางเดินเดียวกับ few/many (บอร์ด = ช่องภาพประกอบ · วิดีโอ = studio with B-roll cutaways · ref ตัวละครยังแนบ)
แตะ: lookups.brollPlan + ตัวเลือก pdBroll (ตั้งค่ารายการ) + broll (รายเรื่อง)
ใช้: python3 scripts/podcast-broll-frame.py podcast-dev.json podcast-public.json
"""
import json, sys

KEY = 'frame'
PLAN = ('พิธีกรเปิด-ปิด (แบบสารคดีมีพิธีกร · ผู้ใช้เลือก): 2 ฉากแรกของคลิป = พิธีกรในสตูดิโอพูดเปิดเรื่องกับกล้อง (cam ชุดผู้เล่า/พิธีกร) · '
        '2 ฉากสุดท้ายของคลิป = พิธีกรกลับมาสรุปปิดท้ายกับกล้อง · ฉากตรงกลางที่เหลือทั้งหมด cam = "ภาพประกอบ" เล่าเรื่องเป็นภาพ — '
        'vo/sp ยังเป็นคนพูดเดิมต่อเนื่อง (เสียงบรรยาย) · sNth/sNen ฉากภาพประกอบบรรยายฟุตเทจของสิ่งที่กำลังเล่า ต่อเนื่องเป็นเรื่องเดียว '
        'ห้ามหน้าตัวละครหลัก ห้ามคนจริง/คนดัง แบรนด์ โลโก้ ตัวหนังสือ ห้ามทำเหมือนฟุตเทจข่าวจริงของเหตุการณ์ที่ระบุตัวได้ · '
        'มีสินค้า = ภาพประกอบใช้สินค้าจริงตามรูปได้ · ตอนยาวหลายคลิป: เปิดด้วยพิธีกรเฉพาะคลิปแรก ปิดด้วยพิธีกรเฉพาะคลิปสุดท้าย คลิปกลางเป็นภาพประกอบทั้งคลิป · '
        'กฎนี้มาก่อนกฎ cam ภาพกว้าง และจำนวนภาพประกอบ')
OPT = {"value": KEY, "label": "พิธีกรเปิด-ปิด", "icon": "video_camera_front", "desc": "เปิด-ปิดด้วยพิธีกร กลางเรื่องเป็นภาพ"}


def grids(o, out):
    if isinstance(o, dict):
        if o.get('el') == 'grid-select' and o.get('field') in ('pdBroll', 'broll'):
            out.append(o)
        for v in o.values(): grids(v, out)
    elif isinstance(o, list):
        for v in o: grids(v, out)
    return out


def apply(c):
    bp = c['lookups']['brollPlan']
    if KEY in bp:
        return False
    assert {'few', 'many', 'top'} <= set(bp)
    bp[KEY] = PLAN
    gs = grids(c['phases'], [])
    assert sorted(g['field'] for g in gs) == ['broll', 'pdBroll'], [g['field'] for g in gs]
    for g in gs:
        vals = [o['value'] for o in g['options']]
        assert 'top' in vals and KEY not in vals
        g['options'].append(dict(OPT) if g['field'] == 'pdBroll' else {k: OPT[k] for k in ('value', 'label', 'icon')})
        if g['field'] == 'broll':
            g['cols'] = 3   # 6 ตัวเลือก = 2 แถวเต็ม
    return True


def patch(path):
    raw = open(path).read()
    c = json.loads(raw)
    assert json.dumps(c, ensure_ascii=False, indent=1) == raw, 'รูปแบบไฟล์ไม่ใช่ indent=1 ไม่มีขึ้นบรรทัดท้าย'
    if not apply(c):
        print(path, 'มีแล้ว ข้าม'); return False
    open(path, 'w').write(json.dumps(c, ensure_ascii=False, indent=1))
    print(path, 'แก้แล้ว'); return True


if __name__ == '__main__':
    for p in sys.argv[1:]:
        patch(p)

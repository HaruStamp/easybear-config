#!/usr/bin/env python3
"""fashion-bg-lock.py — วิดีโอแฟชั่นล็อกฉากหลังตามบอร์ด (พี่หมี 3 ธ.ค. "แฟชั่นไม่ล็อคฉากหลัง")
อาการ: บอร์ดเป็นเรือนไทย → วิดีโอได้ฉากเรียบ (ลุคบุ๊ก · Omni 1.1 · 20 วิ)
ต้นเหตุ: แบบคลิปที่ไม่ใช้บอร์ดเป็นเฟรมเริ่ม (นอก mirror/walk/spin/live/street หรือ 360p) ส่งบอร์ดเป็น ref เฉย ๆ
  prompt บอกแค่ "Refs: model, garment, pet, place, set pieces" ไม่บอกว่าภาพ 1 = บอร์ด ⇒ โมเดลเลือกฉากเอง (แสง "studio" พาไปฉากเรียบ)
แก้: ต่อท้ายบรรทัด Refs ใน mnVideo* ให้ยึดฉากหลังจากภาพบอร์ด (บอร์ดไม่แตะ)
ใช้: python3 scripts/fashion-bg-lock.py fashion-dev.json fashion-public.json   (รันซ้ำได้ ผลเท่าเดิม) · build-fashion.py เรียก apply() ตอนท้าย
"""
import json, sys

OLD = "Refs (if attached): model, garment front/back/detail, pet, place, set pieces."
ADD = " Image 1 = the board: same place and background all clip."


def apply(c):
    """ใส่เฉพาะตอนบอร์ดเป็น ref (ไม่ใช่เฟรมเริ่ม) — เงื่อนไขกลับด้านของ op.startFrame.when · แบบมีเฟรมเริ่มฉากมากับเฟรมอยู่แล้ว + prompt ยาวจ่อเพดาน"""
    n = 0
    for op in c['ops']:
        if not op['id'].startswith('mnVideo'): continue
        sf = op.get('startFrame')
        assert isinstance(sf, dict) and sf.get('op') == 'cond' and 'when' in sf, op['id']
        blk = {"op": "block", "sep": "", "parts": [{"when": {"op": "not", "a": sf['when']}, "value": ADD}]}
        def w(o):
            nonlocal n
            if isinstance(o, dict):
                for v in o.values(): w(v)
            elif isinstance(o, list):
                for i, v in enumerate(o):
                    if isinstance(v, str) and v.startswith(OLD) and v.find(OLD) == 0 and (i + 1 >= len(o) or o[i + 1] != blk):
                        assert v in (OLD, OLD + "\n"), v
                        o[i:i + 1] = [OLD, blk] + (["\n"] if v.endswith("\n") else []); n += 1; return
                    w(v)
        w(op.get('prompt'))
    done = sum(json.dumps(op.get('prompt'), ensure_ascii=False).count(ADD.strip()) for op in c['ops'] if op['id'].startswith('mnVideo'))
    assert done == 6, done
    return n


if __name__ == '__main__':
    for P in sys.argv[1:]:
        raw = open(P, encoding='utf-8').read()
        c = json.loads(raw)
        n = apply(c)
        open(P, 'w', encoding='utf-8').write(json.dumps(c, ensure_ascii=False, indent=1) + ('\n' if raw.endswith('\n') else ''))
        print(P, 'แก้', n, 'จุด')

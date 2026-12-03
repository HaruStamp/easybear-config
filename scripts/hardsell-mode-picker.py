#!/usr/bin/env python3
"""hardsell: เพิ่มตัวเลือกโหมด ออโต้/ทีละขั้น ในหน้าตั้งค่า (ลูกค้าขอ 3 ธ.ค. 2569)
หน้าจอทีละขั้นมีครบอยู่แล้ว (ปุ่ม 'เริ่มแบบทีละขั้น' · Gen ภาพรายคลิป ฯลฯ ผูก values.mode=manual) แต่ไม่มีที่ให้เลือก → ค้างออโต้
ลอกบล็อก "โหมดการผลิต" จาก podcast (grid-select field mode) วางก่อนปุ่มเริ่ม
ใช้: python3 scripts/hardsell-mode-picker.py hardsell-dev.json [hardsell-public.json]
"""
import json, sys
BLOCK = {"el": "box", "className": "flex flex-col gap-2.5", "card": [
    {"el": "text", "value": "โหมดการผลิต", "icon": "bolt", "className": "!text-[13px] @[420px]:!text-[12.5px] font-bold uppercase tracking-[0.14em] opacity-60 flex flex-row items-center gap-1.5 leading-none"},
    {"el": "grid-select", "field": "mode", "cols": 2, "contained": True, "options": [
        {"value": "auto", "label": "ออโต้", "desc": "กดครั้งเดียวจบ — บท ภาพ วิดีโอต่อเนื่อง", "icon": "bolt"},
        {"value": "manual", "label": "ทีละขั้น", "desc": "เขียนบท → ตรวจ → สร้างภาพ → วิดีโอ", "icon": "fact_check"}],
     "className": "!min-h-[48px] @[420px]:!min-h-0"}]}
for path in sys.argv[1:]:
    c = json.load(open(path))
    L = c['phases'][0]['form'][0]['card'][0]['card']
    if any('"field": "mode"' in json.dumps(x, ensure_ascii=False) for x in L):
        print(path, 'มีแล้ว ข้าม'); continue
    i = next(i for i, x in enumerate(L) if x.get('el') == 'run-button')
    assert L[i + 1].get('el') == 'gen-phase' and 'ทีละขั้น' in json.dumps(L[i + 1]['label'], ensure_ascii=False)
    L.insert(i, BLOCK)
    raw = open(path).read()
    ind = 2 if raw.startswith('{\n  "') else 1
    assert raw == json.dumps(json.loads(raw), ensure_ascii=False, indent=ind) + ('\n' if raw.endswith('\n') else ''), 'รูปแบบไฟล์ไม่ตรง'
    open(path, 'w').write(json.dumps(c, ensure_ascii=False, indent=ind) + ('\n' if raw.endswith('\n') else ''))
    print(path, 'แก้แล้ว (แทรกที่', i, ')')

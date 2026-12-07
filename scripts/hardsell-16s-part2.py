#!/usr/bin/env python3
# 2026-12-07 พี่หมีแจ้ง: hardsell ตั้ง 16 วิ แต่ได้คลิป 8 วิบ่อย
# ต้นเหตุ (config):
#  ① ปุ่มกลุ่ม gen-phase "Gen วิดีโอทั้งหมด" / "ลองใหม่ที่พลาด" รัน ops ["mnVideo2","mnVideo"] = ช่วง 2 ก่อนช่วง 1
#     (genPhase เดิน ops ตามลำดับ array) ⇒ ช่วง 2 ไม่มีเฟรมต่อจากช่วง 1 · ตรงข้ามกับ stages/gens/chain ที่แก้ไปแล้ว
#  ② ตัวนับ "เหลือ/พลาด N คลิป" นับแค่คลิปที่ไม่มีช่วงแรก (tasks - slot video) ⇒ คลิป 16 วิที่ช่วง 2 ล้ม
#     (เช่น Flow ติดลิมิต) นับเป็น 0 ⇒ ปุ่ม "ลองใหม่ที่พลาด" ซ่อน · ปุ่มโหลดรวมได้แค่ช่วงแรก = 8 วิ
# แก้: เรียง ops ต้น→ท้าย · ตัวนับ = ไม่มีช่วงแรก + (คลิปยาว >10 วิ ที่มีช่วงแรกแต่ไม่มีช่วงท้าย)
# ใช้: python3 scripts/hardsell-16s-part2.py hardsell-dev.json [hardsell-public.json]
import json, sys

OLD_MISS = {"op": "sub", "a": {"op": "count", "from": "tasks"}, "b": {"op": "count", "from": "tasks", "slot": "video"}}
PART2_MISS = {"op": "sub", "a": {"op": "count", "from": "tasks", "where": "eSec>10", "slot": "video"},
              "b": {"op": "count", "from": "tasks", "where": "eSec>10", "slot": "video2"}}
NEW_MISS = {"op": "add", "a": OLD_MISS, "b": PART2_MISS}
ALL_VIDEO = {"op": "eq", "a": {"op": "count", "from": "tasks", "slot": "video"}, "b": {"op": "count", "from": "tasks"}}
NO_MISS = {"op": "eq", "a": NEW_MISS, "b": 0}
REORDER = {("mnVideo2", "mnVideo"): ["mnVideo", "mnVideo2"],
           ("mnBoard", "mnVideo2", "mnVideo"): ["mnBoard", "mnVideo", "mnVideo2"]}

def sub(o, stats):
    """แทนที่นิพจน์ทั้งก้อน (เทียบด้วย ==) ใน gen-phase ที่รันวิดีโอเท่านั้น"""
    if o == NEW_MISS or o == NO_MISS: return o   # แก้แล้ว — รันซ้ำไม่ซ้อน
    if o == OLD_MISS: stats['miss'] += 1; return NEW_MISS
    if o == ALL_VIDEO: stats['all'] += 1; return NO_MISS
    if isinstance(o, dict): return {k: sub(v, stats) for k, v in o.items()}
    if isinstance(o, list): return [sub(v, stats) for v in o]
    return o

def walk(o, stats):
    if isinstance(o, dict):
        if o.get('el') == 'gen-phase' and 'mnVideo' in (o.get('ops') or []):
            key = tuple(o['ops'])
            if key in REORDER: o['ops'] = REORDER[key]; stats['reorder'] += 1
            for k in ('label', 'when'):
                if k in o: o[k] = sub(o[k], stats)
            return
        for v in o.values(): walk(v, stats)
    elif isinstance(o, list):
        for v in o: walk(v, stats)

for p in sys.argv[1:]:
    raw = open(p, encoding='utf-8').read(); c = json.loads(raw)
    stats = {'reorder': 0, 'miss': 0, 'all': 0}
    walk(c['phases'], stats)
    ind = 1 if raw.startswith('{\n "') else (2 if raw.startswith('{\n  "') else None)
    out = json.dumps(c, ensure_ascii=False, indent=ind) + ('\n' if raw.endswith('\n') else '')
    open(p, 'w', encoding='utf-8').write(out); print('ok', p, stats)

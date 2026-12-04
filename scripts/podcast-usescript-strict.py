#!/usr/bin/env python3
"""podcast: โหมด "ฉันมีบทแล้ว" + มีสินค้า → หมีทิ้งบทลูกค้าแล้วแต่งบทขายใหม่ (VC-5321 · VC-5317 · 3 ธ.ค. 2569)

ต้นเหตุ (เทสสด Dev d306fdd0 · eb_render_op mnPlan run): prompt ยังแนบ "รูปแบบรายการ … → CTA" (formatPlan)
+ genreProd + "ราคา · โปรโมชั่น · CTA ที่ผู้ใช้อยากให้พูด" ไว้ใน ★ ข้อมูลตอน ซึ่งอยู่ "หลัง" บล็อกบทลูกค้า
⇒ โมเดลยึดของท้ายสุด แต่งบทรีวิวขายใหม่ทั้งดุ้น มีราคา 159 + "สั่งในตะกร้า" ที่บทไม่มี

แก้ (แตะ mnPlan.systemInstruction เท่านั้น):
 1. ราคา/โปรโมชั่น/CTA → แนบเฉพาะ useScript != 1
 2. formatPlan + genreProd → ว่างเมื่อ useScript = 1
 3. ต่อท้าย system instruction: ย้ำบทลูกค้าเป็นคำสั่งสุดท้าย (สินค้าแค่ปรากฏในภาพ ห้ามเติมคำขาย)
ใช้: python3 scripts/podcast-usescript-strict.py podcast-dev.json podcast-public.json
"""
import json, sys

MARK = 'VC-5321'
TAIL = ('\n\n🔴 ย้ำครั้งสุดท้าย (' + MARK + ' · โหมดใช้บทของผู้ใช้ — สำคัญกว่าทุกกฎข้างบนรวมถึงข้อมูลตอน): '
        'vo ทุกฉากต้องมาจากบทของผู้ใช้ระหว่าง <<< >>> เท่านั้น ตามระดับความเป๊ะที่ผู้ใช้เลือก · '
        'ห้ามแต่งบทใหม่ ห้ามเติมคำขาย จุดขาย ราคา โปรโมชั่น หรือคำชวนซื้อ/CTA ที่ไม่มีในบท · '
        'ไม่ต้องทำตามกฎฮุค ปมค้าง CTA และรูปแบบรายการ (บทของผู้ใช้คือเนื้อหาทั้งหมด) · '
        'สินค้า (ถ้ามี) แค่ปรากฏในภาพตามการวางสินค้าที่เลือก (เขียนลงคำอธิบายภาพ s*th/s*en) — พูดถึงสินค้าเฉพาะตอนที่บทพูดถึง · '
        'hook = ประโยคแรกของบทตรงตัว · caption/coverTitle/synopsis สรุปจากบท ห้ามใส่ราคาหรือคำชวนซื้อที่บทไม่มี\n')

NO_SCRIPT = {"op": "not", "a": {"op": "eq", "a": "{item.useScript}", "b": "1"}}


def apply(c):
    ops = c['ops']
    plan = next(o for o in ops if o['id'] == 'mnPlan') if isinstance(ops, list) else ops['mnPlan']
    si = plan['systemInstruction']['parts']
    if any(isinstance(p, dict) and MARK in json.dumps(p, ensure_ascii=False) for p in si):
        return False
    info = si[26]
    assert isinstance(info['parts'][0], str) and '★ ข้อมูลตอน' in info['parts'][0]
    body = info['parts'][1]['parts']
    # 1. ราคา/CTA
    price = body[2]['parts'][0]
    assert 'ราคา: {item.price}' in json.dumps(price, ensure_ascii=False) and price['when'] == 'item.hasProduct!=ไม่มี'
    price['when'] = {"op": "and", "list": [{"op": "not", "a": {"op": "eq", "a": "{item.hasProduct}", "b": "ไม่มี"}}, NO_SCRIPT]}
    # 2. formatPlan + genreProd
    assert body[6].get('table') == 'formatPlan' and body[8].get('table') == 'genreProd'
    for i in (6, 8):
        body[i] = {"op": "cond", "when": {"op": "eq", "a": "{item.useScript}", "b": "1"}, "then": "", "else": body[i]}
    # 3. ย้ำท้ายสุด
    assert len(si) == 27
    si.append({"op": "block", "sep": "", "parts": [{"when": "item.useScript=1", "value": TAIL}]})
    return True


def patch(path):
    c = json.load(open(path))
    if not apply(c):
        print(path, 'มีแล้ว ข้าม'); return False
    open(path, 'w').write(json.dumps(c, ensure_ascii=False, indent=1))
    print(path, 'แก้แล้ว'); return True


if __name__ == '__main__':
    for p in sys.argv[1:]:
        patch(p)

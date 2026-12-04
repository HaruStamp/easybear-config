#!/usr/bin/env python3
"""showhow: กล่อง "เริ่มคลิปแรก" แบบกระชับ (พี่หมี 4 ธ.ค. "ออกแบบให้กระชับ เข้าใจง่าย สวย")
เดิม (VC-0126 · 16 พ.ย.): 3 ขั้นยาว + ต้องกด 2 ปุ่มชื่อคล้ายกัน ("เพิ่มงานแรก" → "เพิ่มงานใหม่") + บอกให้ "กลับมาหน้านี้" เอง
ใหม่:
 1. กล่อง = หัวข้อ 1 บรรทัด + คำอธิบาย 1 บรรทัด + ปุ่มเดียว (ไม่มีรายการขั้นตอน)
 2. ปุ่ม "เพิ่มงานแรก" = add-edit เปิดหน้าพิมพ์งานทันที (ข้ามหน้ารายการงาน)
 3. หน้าแก้งาน: ตอนมีงานเดียว ปุ่ม "บันทึกงาน" พากลับหน้าตั้งค่า (ปุ่มเริ่มอยู่ที่นั่น) · มีหลายงาน = กลับหน้ารายการงานเหมือนเดิม
ใช้: python3 scripts/showhow-first-job.py showhow-dev.json [showhow-public.json]
"""
import json, sys, copy

MARK = 'เริ่มคลิปแรก'
ONE = {"op": "eq", "a": {"op": "count", "from": "products"}, "b": 1}
MANY = {"op": "not", "a": ONE}


def new_box(old_btn):
    btn = {"el": "button", "action": "add-edit", "coll": "products", "to": "productEdit",
           "addDefaults": {"name": "", "enabled": "true", "hasProduct": "1 ชิ้น"},
           "label": "เพิ่มงานแรก", "icon": "add", "variant": "solid",
           "className": "self-start !h-12 !px-6 !rounded-xl !text-[17px] @[640px]:!text-[16px] font-bold mt-1"}
    return {
        "el": "box",
        "when": {"op": "eq", "a": {"op": "count", "from": "products"}, "b": 0},
        "className": "flex flex-col gap-1.5 rounded-2xl p-5 @[640px]:p-6 bg-[var(--ev-accent)]/[0.07] border border-[var(--ev-accent)]/20",
        "card": [
            {"el": "text", "value": "เริ่มคลิปแรก",
             "className": "!text-[20px] @[640px]:!text-[19px] font-bold !text-[var(--ev-text)] leading-snug"},
            {"el": "text", "value": "บอกหมีว่าจะทำอะไรให้ดู แล้วกดเริ่ม หมีทำให้จบ",
             "className": "!text-[15px] @[640px]:!text-[14.5px] leading-relaxed !text-[var(--ev-text)] opacity-70"},
            btn,
        ]}


def find_save(o, out):
    if isinstance(o, dict):
        if o.get('el') == 'button' and o.get('action') == 'edit-close' and o.get('label') == 'บันทึกงาน' and o.get('to') == 'products':
            out.append(o)
        for v in o.values(): find_save(v, out)
    elif isinstance(o, list):
        for i, v in enumerate(o): find_save(v, out)
    return out


def apply(c):
    cards = c['phases'][0]['form'][0]['card'][0]['card']
    box = cards[1]
    s = json.dumps(box, ensure_ascii=False)
    if '"บอกหมีว่าจะทำอะไรให้ดู' in s:
        return False
    assert box.get('el') == 'box' and 'เริ่มคลิปแรกใน 3 ขั้น' in s, 'ไม่พบกล่องเดิม'
    cards[1] = new_box(box['card'][-1])
    # หน้าแก้งาน: ปุ่มบันทึก 2 ตัว (งานเดียว → ตั้งค่า · หลายงาน → รายการ)
    saves = find_save(c['phases'], [])
    assert len(saves) == 1, len(saves)
    sv = saves[0]
    for parent_list in _parents(c['phases'], sv):
        i = next(k for k, x in enumerate(parent_list) if x is sv)
        first = copy.deepcopy(sv); first['to'] = 'setup'; first['when'] = ONE
        sv['when'] = MANY
        parent_list.insert(i, first)
        break
    return True


def _parents(o, target, acc=None):
    acc = [] if acc is None else acc
    if isinstance(o, dict):
        for v in o.values(): _parents(v, target, acc)
    elif isinstance(o, list):
        if any(x is target for x in o): acc.append(o)
        for v in o: _parents(v, target, acc)
    return acc


if __name__ == '__main__':
    for P in sys.argv[1:]:
        raw = open(P, encoding='utf-8').read()
        c = json.loads(raw)
        ind = 2 if raw.startswith('{\n  "') else 1
        assert json.dumps(c, ensure_ascii=False, indent=ind) + ('\n' if raw.endswith('\n') else '') == raw, 'รูปไฟล์ไม่ตรง'
        if not apply(c):
            print(P, 'มีแล้ว ข้าม'); continue
        open(P, 'w', encoding='utf-8').write(json.dumps(c, ensure_ascii=False, indent=ind) + ('\n' if raw.endswith('\n') else ''))
        print(P, 'แก้แล้ว')

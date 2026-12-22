#!/usr/bin/env python3
"""showhow v153: ปุ่มลัด "แนบรูปหน้าตัวละคร" ในหน้าแก้งาน (VC-0049 · ใบ mxzbmktpgfwq · 23 ธ.ค.)

อาการ: ลูกค้าหาช่องแนบรูปหน้าไม่เจอ — ค่าเริ่ม "เห็นแค่มือ" ซ่อนทั้งชุด "ตัวละคร"
        และชุดนี้อยู่ใต้ "ผู้แสดงเป็นอะไร" กับ "ไมค์" ถึงเปิดแล้วก็ยังอยู่ไกลจากจุดที่กด
แก้ (หน้าจอเท่านั้น ไม่แตะ ops/prompt/ค่าเริ่ม/option.value):
  1. ยังไม่ใช่ "เห็นเต็มตัว" → มีปุ่มใต้ "ผู้แสดงเห็นแค่ไหน" กดแล้วเป็น "เห็นเต็มตัว"
  2. ย้ายชุด "ตัวละคร" (ป้าย · ตัวเลือก · กล่องแนบรูป) มาอยู่ตรงที่ปุ่มนั้นอยู่
ปุ่ม setField ตั้งได้ทีละช่อง จึงยังต้องเลือก "ใช้รูปตัวละคร" อีก 1 ครั้ง

ใช้: showhow-v153-face-button.py [ไฟล์ config ...]  (ค่าเริ่ม showhow-dev.json)
"""
import json, sys, pathlib

ROOT = pathlib.Path(__file__).resolve().parent.parent
FULL = "คนเดียวเต็มตัว"
IS_FULL = {"op": "eq", "a": "{item.people}", "b": FULL}
LABEL = "แนบรูปหน้าตัวละคร"


def main(path):
    raw = path.read_text(encoding="utf-8")
    assert LABEL not in raw, f"{path.name}: แพตช์แล้ว"
    d = json.loads(raw)
    ops = json.dumps(d["ops"], ensure_ascii=False)
    hits = []

    def walk(o):
        if isinstance(o, dict):
            c = o.get("card")
            if isinstance(c, list) and any(isinstance(x, dict) and x.get("field") == "peopleSrc" for x in c):
                hits.append(c)
            for v in o.values():
                walk(v)
        elif isinstance(o, list):
            for v in o:
                walk(v)
    walk(d["phases"])
    assert len(hits) == 1, len(hits)
    card = hits[0]
    s = next(i for i, x in enumerate(card) if x.get("field") == "peopleSrc")
    trio = card[s - 1:s + 2]
    assert trio[0].get("value") == "ตัวละคร" and all(x["when"] == IS_FULL for x in trio)
    del card[s - 1:s + 2]
    p = next(i for i, x in enumerate(card) if x.get("field") == "people")
    btn = {"el": "button", "action": "setField", "to": "people", "value": FULL, "label": LABEL,
           "icon": "add_photo_alternate", "variant": "ghost",
           "when": {"op": "not", "a": IS_FULL},
           "className": "w-full justify-center !min-h-[44px] !rounded-xl font-bold border border-[var(--ev-border)] !bg-[var(--ev-surface)] !text-[var(--ev-accent)]"}
    card[p + 1:p + 1] = [btn] + trio
    use = trio[1]["options"][1]
    assert use["label"] == "ใช้รูปตัวละคร"
    use["desc"] = "แนบรูปหน้า 1 รูป · หน้าเดิมทุกช็อต"
    assert json.dumps(d["ops"], ensure_ascii=False) == ops
    path.write_text(json.dumps(d, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    print("patched", path.name)


if __name__ == "__main__":
    for p in sys.argv[1:] or [str(ROOT / "showhow-dev.json")]:
        main(pathlib.Path(p))

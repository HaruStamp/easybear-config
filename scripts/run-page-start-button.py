#!/usr/bin/env python3
"""หน้า 2 ผลิต: เพิ่มปุ่ม "เริ่ม" ตอนยังไม่มีคลิปเลย (19 ธ.ค.)

บั๊ก (lazybear-flow เทสลิงก์ขายบิวตี้ mxtbhga1qctj): ผู้ใช้กดแท็บ "2 ผลิต" ก่อนกดเริ่มที่หน้า 1
→ หน้า 2 ขึ้น "พร้อมผลิต — กดปุ่มด้านขวา" แต่ไม่มีปุ่ม เพราะปุ่ม "ทำต่อให้ครบ" ต้องมี tasks > 0
และปุ่ม "เริ่มแบบออโต้" อยู่หน้า 1 เท่านั้น
แก้: โคลนปุ่ม "ทำต่อให้ครบ" (กล่องเดียวกับปุ่มหยุดพัก) เป็นปุ่ม "เริ่มแบบออโต้" แสดงเมื่อ tasks == 0
+ ไม่ได้กำลังรัน + โหมดออโต้ · disabled/reason ยกจากปุ่มเริ่มหน้า 1 · idempotent (ใส่ key __startOnRun)

ใช้: python3 scripts/run-page-start-button.py beauty-dev.json [ไฟล์อื่น ...]
"""
import copy, json, sys

RUNNING = {"op": "or", "list": [{"op": "eq", "a": "{values.__runState}", "b": s} for s in ("running", "cooldown", "retrying")]}


def find_run_buttons(node, parent_list=None, out=None):
    if out is None:
        out = []
    if isinstance(node, dict):
        if node.get("el") == "run-button":
            out.append((node, parent_list))
        for v in node.values():
            find_run_buttons(v, None, out) if not isinstance(v, list) else find_run_buttons(v, v, out)
    elif isinstance(node, list):
        for v in node:
            find_run_buttons(v, node, out)
    return out


def label_text(b):
    return json.dumps(b.get("label"), ensure_ascii=False)


def patch(path):
    d = json.load(open(path))
    btns = find_run_buttons(d)
    if any(b.get("__startOnRun") for b, _ in btns):
        print(f"{path}: มีแล้ว ข้าม")
        return
    start = [b for b, _ in btns if "เริ่มแบบออโต้" in label_text(b)]
    cont = [(b, lst) for b, lst in btns if "ทำต่อให้ครบ" in label_text(b)]
    assert len(start) == 1 and len(cont) == 1, (path, len(start), len(cont))
    src, lst = cont[0]
    nb = copy.deepcopy(src)
    nb["label"] = start[0]["label"]
    nb["when"] = {"op": "and", "list": [
        {"op": "not", "a": RUNNING},
        {"op": "eq", "a": {"op": "count", "from": "tasks"}, "b": 0},
        {"op": "eq", "a": "{values.mode}", "b": "auto"},
    ]}
    nb["disabledWhen"] = copy.deepcopy(start[0].get("disabledWhen"))
    nb["reason"] = start[0].get("reason")
    nb["__startOnRun"] = True
    lst.insert(lst.index(src), nb)
    # คงรูปแบบไฟล์เดิม: บรรทัดเดียว หรือ indent ตามบรรทัดที่ 2 + บรรทัดว่างท้ายเดิม
    raw = open(path).read()
    lines = raw.split("\n")
    if len(lines) > 2:
        indent = len(lines[1]) - len(lines[1].lstrip(" "))
        out = json.dumps(d, ensure_ascii=False, indent=indent)
    else:
        out = json.dumps(d, ensure_ascii=False)
    if raw.endswith("\n"):
        out += "\n"
    open(path, "w").write(out)
    print(f"{path}: เพิ่มปุ่มเริ่มหน้า 2 แล้ว")


if __name__ == "__main__":
    for p in sys.argv[1:]:
        patch(p)

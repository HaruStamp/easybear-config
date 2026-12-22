#!/usr/bin/env python3
"""showhow: ไทม์แลปส์ช่วงสุดท้ายต้องทำงานเสร็จเต็มพื้นที่ (ใบ mxys66eow4l3 · 22 ธ.ค.)

ต้นเหตุที่สันนิษฐาน (รอพิสูจน์ด้วยคลิปเทียบ): ช่วง 2+ ส่งแค่เฟรมท้ายช่วงก่อน + ข้อความ
และข้อความไม่เคยบอกว่าช่วงสุดท้ายต้องเสร็จครบ
แก้: ต่อท้ายฉากสุดท้ายของช่วง เฉพาะโหมดไทม์แลปส์ เฉพาะช่วงสุดท้าย (svSec = K*10)
    เฉพาะช่วง 2-6 · คลิป 10 วิไม่แตะ (ช่วง 1 แนบบอร์ดซึ่งเห็นงานเสร็จอยู่แล้ว และที่ว่างไม่พอ)

ใช้: showhow-v152-timelapse-finish.py [ไฟล์ config ...]  (ค่าเริ่ม showhow-dev.json)
"""
import json, sys, pathlib

ROOT = pathlib.Path(__file__).resolve().parent.parent
# สั้นเพราะกรณียาวสุดก่อนแพตช์เหลือที่ว่าง ~74 ตัว (config-guard G9 · เพดาน 3900)
FINISH = "\nFINAL PART: by second 8 the job is done edge to edge, no gaps."


def patch_op(op, k):
    parts = op["prompt"]["parts"]
    last = "{item.s%den}" % (k * 5)
    hits = []
    for i, p in enumerate(parts):
        for b in (p.get("parts", []) if isinstance(p, dict) and p.get("op") == "block" else []):
            v = b.get("value")
            if (isinstance(v, dict) and v.get("op") == "concat" and last in json.dumps(v["parts"][-1])
                    and v["parts"][0] in ("\n", "\n— ") and b["when"].get("op") == "eq"):
                hits.append((i, b["when"]))
    assert len(hits) == 1, f"{op['id']}: เจอฉากท้ายไทม์แลปส์ {len(hits)} จุด"
    i, tl = hits[0]
    # แทรกหลังข้อความบนจอของฉากสุดท้าย (บล็อกถัดจากฉาก)
    assert "{item.ov%d}" % (k * 5) in json.dumps(parts[i + 1]), op["id"]
    final = {"op": "eq", "a": "{values.svSec}", "b": str(k * 10)}
    parts.insert(i + 2, {"op": "block", "sep": "", "parts": [
        {"when": {"op": "and", "list": [tl, final]}, "value": FINISH}]})


def main(path):
    raw = path.read_text(encoding="utf-8")
    assert "FINAL PART: by second 8" not in raw, f"{path.name}: แพตช์แล้ว"
    d = json.loads(raw)
    ids = {f"mnVideo{i}": i for i in range(2, 7)}
    done = []
    for op in d["ops"]:
        if op.get("id") in ids:
            patch_op(op, ids[op["id"]])
            done.append(op["id"])
    assert len(done) == 5, done
    path.write_text(json.dumps(d, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    print("patched", path.name, done)


if __name__ == "__main__":
    for p in sys.argv[1:] or [str(ROOT / "showhow-dev.json")]:
        main(pathlib.Path(p))

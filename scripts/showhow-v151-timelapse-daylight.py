#!/usr/bin/env python3
"""showhow: ไทม์แลปส์ให้แสงเปลี่ยนตามเวลาของวัน (พี่หมีเลือก 10 ธ.ค. mxgzk4pwzsee)

ต้นเหตุ: prompt วิดีโอสั่งแสงคงที่ 3 จุด (Light: เดียวทุกช่วง · LOCATION LOCK "light"
· CONTINUATION "same light") สวนกับ "daylight and shadows sweep"
แก้เฉพาะโหมดไทม์แลปส์: แบ่งเวลาของวันให้แต่ละช่วง 10 วิ + ถอด light ออกจากคำล็อก

ใช้: showhow-v151-timelapse-daylight.py [ไฟล์ config ...]  (ค่าเริ่ม showhow-dev.json)
"""
import json, sys, pathlib

ROOT = pathlib.Path(__file__).resolve().parent.parent

# จุดเวลาของวัน: ขอบช่วงที่ 0..6 (ช่วง K ของ N ช่วง = จุด (K-1)/N ถึง K/N)
MOMENTS = [
    "blue dawn",
    "early-morning sun",
    "bright mid-morning",
    "white noon sun",
    "warm afternoon",
    "orange golden hour",
    "blue dusk, lamps on",
]


def table():
    out = {}
    for n in range(1, 7):
        for k in range(1, n + 1):
            a = MOMENTS[round((k - 1) * 6 / n)]
            b = MOMENTS[round(k * 6 / n)]
            out[f"{n * 10}|{k}"] = f". Light visibly shifts from {a} to {b}, shadows swinging"
    return out


def find_timelapse_cond(node):
    """เงื่อนไข when ของบล็อก ONE LOCKED TAKE = ตัวตัดสินโหมดไทม์แลปส์ที่ใช้อยู่แล้ว"""
    if isinstance(node, dict):
        v = node.get("value")
        if "when" in node and isinstance(v, str) and "ONE LOCKED TAKE" in v:
            return node["when"]
        for x in node.values():
            r = find_timelapse_cond(x)
            if r:
                return r
    elif isinstance(node, list):
        for x in node:
            r = find_timelapse_cond(x)
            if r:
                return r
    return None


def patch_op(op, k):
    tl = find_timelapse_cond(op["prompt"])
    assert tl, f"{op['id']}: ไม่พบเงื่อนไขไทม์แลปส์"
    hits = {"light": 0, "lock": 0, "cont": 0, "sheet": 0}

    def cond(then, other):
        return {"op": "cond", "when": tl, "then": then, "else": other}

    def walk(node):
        if isinstance(node, str):
            if node.startswith(". Light: {item.palette}. "):
                hits["light"] += 1
                head = ". Light: {item.palette}"
                lookup = {"op": "lookup", "table": "lightTL", "key": "{values.svSec}|%d" % k, "fallback": head}
                return {"op": "concat", "parts": [cond(lookup, head), node[len(head):]]}
            if node.startswith("LOCATION LOCK: ") and "window and light in every scene" in node:
                hits["lock"] += 1
                return cond(node.replace("window and light in every scene", "window in every scene"), node)
            if node.startswith("CONTINUATION — part ") and "same room, light, objects" in node:
                hits["cont"] += 1
                return cond(node.replace("same room, light, objects", "same room, objects"), node)
            if k == 1 and "room, fixtures, light; others" in node:  # ช่วง 2+ ไม่แนบบอร์ดในโหมดนี้อยู่แล้ว
                hits["sheet"] += 1
                return cond(node.replace("room, fixtures, light; others", "room, fixtures; others"), node)
            return node
        if isinstance(node, list):
            return [walk(x) for x in node]
        if isinstance(node, dict):
            return {key: (v if key == "when" else walk(v)) for key, v in node.items()}
        return node

    op["prompt"] = walk(op["prompt"])
    want = {"light": 1, "lock": 1, "cont": 0 if k == 1 else 1, "sheet": 1 if k == 1 else 0}
    assert hits == want, f"{op['id']}: เจอ {hits} คาด {want}"


def main(path):
    d = json.loads(path.read_text(encoding="utf-8"))
    assert "lightTL" not in d["lookups"], f"{path.name}: แพตช์แล้ว"
    d["lookups"]["lightTL"] = table()
    ids = {"mnVideo": 1, **{f"mnVideo{i}": i for i in range(2, 7)}}
    done = []
    for op in d["ops"]:
        if op.get("id") in ids:
            patch_op(op, ids[op["id"]])
            done.append(op["id"])
    assert len(done) == 6, done
    path.write_text(json.dumps(d, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    print("patched", path.name, done)


if __name__ == "__main__":
    for p in sys.argv[1:] or [str(ROOT / "showhow-dev.json")]:
        main(pathlib.Path(p))

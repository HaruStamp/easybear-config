#!/usr/bin/env python3
# minimal-dev v69: แนบรูปใบหน้า + กรอก "ลุค / สไตล์การแต่งตัว" แล้วชุดต้องตามที่กรอก (ใบลูกค้า VC-4665 · 29 พ.ย.)
#   บั๊ก: charBoard (ใช้รูปใบหน้าที่แนบ) เขียน "ชุดเดิม" + charVideoEN เขียน "same outfit too" / "identity, outfit"
#   ⇒ โมเดลภาพ/วิดีโอใส่ชุดตามรูปใบหน้า ทับชุดที่ผู้ใช้กรอก (charLook เข้าบทแล้ว แต่บอร์ด/วิดีโอบังคับชุดในรูป)
#   ทางแก้: ตาราง charBoardLook / charVideoENLook = ข้อความเดิม แต่ชุดไม่เอาจากรูป + ต่อ charLook ตรงจุดเดิม (กลาง prompt)
#     ★ไม่ต่อท้าย prompt — วัดด้วยบทยาวระดับจริง บอร์ด/วิดีโอบางแบบ 4,000+ อยู่แล้ว engine ตัดท้ายที่ 3,900 = บรรทัดท้ายหาย
#     ใช้เมื่อ: แนบรูปใบหน้า · มีพรีเซนเตอร์ไทย 1 คน · ผู้แสดงไม่ใช่สัตว์ · charLook ไม่ว่าง
#   ไม่กรอก charLook / โหมดอื่น = prompt เดิมทุกไบต์ (ชุดยังล็อกตามรูปเหมือนเดิม · กันชุดเปลี่ยนทุกฉาก VC-3028)
# ใช้: python3 scripts/minimal-v69-outfit-from-look.py [minimal-dev.json]   (รันซ้ำได้)
import json, sys, copy
F = sys.argv[1] if len(sys.argv) > 1 else 'minimal-dev.json'
d = json.load(open(F, encoding='utf-8'))
FACE = "ใช้รูปใบหน้าที่แนบ — ล็อกหน้าเป็นคนเดิมทุกช็อต"
PRES = "มีพรีเซนเตอร์ไทย 1 คนในคลิป"
K1, K2 = PRES + '|' + FACE, PRES + '|' + FACE + '|pets'
L = d['lookups']
REP = {  # table: [(key, เดิม, ใหม่)]
  'charBoard': [(K1, 'ห้ามเปลี่ยนเป็นคนอื่น ชุดเดิม ปรับได้เฉพาะ', 'ห้ามเปลี่ยนเป็นคนอื่น ไม่ใช้ชุดในรูป ปรับได้เฉพาะ'),
                (K2, '100% ชุดเดิม ปรับได้แค่', '100% ไม่ใช้ชุดในรูป ปรับได้แค่')],
  'charVideoEN': [(K1, 'ethnicity; same outfit too; only', "ethnicity; outfit as below, not the photo's; only"),
                  (K2, 'age, identity, outfit), never', "age, identity; outfit as below, not the photo's), never")],
}
TAIL = {'charBoard': ' · ชุดทุกช่อง: {values.charLook}', 'charVideoEN': ' Outfit in every shot: {values.charLook}.'}
for t, reps in REP.items():
    nt = copy.deepcopy(L[t])
    for k, a, b in reps:
        src = L[t][k]
        assert src.count(a) == 1, (t, k)
        nt[k] = src.replace(a, b)
    L[t + 'Look'] = nt
eq = lambda a, b: {"op": "eq", "a": a, "b": b}
WHEN = {"op": "and", "list": [
    eq("{values.svCharSrc}", FACE), eq("{values.svChar}", PRES),
    {"op": "not", "a": {"op": "or", "list": [eq("{values.svCast}", x) for x in ("สัตว์จริง", "สัตว์ทำตัวเหมือนคน", "สัตว์เลี้ยง + เจ้าของ")]}},
    {"op": "not", "a": eq("{values.charLook}", "")},
]}
def wrap(node):   # หา lookup ของตารางเดิม แล้วห่อด้วย cond (ห่อแล้ว = ข้าม)
    n = 0
    if isinstance(node, dict):
        for k, v in list(node.items()):
            if isinstance(v, dict) and v.get('op') == 'lookup' and v.get('table') in TAIL:
                lk = copy.deepcopy(v); lk['table'] = v['table'] + 'Look'
                node[k] = {"op": "block", "sep": "", "parts": [{"when": WHEN, "value": {"op": "concat", "parts": [lk, TAIL[v['table']]]}}, {"when": {"op": "not", "a": WHEN}, "value": v}]}; n += 1   # block = combinator ในตัว (cond อยู่ใน hook-pack · ยาม ② ไม่โหลด)
            elif isinstance(v, dict) and v.get('op') == 'block' and v.get('parts') and v['parts'][0].get('when') == WHEN: continue
            else: n += wrap(v)
    elif isinstance(node, list):
        for v in node: n += wrap(v)
    return n
n = sum(wrap(o['prompt']) for o in d['ops'] if o['id'] in ('mnBoard', 'mnBoard2', 'mnBoard3', 'mnVideo', 'mnVideo2', 'mnVideo3'))
done = sum(json.dumps(o['prompt']).count('Look"') for o in d['ops'] if o['id'].startswith(('mnBoard', 'mnVideo')))
assert n in (0, 6) and done == 6, (n, done)
print(f'v69: ชุดตามลุคที่กรอก (แนบรูปใบหน้า) ห่อ lookup {n} op (รวมที่ห่อแล้ว {done})')
open(F, 'w', encoding='utf-8').write(json.dumps(d, ensure_ascii=False, indent=2))

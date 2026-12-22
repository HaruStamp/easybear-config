#!/usr/bin/env python3
"""บิวตี้ r8: ภาพเปิดหมวดตาเห็นมุมปาก + โลโก้จากกล่องย้ายไปอยู่บนตัวสินค้า (22 ธ.ค. 2569)
ต้นเหตุ (ดูภาพ r7 จริง 2/2):
 - ช่องบอร์ดเกือบจัตุรัส พอภาพเปิดเป็น 9:16 โมเดลคงขนาดตาไว้แล้วเติมด้านล่างจนถึงปาก
   ⇒ บอกขนาดตา + ให้สินค้าอยู่หน้าแก้มด้านล่าง แทนการห้ามอย่างเดียว
 - รูปสินค้ามีกล่อง+แท่งในรูปเดียว · โลโก้ผิดตั้งแต่บอร์ด ⇒ กฎทั้งบอร์ดและภาพเปิด
ใช้: python3 scripts/beauty-r8-eyeframe.py beauty-dev.json
"""
import json, sys
EYE_OLD = ('FRAMING: extreme macro of ONE EYE and BROW only, from the brow down to the cheekbone; the product at the lashes or brow. '
           'The nose tip, lips and mouth are OUT of frame (cut at the cheekbone); no full face; soft pastel blur.')
EYE_V1 = ('FRAMING: move much closer than the storyboard panel: one eye alone spans about two thirds of the frame width, at mid-height, its brow in the upper third. '
           'Below the eye there is only upper-cheek skin, and the product is held there, tilted, in front of the cheek. '
           'The bottom edge cuts above the nose tip: no nostril, lips or mouth; no full face; soft pastel blur.')
# รอบสอง: โมเดลไม่ซูมตามสั่ง (ตากว้าง ~46%) ปากยังโผล่เสี้ยวล่าง 2/2 ⇒ เลื่อนตาลงต่ำกว่ากลางภาพ ปากหลุดขอบล่างเอง
EYE_NEW = ('FRAMING: closer than the storyboard panel and tilted up: ONE eye sits in the LOWER half of the frame, its brow at mid-height, smooth forehead skin above. '
           'Only a narrow strip of upper cheek shows under the eye; the bottom edge cuts across that upper cheek, so no nostril, lips or mouth. '
           'The product is held upright beside the eye. No full face; soft pastel blur.')
LOCK_OLD = 'same colour, shape, label and lettering; never redraw it.'
LOCK_NEW = LOCK_OLD + ' If a photo also shows its box, copy lettering only from the item itself, never from the box; the photos win over the storyboard.'
# คำสั่งบอร์ดเกือบเต็มเพดาน 3900 ⇒ ย่อของเดิม (ความหมายเดิม) เพื่อให้กฎกล่องเข้าได้
B_SUBS = [
    ('- ห้ามวาดใหม่ ห้ามทำเป็นภาพวาด/การ์ตูน', '- รูปมีทั้งกล่องและตัวสินค้า: ลอกตัวอักษรจากตัวสินค้า ห้ามเอาจากกล่อง\n- ห้ามวาดใหม่ ห้ามทำเป็นภาพวาด/การ์ตูน'),
    ('ถือรูปที่แนบเป็นภาพถ่ายของจริง ไม่ใช่แค่แรงบันดาลใจ', 'ถือรูปที่แนบเป็นภาพถ่ายของจริง'),
    ('ถ้ามุมกล้องที่บทระบุเป็นมุมที่รูปที่แนบไม่มี ให้ใช้มุมที่ใกล้เคียงที่สุดจากรูปที่แนบ และห้ามเดารายละเอียดด้านที่มองไม่เห็น',
     'ถ้ารูปที่แนบไม่มีมุมที่บทระบุ ให้ใช้มุมใกล้เคียงที่สุดในรูป ห้ามเดาด้านที่มองไม่เห็น'),
]

def sub(o, old, new, n):
    cnt = 0
    def w(x):
        nonlocal cnt
        if isinstance(x, dict): return {k: w(v) for k, v in x.items()}
        if isinstance(x, list): return [w(v) for v in x]
        if isinstance(x, str) and old in x: cnt += x.count(old); return x.replace(old, new)
        return x
    r = w(o); assert cnt == n, (old[:50], cnt, n); return r

for p in sys.argv[1:]:
    assert 'public' not in p, 'r8 ยังไม่อนุญาตขึ้นตัวขาย'
    raw = open(p, encoding='utf-8').read(); c = json.loads(raw); ops = {o['id']: o for o in c['ops']}
    assert json.dumps(c, ensure_ascii=False) == raw.rstrip('\n'), 'รูปแบบไฟล์ไม่ตรง'
    if EYE_NEW in raw: print('ทำไปแล้ว'); continue
    f = ops['btFrame']
    if EYE_V1 in raw: f['prompt'] = sub(f['prompt'], EYE_V1, EYE_NEW, 1)
    else:
        f['prompt'] = sub(sub(f['prompt'], EYE_OLD, EYE_NEW, 1), LOCK_OLD, LOCK_NEW, 1)
        for b in ('btBoard', 'btBoard2', 'btBoard3'):
            for old, new in B_SUBS: ops[b]['prompt'] = sub(ops[b]['prompt'], old, new, 2)
    open(p, 'w', encoding='utf-8').write(json.dumps(c, ensure_ascii=False) + ('\n' if raw.endswith('\n') else ''))
    print(p, 'แก้แล้ว')

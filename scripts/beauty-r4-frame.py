#!/usr/bin/env python3
# beauty r4 (19 ธ.ค. 2569 · พี่หมี "อะไรที่คิดว่าดีแก้ได้เลยนะไม่ต้องรอทีม")
#   ปัญหา: โหมดโคลสอัพมาโคร หมวดแก้ม (เซรั่ม/ครีม · แป้ง/คุชชั่น) วิดีโอเห็นตาทุกครั้ง · หมวดตา ปากโผล่ขอบล่าง
#     แก้พรอมต์ 3 รอบ (r2/r2b/r2c) ไม่หาย ⇒ Omni 1.2 แบบ ingredients (refs) จัดกรอบเองไม่ฟัง
#   ทาง: เพิ่ม op ภาพ btFrame (NB · refs = บอร์ด + รูปสินค้า + หน้า) วาด "ภาพเปิด" ที่กรอบถูกแล้ว (แก้มไม่เห็นตา · ตาไม่เห็นปาก)
#     แล้ว btVideo/2/3 ใช้ภาพนั้นเป็น startFrame (frame-to-video) ⇒ สินค้าอยู่ในเฟรมแล้ว ไม่ต้องพึ่ง refs
#     (startFrame = engine ไม่ส่ง refs · execLeaf.ts:134 — รู้และตั้งใจ)
#   เฉพาะ svChar=โคลสอัพมาโคร + pCat แก้ม/ตา · ลิป/อัตโนมัติ/โหมดอื่น = เหมือนเดิมทุกไบต์ของ request
#   ต่อ UI: stages (หลัง btBoard) · auto.gens · gen-phase/chain บอร์ด · ปุ่ม "วาดบอร์ดนี้ใหม่" ของช่วงแรกวาดภาพเปิดใหม่ด้วย
#   รันซ้ำได้ · ใช้: python3 scripts/beauty-r4-frame.py [beauty-dev.json|beauty-public.json]
import json, os, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PATH = os.path.join(ROOT, sys.argv[1] if len(sys.argv) > 1 else 'beauty-dev.json')
d = json.load(open(PATH, encoding='utf-8'))
ops = d['ops']
ids = [o['id'] for o in ops]
if 'btFrame' in ids:
    print('ok', PATH, 'มี btFrame แล้ว ไม่แก้'); sys.exit(0)

MACRO = 'โคลสอัพมาโคร เจาะเฉพาะจุดบนใบหน้า'
CHEEK = ['serum or cream, focus on cheek skin', 'powder, cushion or foundation, focus on cheek skin']
EYE = 'eye, brow or mascara product, focus on eye and brow'
eq = lambda a, b: {'op': 'eq', 'a': a, 'b': b}
IS_CHEEK = {'op': 'or', 'list': [eq('{item.pCat}', c) for c in CHEEK]}
IS_EYE = eq('{item.pCat}', EYE)
USE = {'op': 'and', 'list': [eq('{values.svChar}', MACRO), {'op': 'or', 'list': [IS_CHEEK, IS_EYE]}]}

byid = {o['id']: o for o in ops}
cover = byid['btCover']
HEAD = ('One single photo, full-bleed 9:16, no text, no panels, no borders: the opening shot of the attached storyboard '
        '(Image 1, first panel) — same person, skin, light and colours.\n\n'
        'PRODUCT LOCK: the product is the exact real object in the attached product photos — same colour, shape, label and '
        'lettering; never redraw it.\n')
frame = {
    'id': 'btFrame', 'type': 'image', 'over': 'tasks', 'out': 'frame', 'aspectRatio': '9:16',
    'model': cover['model'],
    'when': 'values.svChar=' + MACRO,
    'where': ['slots.board!=', 'pCat~focus on', 'pCat!=lip product, focus on lips'],
    'prompt': {'op': 'concat', 'parts': [HEAD, {'op': 'block', 'sep': '', 'parts': [
        {'when': IS_CHEEK, 'value': 'FRAMING: extreme macro of ONE CHEEK only, side-on, from the nose tip down to the jawline; '
                                    'fingertips applying the product, product visible. The eyes and brows are OUT of frame '
                                    '(cut above the cheekbone); no full face; soft pastel blur.'},
        {'when': IS_EYE, 'value': 'FRAMING: extreme macro of ONE EYE and BROW only, from the brow down to the cheekbone; '
                                  'the product at the lashes or brow. The nose tip, lips and mouth are OUT of frame '
                                  '(cut at the cheekbone); no full face; soft pastel blur.'},
    ]}]},
    'refs': cover['refs'],
    'logRun': '[{item.productName} คลิป {item.clipIndex}] กำลังเตรียมภาพเปิด',
    'logDone': '[{item.productName} คลิป {item.clipIndex}] ภาพเปิดเสร็จแล้ว',
    'timeoutMs': 180000,
}
ops.insert(ids.index('btBoard') + 1, frame)
for vid in ('btVideo', 'btVideo2', 'btVideo3'):
    assert 'startFrame' not in byid[vid], vid
    byid[vid]['startFrame'] = {'op': 'cond', 'when': USE, 'then': '{item.slots.frame}', 'else': ''}

slots = d['collections']['tasks']['slots']
if 'frame' not in slots: slots.append('frame')

st = d['stages']
i = next(k for k, s in enumerate(st) if s.get('op') == 'btBoard')
st.insert(i + 1, {'op': 'btFrame'})

gens = d['auto']['productLoop']['gens']
gens.insert(gens.index('btBoard') + 1, 'btFrame')

d['lookups']['opNames']['btFrame'] = 'กำลังเตรียมภาพเปิด'
if 'opIcons' in d['lookups']: d['lookups']['opIcons']['btFrame'] = 'image'

cnt = {'list': 0, 'retry': 0}
def fix(x):
    if isinstance(x, dict):
        for k in ('chain', 'ops'):
            v = x.get(k)
            if isinstance(v, list) and 'btBoard' in v and 'btFrame' not in v and all(isinstance(s, str) for s in v):
                v.insert(v.index('btBoard') + 1, 'btFrame'); cnt['list'] += 1
                if x.get('el') == 'retry-button': cnt['retry'] += 1
        for v in x.values(): fix(v)
    elif isinstance(x, list):
        for v in x: fix(v)
fix({k: v for k, v in d.items() if k != 'ops'})

open(PATH, 'w', encoding='utf-8').write(json.dumps(d, ensure_ascii=False))
print('ok', PATH, 'chain/ops แก้', cnt)

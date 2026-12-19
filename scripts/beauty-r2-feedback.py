#!/usr/bin/env python3
# beauty r2: แก้ตาม feedback ทีมรอบ 2 (19 ธ.ค. 2569 · เช็กลิสต์ docs/room/2026-12-19-beauty-feedback-r2.md ห้อง easybear)
#   1. วิดีโอโหมดมาโครซูมออกเห็นทั้งหน้า → FRAMING ล็อกโซนตามหมวดสินค้า + กล้องมาโคร/มือ ห้ามซูมออก (ตารางกล้องแยก) + บทห้ามสั่งซูมออก
#   2. เสียงพากย์ท้ายคลิปโดนตัด → บทสั้นลง (ฉากละ 3-5 คำ) + vo5 สั้นสุด + วิดีโอให้พูดจบก่อน 9.5 วิ
#   3-4. ถอด "ผู้แสดงเป็นอะไร" (ล็อกเป็นคน) + "สัตว์เลี้ยงร่วมแสดง"
#   5. ลายเล็บเจลเพิ่ม + ช่องพิมพ์ลายเอง (svNailsTxt ชนะ svNails)
#   6. การนำเสนอสินค้า: ตัวเลือกแนวบิวตี้ (ค่ากลาง svPres1 + รายสินค้า pPres) + presGuide
#   7. หน้า 3 ตัวอย่างชื่อโปรเจกต์
# รันครั้งเดียว (เจอ svNailsTxt ในไฟล์ = ปฏิเสธ)
import json, os, sys, copy

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PATH = os.path.join(ROOT, sys.argv[1] if len(sys.argv) > 1 else 'beauty-dev.json')
raw = open(PATH, encoding='utf-8').read()
if 'svNailsTxt' in raw:
    sys.exit('รันไปแล้ว (เจอ svNailsTxt)')

MACRO = 'โคลสอัพมาโคร เจาะเฉพาะจุดบนใบหน้า'
HANDS = 'เห็นแต่มือ ไม่เห็นหน้า'
NOONE = 'ไม่มีคนในคลิป — โฟกัสสินค้าล้วน'
CAT_LIP = 'lip product, focus on lips'
CAT_SERUM = 'serum or cream, focus on cheek skin'
CAT_POWDER = 'powder, cushion or foundation, focus on cheek skin'
CAT_EYE = 'eye, brow or mascara product, focus on eye and brow'

def eq(a, b): return {'op': 'eq', 'a': a, 'b': b}
def neq(a, b): return {'op': 'not', 'a': eq(a, b)}
def AND(*xs): return {'op': 'and', 'list': list(xs)}
def OR(*xs): return {'op': 'or', 'list': list(xs)}
def block(*parts): return {'op': 'block', 'sep': '', 'parts': list(parts)}
def part(when, value): return {'when': when, 'value': value}
IS_MACRO = eq('{values.svChar}', MACRO)
IS_HANDS = eq('{values.svChar}', HANDS)

# ── 2. ความยาวบทพูด (ข้อความเดิมอยู่ใน lookups.lenVo + fallback ใน btPlan)
for a_, b_, n_ in [
    ('ฉากละ 5-7 คำไทย รวมทั้งคลิป 25-35 คำ — ให้พูดเต็ม 2 วินาทีของฉากนั้นพอดี ไม่เหลือช่องเงียบ',
     'ฉากละ 3-5 คำไทย รวมทั้งคลิป 18-24 คำ (แนวบิวตี้พูดช้านุ่ม บทยาวกว่านี้จะโดนตัดท้ายคลิป) · vo5 สั้นที่สุดไม่เกิน 4 คำ ต้องพูดจบก่อนหมดคลิป', 2),
    ('ฉากละ 5-7 คำไทย รวมทั้งคลิป 50-70 คำ — ให้พูดเต็ม 2 วินาทีของฉากนั้นพอดี ไม่เหลือช่องเงียบ',
     'ฉากละ 3-5 คำไทย รวมทั้งคลิป 36-48 คำ (แนวบิวตี้พูดช้านุ่ม บทยาวกว่านี้จะโดนตัด) · ประโยคท้ายสุดสั้นไม่เกิน 4 คำ ต้องพูดจบก่อนหมดคลิป', 1),
    ('ฉากละ 5-7 คำไทย รวมทั้งคลิป 75-105 คำ — ให้พูดเต็ม 2 วินาทีของฉากนั้นพอดี ไม่เหลือช่องเงียบ',
     'ฉากละ 3-5 คำไทย รวมทั้งคลิป 54-72 คำ (แนวบิวตี้พูดช้านุ่ม บทยาวกว่านี้จะโดนตัด) · ประโยคท้ายสุดสั้นไม่เกิน 4 คำ ต้องพูดจบก่อนหมดคลิป', 1),
]:
    assert raw.count(a_) == n_, a_[:40]
    raw = raw.replace(a_, b_)
PACE_OLD = '\nPACING: slow, smooth slow motion (serum drip, lipstick glide, puff pats, brow strokes); no cuts; product always in frame.'
PACE_NEW = '\nPACING: slow, smooth slow motion (serum drip, lipstick glide, puff pats, brow strokes); no cuts; product always in frame. Voice ends by 9.5 s.'
assert raw.count(json.dumps(PACE_OLD, ensure_ascii=False)[1:-1]) == 3
raw = raw.replace(json.dumps(PACE_OLD, ensure_ascii=False)[1:-1], json.dumps(PACE_NEW, ensure_ascii=False)[1:-1])

# ── 1c. บท: โหมดมาโครห้ามสั่งซูมออก
PL_OLD = '- มุมกล้อง: โคลสอัพมาโครทุกฉาก ห้ามเห็นทั้งหน้า ตัว หรือห้อง · '
PL_NEW = '- มุมกล้อง: โคลสอัพมาโครทุกฉาก อยู่จุดเดียวกันบนหน้าทั้ง 5 ฉาก (ลิป=ปาก · เซรั่ม/ครีม/แป้ง=แก้ม · ตา/คิ้ว=ตาและคิ้ว) ห้ามเห็นทั้งหน้า ตัว หรือห้อง · camN ห้ามใช้ ซูมออก/ซูมเอาท์/ถอยกล้อง/เผยทั้งหน้า · '
assert raw.count(PL_OLD) == 1
raw = raw.replace(PL_OLD, PL_NEW)
cfg = json.loads(raw)
ops = {o['id']: o for o in cfg['ops']}
L = cfg['lookups']
V = cfg['values']

# ── 1a. FRAMING มาโคร: ล็อกโซนตามหมวดสินค้า + ห้ามซูมออก
FR_OLD = '\nFRAMING: extreme macro of one facial area (lips, cheek or eye/brow) with fingertips and product filling the frame; no full face, body or room; soft pastel blur.'
LOCK = ' Stay this close: never zoom out or show the face.'
FR_MACRO = block(
    part(eq('{item.pCat}', CAT_LIP), '\nFRAMING: extreme macro of the LIPS only (nose to chin), fingertips and product; no eyes, face, body or room; pastel blur.' + LOCK),
    part(OR(eq('{item.pCat}', CAT_SERUM), eq('{item.pCat}', CAT_POWDER)), '\nFRAMING: extreme macro of ONE CHEEK only, fingertips and product; no eyes, lips, face, body or room; pastel blur.' + LOCK),
    part(eq('{item.pCat}', CAT_EYE), '\nFRAMING: extreme macro of ONE EYE and BROW only, fingertips and product; no lips, face, body or room; pastel blur.' + LOCK),
    part(AND(neq('{item.pCat}', CAT_LIP), neq('{item.pCat}', CAT_SERUM), neq('{item.pCat}', CAT_POWDER), neq('{item.pCat}', CAT_EYE)),
         '\nFRAMING: extreme macro of Beat 1\'s ONE facial area (lips, cheek or eye) all clip, fingertips and product; no full face, body or room; pastel blur.' + LOCK),
)
n_fr = 0
def fix_frame(n):
    global n_fr
    if isinstance(n, dict):
        if n.get('when') == IS_MACRO and n.get('value') == FR_OLD:
            n_fr += 1
            return {'when': IS_MACRO, 'value': copy.deepcopy(FR_MACRO)}
        return {k: fix_frame(v) for k, v in n.items()}
    if isinstance(n, list): return [fix_frame(v) for v in n]
    return n
for vid in ('btVideo', 'btVideo2', 'btVideo3'):
    ops[vid]['prompt'] = fix_frame(ops[vid]['prompt'])
assert n_fr == 3, n_fr

# ── 1b. กล้องรายจังหวะ: มาโคร/มือ ใช้ตารางที่ไม่ถอยกล้อง (โหมดเต็มหน้าใช้ตารางเดิม)
MACRO_TAB = [{'any': ['ซูมเข้า', 'ซูมอิน', 'zoom-in', 'zoom in', 'ดอลลี่อิน', 'push'], 'value': 'very slow push-in, staying at macro distance'}]
MACRO_FB = 'slow gentle drift at the same macro distance'
HANDS_TAB = [{'any': ['ซูมเข้า', 'ซูมอิน', 'zoom-in', 'zoom in', 'ดอลลี่อิน', 'push'], 'value': 'slow push-in on the hands and product'}]
HANDS_FB = 'slow gentle move staying on the hands and product'
n_cam = 0
def fix_cam(n):
    global n_cam
    if isinstance(n, dict):
        if n.get('op') == 'matchTable' and str(n.get('value', '')).startswith('{item.cam'):
            n_cam += 1
            v = n['value']
            # โหมดเต็มหน้า (ตารางเดิม): ซูมออกห้ามเผยฉาก/ครึ่งตัว
            n = copy.deepcopy(n)
            zo = [r for r in n['table'] if 'ซูมออก' in r['any']]
            assert len(zo) == 1 and zo[0]['value'] == 'slow zoom-out revealing the scene'
            zo[0]['any'] = zo[0]['any'] + ['ซูมเอาท์']
            zo[0]['value'] = 'slight pull-back, still face close-up'
            return block(
                part(IS_MACRO, {'op': 'matchTable', 'value': v, 'table': MACRO_TAB, 'fallback': MACRO_FB}),
                part(IS_HANDS, {'op': 'matchTable', 'value': v, 'table': HANDS_TAB, 'fallback': HANDS_FB}),
                part(AND(neq('{values.svChar}', MACRO), neq('{values.svChar}', HANDS)), n),
            )
        return {k: fix_cam(v) for k, v in n.items()}
    if isinstance(n, list): return [fix_cam(v) for v in n]
    return n
for vid in ('btVideo', 'btVideo2', 'btVideo3'):
    ops[vid]['prompt'] = fix_cam(ops[vid]['prompt'])
assert n_cam >= 15, n_cam

# ── 5. เล็บ: ช่องพิมพ์เองชนะตัวเลือก
V['svNailsTxt'] = ''
NAIL_TXT = {'op': 'concat', 'parts': ['nails: {values.svNailsTxt}; ']}
n_nail = n_any = 0
def fix_nails(n):
    global n_nail, n_any
    if isinstance(n, dict):
        if n.get('when') == neq('{values.svNails}', '') and n.get('value') == '{values.svNails}; ':
            n_nail += 1
            return {'when': OR(neq('{values.svNails}', ''), neq('{values.svNailsTxt}', '')),
                    'value': block(part(neq('{values.svNailsTxt}', ''), NAIL_TXT),
                                   part(eq('{values.svNailsTxt}', ''), '{values.svNails}; '))}
        if n.get('op') == 'or' and neq('{values.svNails}', '') in n.get('list', []) and neq('{values.svNailsTxt}', '') not in n['list']:
            n_any += 1
            n = dict(n); n['list'] = n['list'] + [neq('{values.svNailsTxt}', '')]
        return {k: fix_nails(v) for k, v in n.items()}
    if isinstance(n, list): return [fix_nails(v) for v in n]
    return n
cfg['ops'] = fix_nails(cfg['ops'])
assert n_nail > 0 and n_any > 0, (n_nail, n_any)

# ── UI
def opt(v, l, desc='', icon=''):
    o = {'value': v, 'label': l}
    if desc: o['desc'] = desc
    if icon: o['icon'] = icon
    return o
cc = cfg['phases'][0]['form'][0]['card'][0]['card'][2]['card'][1]['card']
# 3-4. ถอดผู้แสดงเป็นอะไร (ป้าย + ตัวเลือก + กล่องสัตว์) + สัตว์เลี้ยงร่วมแสดง
def drop(pred, why):
    hit = [i for i, x in enumerate(cc) if pred(x)]
    assert len(hit) == 1, (why, hit)
    del cc[hit[0]]
drop(lambda x: x.get('el') == 'text' and x.get('value') == 'ผู้แสดงเป็นอะไร', 'ป้ายผู้แสดง')
drop(lambda x: x.get('field') == 'svCast', 'svCast')
drop(lambda x: 'charAnimal' in json.dumps(x, ensure_ascii=False), 'กล่องสัตว์')
drop(lambda x: x.get('id') == 'mnPets', 'สัตว์เลี้ยงร่วมแสดง')
_ccs = json.dumps(cc, ensure_ascii=False)
assert '"field": "svCast"' not in _ccs and '"field": "svPets"' not in _ccs and '"field": "charAnimal"' not in _ccs   # เงื่อนไข when ที่อ้าง svCast="" (คน) เหลือได้
V['svCast'] = ''      # "" = คน
V['svPets'] = ''
V['charAnimal'] = ''

# 5. ลายเล็บ
nb = next(x for x in cc if 'svNails' in json.dumps(x, ensure_ascii=False))
gs = next(x for x in nb['card'] if x.get('field') == 'svNails')
gs['options'] = [
    opt('', 'สุ่ม', 'หมีเลือกให้', 'shuffle'),
    opt('nude gel nails', 'มินิมอล'),
    opt('soft pink gel nails', 'สีสุภาพ'),
    opt('gel nails with tiny bows', 'ลายโบว์'),
    opt('french tip gel nails with white tips', 'ปลายขาว'),
    opt('cat-eye magnetic gel nails with a shimmering glow', 'ลูกแก้ว'),
    opt('ombre gel nails', 'ออมเบร'),
    opt('pearl chrome gel nails', 'มุก'),
    opt('gel nails with tiny flower art', 'ดอกไม้'),
    opt('glitter gel nails', 'กากเพชร'),
    opt('marble gel nails', 'ลายหินอ่อน'),
    opt('classic red gel nails', 'แดงคลาสสิก'),
]
gs['cols'] = 3
nb['card'].append({'el': 'input', 'field': 'svNailsTxt', 'maxLength': 40, 'placeholder': 'หรือพิมพ์ลายเอง เช่น ลายสตรอว์เบอร์รี่',
                   'className': '!h-12 !px-4 !rounded-xl !text-[16px] @[640px]:!text-[15px]'})
nb['card'].append({'el': 'text', 'value': 'พิมพ์ลายเองแล้ว จะใช้ลายที่พิมพ์แทนตัวเลือกด้านบน', 'className': '!text-[13px] @[640px]:!text-[12.5px] opacity-60',
                   'when': neq('{values.svNailsTxt}', '')})

# 6. การนำเสนอสินค้า แนวบิวตี้
PRES = [
    ('ถือสินค้าคู่หน้า แล้วทาให้ดู', 'ถือคู่หน้า + ทาให้ดู', 'front_hand', 'ถือใกล้จุดที่ใช้ แล้วทาช้า ๆ',
     'วิธีทำ: ฉากแรกถือสินค้าโชว์ฉลากชัดใกล้จุดที่ใช้บนหน้า (ปาก/แก้ม/ตา ตามหมวด) แล้วฉากถัดไปทาให้ดูช้า ๆ ทีละขั้นจนเห็นผล · สินค้าอยู่ในเฟรมทุกฉาก'),
    ('โคลสอัพโชว์เนื้อครีม / สีลิป', 'โชว์เนื้อครีม / สีลิป', 'texture', 'เจาะเนื้อ สี ความฉ่ำ',
     'วิธีทำ: อย่างน้อยครึ่งหนึ่งของฉากเป็นมาโครเนื้อสินค้า (ครีมปาดบนนิ้ว · เนื้อลิปตอนหมุนแท่ง/ปาดเป็นเส้น · เซรั่มหยดไหลช้า) แสงเฉียงให้เห็นความฉ่ำ · ฉากที่เหลือทาบนผิวให้เห็นสีจริง'),
    ('ถือขวดคู่ผิวฉ่ำ', 'ถือขวดคู่ผิวฉ่ำ', 'water_drop', 'สินค้าข้างผิวโกลว์ หลังทา',
     'วิธีทำ: ทุกฉากถือสินค้าแนบข้างผิวที่ฉ่ำวาวหลังใช้ (แก้มหรือริมฝีปากตามหมวด) ให้สินค้ากับผลลัพธ์อยู่เฟรมเดียวกัน · แสงนุ่มให้ผิวสะท้อนวาว'),
    ('สวอตช์สีบนหลังมือ / ปลายนิ้ว', 'สวอตช์สีบนมือ', 'palette', 'ปาดสีให้เห็นเฉดจริง',
     'วิธีทำ: ปาดสินค้าเป็นเส้นหรือแต้มบนหลังมือ/ปลายนิ้วให้เห็นเฉดและเนื้อจริง ข้างตัวสินค้า แล้วตามด้วยทาบนจุดที่ใช้บนหน้า · สีต้องตรงกับสินค้า'),
    ('ก่อน-หลังทา', 'ก่อน-หลังทา', 'compare', 'เห็นความต่างชัด ๆ',
     'วิธีทำ: 2 ฉากแรกเป็นผิว/ริมฝีปากก่อนทา (ธรรมชาติ ไม่ดูป่วย) แล้วทาสินค้า · ฉากหลังเห็นผลหลังทาชัด (ฉ่ำ สีติด เนียน) คู่กับสินค้า · ห้ามอ้างผลรักษาหรือตัวเลข'),
    ('หยดเนื้อสินค้าสโลว์โม', 'หยดเนื้อสโลว์โม', 'slow_motion_video', 'หยด ไหล เยิ้ม ช้า ๆ',
     'วิธีทำ: ฉากเด่นเป็นสโลว์โมชันของเนื้อสินค้า (หยดเซรั่มไหล · กลอสเยิ้มจากแปรง · ครีมม้วนตัว) ใกล้จุดที่ใช้บนหน้า แล้วจบที่ผลบนผิวคู่สินค้า'),
    ('แกะกล่องเปิดใช้ครั้งแรก', 'แกะกล่องใช้ครั้งแรก', 'redeem', 'เปิดฝา หมุนแท่ง ใช้ครั้งแรก',
     'วิธีทำ: ช่วงแรกเปิดกล่อง/ฝา หมุนแท่งลิป หรือกดปั๊มครั้งแรกระยะใกล้ (กล่องเรียบ ไม่มีโลโก้แต่งเพิ่ม) · ช่วงหลังทาให้ดูครั้งแรกบนจุดที่ใช้'),
]
for v, _, _, _, g in PRES:
    L['presGuide'][v] = g
p_glob = [opt('', 'อัตโนมัติ — AI เลือกให้', 'หมีเลือกให้เข้ากับสินค้าแต่ละตัว', 'auto_fix_high')] + [opt(v, l, d, i) for v, l, i, d, _ in PRES]
p_prod = [opt('', 'ตามค่ากลาง', 'ใช้ค่าหน้าตั้งค่า', 'sync'), opt('auto', 'อัตโนมัติ — AI เลือกให้', 'หมีเลือกให้เข้ากับสินค้าแต่ละตัว', 'auto_fix_high')] + [opt(v, l, d, i) for v, l, i, d, _ in PRES]
n_pres = 0
def fix_pres(n):
    global n_pres
    if isinstance(n, dict):
        if n.get('field') == 'svPres1': n = dict(n); n['options'] = p_glob; n_pres += 1
        elif n.get('field') == 'pPres': n = dict(n); n['options'] = p_prod; n_pres += 1
        return {k: fix_pres(v) for k, v in n.items()}
    if isinstance(n, list): return [fix_pres(v) for v in n]
    return n
cfg['phases'] = fix_pres(cfg['phases'])
assert n_pres == 2, n_pres

# 7. ตัวอย่างชื่อโปรเจกต์
s = json.dumps(cfg, ensure_ascii=False)
assert s.count('เช่น สินค้าเข้าบ้าน ส.ค.') == 1
cfg = json.loads(s.replace('เช่น สินค้าเข้าบ้าน ส.ค.', 'เช่น ลิปทินท์ล็อตใหม่ ธ.ค.'))

json.dump(cfg, open(PATH, 'w', encoding='utf-8'), ensure_ascii=False)
print('ok', PATH, 'frame', n_fr, 'cam', n_cam, 'nails', n_nail, n_any, 'pres', n_pres)

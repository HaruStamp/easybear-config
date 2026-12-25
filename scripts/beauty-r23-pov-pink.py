#!/usr/bin/env python3
"""บิวตี้ r23 (25 ธ.ค. · พี่หมีสั่งแก้ก่อนขายจริง รอบ 1)
1) โหมด "เห็นแต่มือ": เป็นมุม POV (กล้อง = สายตาคนถือ มองลงที่มือบนโต๊ะ มือเข้าจากขอบล่าง หน้าอยู่หลังกล้อง)
   ต้นเหตุหน้าติด: โหมดนี้ยังได้คำสั่งเรื่องหน้า/แก้ม/ปาก/ตา จากกฎกลาง แนวนำเสนอ หมวดสินค้า และภาพปกไม่มีข้อห้ามเลย → แยกฉบับโหมดมือทุกจุด
2) สี: ปุ่มไล่สีฟ้าและพื้นอมฟ้า/กรมท่า → ชมพูตามสีหลักของแอป
โหมดโคลสอัพ เห็นเต็มหน้า ไม่มีคน: คำสั่งเหมือนเดิมทุกตัวอักษร · รันหลัง r22 · รันซ้ำได้
ใช้: python3 scripts/beauty-r23-pov-pink.py beauty-dev.json   (public ต้องใส่ --allow-public หลังหัวหน้าแผนกผ่าน)"""
import copy, json, re, sys
H = 'เห็นแต่มือ ไม่เห็นหน้า'
IS = {'op': 'eq', 'a': '{values.svChar}', 'b': H}
NOT = {'op': 'not', 'a': IS}
def sw(old, new):   # โหมดอื่นได้ของเดิม · โหมดมือได้ new
    return {'op': 'block', 'sep': '', 'parts': [{'when': copy.deepcopy(NOT), 'value': old}] + ([{'when': copy.deepcopy(IS), 'value': new}] if new else [])}

PLAN = ('กฎพรีเซนเตอร์ (สำคัญกว่าทุกกฎเรื่องมุมกล้องและจุดที่ทา): **มุม POV ทุกฉาก** — กล้องคือสายตาของคนที่กำลังใช้สินค้าเอง มองลงที่มือตัวเองเหนือโต๊ะพื้นพาสเทล หน้าจึงอยู่หลังกล้องเสมอ '
        '· แขนและมือเข้าจากขอบล่างของภาพเท่านั้น · ห้ามเห็นหน้า ศีรษะ ผม คอ ไหล่ ตัว กระจก หรือเงาสะท้อนคน ห้ามมีคนอื่นในภาพ ห้ามมุมมองจากด้านหน้าหรือข้างหลังคน (over-the-shoulder) '
        '· **มือของคนเดียว 2 มือ หน้าที่คงที่ทุกฉาก:** มือขวาถือสินค้าหรือหัวทาเสมอ · มือซ้ายคว่ำวางเหนือโต๊ะ หลังมือซ้ายคือผิวที่ทาเสมอ ไม่ว่าสินค้าชนิดไหน (ลิป = ปาดสวอตช์ · เซรั่ม/ครีม = หยดแล้วเกลี่ย · แป้ง/คุชชัน = แตะพัฟ · ตา/คิ้ว = ปาดเส้นสี) ห้ามทาหรือถือใกล้ปาก แก้ม ตา '
        '· ห้าม 2 มือช่วยกันจับสินค้า ห้ามสลับมือ · สินค้าที่มีหัวทาแยก: มือขวาถือหัวทา ตัวขวดหรือตลับตั้งบนโต๊ะ ห้ามมีมืออื่นถือ '
        '· s*en ทุกฉากขึ้นต้นด้วย First-person POV looking down, และระบุว่า right hand / left hand ทำอะไร · ห้ามใช้คำ woman, man, person, model, she, face, cheek, lips, eyes, mirror ใน s*en '
        '· s*th ห้ามเขียนถึงหน้า แก้ม ปาก ตา นางแบบ · บทพูดยังพูดถึงการใช้จริงของสินค้าได้ตามข้อมูลที่ผู้ใช้ให้')
BOARD = 'POV ทุกช่อง: กล้องคือสายตาคนถือ มองลงที่มือตัวเองบนโต๊ะพาสเทล แขนเข้าจากขอบล่าง · มือขวาถือสินค้า มือซ้ายคว่ำ ทาบนหลังมือซ้าย'   # สั้นเพราะบอร์ดจ่อเพดาน 3900 เกิน = ท้ายหาย
BEND = '\n\nย้ำ: POV เห็นแค่ 2 มือจากขอบล่าง · ห้ามมีหน้า ปาก แก้ม ตา ศีรษะ ไหล่ ตัวคน แม้เบลอ · บทว่าทาบนหน้า = วาดเป็นหลังมือซ้าย'
VID = ("FIRST-PERSON POV: the camera is the wearer's own eyes looking down at their own two hands over a pastel tabletop; forearms enter from the BOTTOM edge only. "
       'RIGHT hand holds the product or applicator; LEFT hand lies palm down, its back is the only skin the product touches. Exactly two hands all clip, correct fingers; a pack not held stands on the table. '
       'Never any face, lips, head, hair, body or mirror.')
VFR = 'FRAMING: hands and product fill the frame; soft pastel tabletop, no room.'
COVER = ("\nVIEW: first-person POV, the camera is the wearer's own eyes looking down over a pastel tabletop: one right hand holds the product, forearm entering from the BOTTOM edge; the left hand may rest palm down. "
         'At most two hands. Never any face, lips, eyes, head, hair, shoulders, body, mirror or reflection, even blurred or partial.')
CAT = {'lip product, focus on lips': 'ลิป', 'serum or cream, focus on cheek skin': 'เซรั่มหรือครีม',
       'powder, cushion or foundation, focus on cheek skin': 'แป้ง คุชชัน หรือรองพื้น', 'eye, brow or mascara product, focus on eye and brow': 'ผลิตภัณฑ์ตาหรือคิ้ว'}
GUIDE = {  # แนวนำเสนอที่เดิมสั่งให้เห็นหน้า → ฉบับหลังมือ
    'ถือสินค้าคู่หน้า แล้วทาให้ดู': 'วิธีทำ: ฉากแรกมือขวาถือสินค้าโชว์ฉลากชัดเหนือหลังมือซ้าย แล้วฉากถัดไปทาบนหลังมือช้า ๆ ทีละขั้นจนเห็นผล · สินค้าอยู่ในเฟรมทุกฉาก',
    'ถือขวดคู่ผิวฉ่ำ': 'วิธีทำ: ทุกฉากมือขวาถือสินค้าแนบข้างหลังมือซ้ายที่ฉ่ำวาวหลังใช้ ให้สินค้ากับผลลัพธ์อยู่เฟรมเดียวกัน · แสงนุ่มให้ผิวสะท้อนวาว',
    'สวอตช์สีบนหลังมือ / ปลายนิ้ว': 'วิธีทำ: มือขวาปาดสินค้าเป็นเส้นหรือแต้มบนหลังมือซ้ายให้เห็นเฉดและเนื้อจริง ข้างตัวสินค้า · ทุกฉากอยู่ที่หลังมือ · สีต้องตรงกับสินค้า',
    'ก่อน-หลังทา': 'วิธีทำ: 2 ฉากแรกเป็นหลังมือซ้ายก่อนทา (ผิวธรรมชาติ) แล้วทาสินค้า · ฉากหลังเห็นผลบนหลังมือชัด คู่กับสินค้า · ห้ามอ้างผลรักษาหรือตัวเลข',
    'หยดเนื้อสินค้าสโลว์โม': 'วิธีทำ: ฉากเด่นเป็นสโลว์โมชันของเนื้อสินค้า (หยดเซรั่มไหล · กลอสเยิ้มจากแปรง · ครีมม้วนตัว) เหนือหลังมือซ้าย แล้วจบที่ผลบนหลังมือคู่สินค้า',
    'บรรยากาศการใช้งานจริง': 'วิธีทำ: ใช้สินค้าบนหลังมือเหนือโต๊ะ มีของใช้ชิ้นเล็ก 1-2 ชิ้นเบลออยู่บนโต๊ะ แสงธรรมชาตินุ่ม · เห็นสินค้ากำลังถูกใช้งานอย่างน้อยครึ่งหนึ่งของฉาก'}
SYS = [('ครึ่งล่างของใบหน้า', '- โฟกัสใกล้ ๆ: มือและสินค้าจากมุมสายตาคนถือ (POV) · จุดที่ทาคือหลังมือซ้ายเสมอ · ไม่ถ่ายไวด์'),
       ('ผิวฉ่ำโกลว์ธรรมชาติ', '- ผิวมือดูสุขภาพดีเป็นธรรมชาติ ไม่เกลี่ยแก้ไขเกินจริง · เสียงพากย์เล่าแยก ไม่มีคนพูดในภาพ')]

LIGHT = {'--ev-bg': '#faf6f8', '--ev-surface': '#ffffff', '--ev-surface2': '#f6e9ef', '--ev-text': '#33202a', '--ev-dim': 'rgba(51,32,42,0.70)', '--ev-border': 'rgba(51,32,42,0.12)'}
DARK = {'--ev-bg': '#181014', '--ev-surface': 'rgba(255,170,200,0.06)', '--ev-surface2': 'rgba(255,170,200,0.14)', '--ev-text': '#fbf1f5', '--ev-dim': 'rgba(251,241,245,0.70)', '--ev-border': 'rgba(255,170,200,0.16)', '--ev-modal': '#251a20'}
COLORS = {'#3f8ef0': '#db4c86', '#2571dd': '#c03a70', '#17253a': '#33202a', '#1e3a8a': '#7a1f4a'}


def main(p):
    raw = open(p, encoding='utf-8').read(); c = json.loads(raw); nl = '\n' if raw.endswith('\n') else ''
    if 'FIRST-PERSON POV' in raw: print(p, 'ทำไปแล้ว'); return
    assert 'exactly two hands' in raw, 'ต้องรัน r22 ก่อน'
    assert json.dumps(c, ensure_ascii=False) == raw.rstrip('\n'), 'รูปแบบไฟล์ไม่ตรง'
    L, O, n = c['lookups'], {o['id']: o for o in c['ops']}, {}
    # --- บท
    for t, v in (('charPlan', PLAN), ('charBoard', BOARD), ('charBoardLook', BOARD), ('charVideoEN', VID), ('charVideoENLook', VID)):
        for k in L[t]:
            if k.startswith(H + '|'): L[t][k] = v; n[t] = n.get(t, 0) + 1
    bt = c['brain']['bt']
    for src, dst in (('sys', 'sysHand'), ('sysEN', 'sysHandEN')):
        s = bt[src]
        for key, new in SYS:
            ln = [x for x in s.split('\n') if key in x]; assert len(ln) == 1, (src, key, len(ln)); s = s.replace(ln[0], new)
        for a, b in (('ทาช้า ๆ ตรงจุดที่ใช้', 'ทาช้า ๆ บนหลังมือ'),): s = s.replace(a, b)
        bt[dst] = s
    P = O['btPlan']['systemInstruction']['parts']
    for q in P[2]['parts']:
        k = q['value'].strip('{}').split('.')[-1]; q['value'] = sw(q['value'], '{brain.bt.%s}' % {'sys': 'sysHand', 'sysEN': 'sysHandEN'}[k])
    for q in P[19]['parts']:   # แนวนำเสนอ
        for i, x in enumerate(q['value']['parts'] if isinstance(q['value'], dict) else []):
            if isinstance(x, dict) and x.get('table') == 'presGuide':
                nm = [j for j, y in enumerate(q['value']['parts']) if y == x['key']]; assert len(nm) == 1, nm   # ชื่อแนวในบรรทัดเดียวกัน
                q['value']['parts'][nm[0]] = sw(q['value']['parts'][nm[0]], {'op': 'lookup', 'table': 'presNameHand', 'key': copy.deepcopy(x['key']), 'fallback': copy.deepcopy(x['key'])})
                h = copy.deepcopy(x); h['table'] = 'presGuideHand'; q['value']['parts'][i] = sw(x, h); n['guide'] = n.get('guide', 0) + 1
    L['presGuideHand'] = {**L['presGuide'], **GUIDE}; assert set(GUIDE) <= set(L['presGuide'])
    L['presNameHand'] = {'ถือสินค้าคู่หน้า แล้วทาให้ดู': 'ถือสินค้า แล้วทาบนหลังมือให้ดู', 'ถือขวดคู่ผิวฉ่ำ': 'ถือขวดคู่หลังมือที่ฉ่ำวาว'}
    M = P[37]['parts']
    a = '(หยดเซรั่มไหลลงแก้มช้า ๆ · ปาดลิปช้า ๆ · แตะพัฟเบา ๆ · ปัดคิ้วช้า ๆ) · camN เป็นการเคลื่อนกล้องช้า เช่น "ดอลลี่อินช้าๆ" "แพนเนิบๆ" ห้ามคำว่า ตัด/สลับ/เร็ว'
    assert a in M[1] and M[3].startswith('- ลำดับแนะนำ') and M[4].startswith('- นางแบบไม่ขยับปาก') and M[9].startswith('- s*en')
    assert 'แนว Macro Beauty' in M[0]
    M[0] = sw(M[0], '\n\n— กฎโหมดเห็นแค่มือ มุม POV (สำคัญกว่ากฎทั่วไปหากขัดกัน) —\n')
    M[1] = sw(M[1], M[1].replace(a, '(หยดเซรั่มไหลลงหลังมือช้า ๆ · ปาดสวอตช์ช้า ๆ · แตะพัฟบนหลังมือเบา ๆ) · camN ทุกฉาก = มุมสายตาคนถือ กล้องนิ่ง ห้ามคำว่า ตัด/สลับ/เร็ว'))
    M[3] = sw(M[3], '- ลำดับแนะนำ: ฉาก 1 มือขวาถือสินค้าโชว์ฉลากเหนือโต๊ะ → ฉาก 2 โชว์เนื้อ/สีสินค้า → ฉาก 3 ทาช้า ๆ บนหลังมือซ้าย → ฉาก 4 ผลบนหลังมือชัด → ฉาก 5 สินค้าคู่หลังมือชวนซื้อ\n')
    M[4] = sw(M[4], '- ไม่มีคนพูดในภาพ (เสียงพากย์ทับ) · ห้ามเขียนว่า talking/speaking/says ใน s*en\n- สินค้าลิป: โชว์สีเป็นสวอตช์บนหลังมือซ้ายเท่านั้น ห้ามเห็นหรือเขียนถึงปากในภาพ · สวอตช์สีเต็ม ตรงเนื้อลิปในรูปสินค้า\n')
    M[5] = sw(M[5], '')   # จัดฟัน/รีเทนเนอร์ ไม่ใช้กับโหมดมือ
    q = [x for x in M[6]['parts'] if x['when'] == IS]; assert len(q) == 1
    q[0]['value'] = '- มุมกล้อง: POV มองลงที่มือตัวเอง มือกับสินค้าเต็มเฟรม กล้องนิ่งทุกฉาก · พื้นเป็นโต๊ะพาสเทลเบลอเท่านั้น ห้ามเขียนสถานที่ใน s*th/s*en\n'
    assert '{item.pCat}' in M[7]['parts'][0]['value'] and '"zone"' in M[7]['parts'][1]['value']
    M[7]['parts'][0]['value'] = sw(M[7]['parts'][0]['value'], {'op': 'concat', 'parts': ['- หมวดสินค้าที่ผู้ใช้เลือก: ', {'op': 'lookup', 'table': 'catHand', 'key': '{item.pCat}', 'fallback': 'บิวตี้'}, ' → ใช้เลือกท่าทาบนหลังมือเท่านั้น\n']})
    z = M[7]['parts'][1]['value']; tail = ' → ใช้จุดโฟกัสและท่าทาของ zone นั้นจุดเดียวทั้งคลิป'; assert tail in z
    M[7]['parts'][1]['value'] = sw(z, z.replace(tail, ' → zone ใช้บอกชนิดสินค้าเท่านั้น จุดที่ทาในภาพยังเป็นหลังมือซ้ายเสมอ'))
    L['catHand'] = CAT
    # --- บอร์ด
    for i in ('btBoard', 'btBoard2', 'btBoard3'):
        b = O[i]['prompt']['parts']
        for k, x in enumerate(b):
            s = json.dumps(x, ensure_ascii=False)
            if '\\nสินค้า: {item.pCat}' in s:
                for y in x['parts']:
                    for w in (y.get('parts') or []) if isinstance(y, dict) else []:
                        if isinstance(w, dict) and w.get('value') == '\nสินค้า: {item.pCat}':
                            w['value'] = sw(w['value'], {'op': 'concat', 'parts': ['\nสินค้า: ', {'op': 'lookup', 'table': 'catHand', 'key': '{item.pCat}', 'fallback': 'บิวตี้'}]}); n['cat'] = n.get('cat', 0) + 1
            if isinstance(x, dict) and 'พื้นหลังเบลอพาสเทล ไม่เห็นห้อง' in s and x['parts'][0]['parts'][0]['when'] == IS:
                x['parts'][0]['parts'][0]['value'] = ''; n['bg'] = n.get('bg', 0) + 1   # มีโต๊ะพาสเทลใน BOARD แล้ว
            if isinstance(x, dict) and 'ย้ำ: ทุกช่องห้ามมีหน้า' in s:
                x['parts'][0]['value'] = BEND; n['bend'] = n.get('bend', 0) + 1
    # --- วิดีโอ
    def walk(o):
        if isinstance(o, dict):
            if o.get('value') == 'static on the hands and product': o['value'] = 'static POV'; n['cam'] = n.get('cam', 0) + 1
            if o.get('fallback') == 'static on the hands and product': o['fallback'] = 'static POV'
            if isinstance(o.get('value'), str) and 'hands and product fill the frame' in o['value'] and o.get('when') == IS:
                o['value'] = '\n' * (len(o['value']) - len(o['value'].lstrip('\n'))) + VFR; n['frame'] = n.get('frame', 0) + 1
            for v in o.values(): walk(v)
        elif isinstance(o, list):
            for v in o: walk(v)
    for i in ('btVideo', 'btVideo2', 'btVideo3'):
        walk(O[i]['prompt']); f = O[i]['prompt']['parts'][0]['parts'][0]['value']['parts']
        if 'dewy glossy skin, ' in f[0]:
            f[0] = sw(f[0], f[0].replace('dewy glossy skin, ', '')); n['open'] = n.get('open', 0) + 1
    # --- ปก
    O['btCover']['prompt']['parts'].append({'op': 'block', 'sep': '', 'parts': [{'when': copy.deepcopy(IS), 'value': COVER}]})
    assert n == {'charPlan': 2, 'charBoard': 4, 'charBoardLook': 4, 'charVideoEN': 4, 'charVideoENLook': 4, 'guide': n.get('guide'), 'cat': 3, 'bend': 3, 'cam': 15, 'frame': 3, 'open': 3, 'bg': 3} and n['guide'], n
    # --- ชื่อปุ่ม: ให้ทีมและลูกค้ารู้ว่าโหมดนี้คือ POV
    def lab(o):
        if isinstance(o, dict):
            if o.get('value') == H and o.get('label') == 'เห็นแค่มือ':
                o['label'] = 'เห็นแค่มือ (POV)'; n['label'] = n.get('label', 0) + 1
                if 'desc' in o: o['desc'] = 'มุมสายตาคนถือ ทาบนหลังมือ ไม่เห็นหน้า'
            for v in o.values(): lab(v)
        elif isinstance(o, list):
            for v in o: lab(v)
    lab(c['phases']); assert n.get('label', 0) >= 1
    # --- บทเก่าค้าง: คิดบทตอนโคลสอัพ/เต็มหน้า แล้วสลับมาเห็นแค่มือ = ฉากเดิมยังสั่งโคลสอัพปาก (ทีมเจอกับลิป 25 ธ.ค.)
    FACE = [' lips ', ' lips,', ' lips.', ' lip ', ' lip,', ' mouth', ' cheek', ' face ', ' face,', ' face.', ' facial', ' eyelid', ' eyelash', ' lashes', ' eyebrow', ' brow ', ' brows', ' forehead', ' chin', ' jaw', ' nose']
    SAFE = {1: 'First-person POV, right hand holds the product above the back of the left hand', 2: 'First-person POV, right hand slowly tilts the product to show its detail',
            3: 'First-person POV, right hand slowly applies the product onto the back of the left hand', 4: 'First-person POV, right hand gently repeats it on the back of the left hand',
            0: 'First-person POV, right hand holds the product beside the back of the left hand'}
    def guard(o):
        if isinstance(o, dict): return {k: guard(v) for k, v in o.items()}
        if isinstance(o, list):
            out = []
            for v in o:
                m = re.fullmatch(r'(.*)\{item\.s(\d+)en\}(.*)', v, re.S) if isinstance(v, str) else None
                if not m: out.append(guard(v)); continue
                k = int(m[2]); f = '{item.s%den}' % k; n['guard'] = n.get('guard', 0) + 1
                bad = {'op': 'and', 'list': [{'op': 'eq', 'a': '{values.svChar}', 'b': H}, {'op': 'not', 'a': {'op': 'contains', 'a': f, 'b': 'POV'}},
{'op': 'or', 'list': [{'op': 'contains', 'a': {'op': 'concat', 'parts': [' ', f, ' ']}, 'b': w} for w in FACE]}]}
                out += [x for x in (m[1], {'op': 'block', 'sep': '', 'parts': [{'when': bad, 'value': SAFE[k % 5]}, {'when': {'op': 'not', 'a': bad}, 'value': f}]}, m[3]) if x != '']
            return out
        return o
    for o in (c.get('ops') or c['pipeline']):
        if o.get('id') in ('btVideo', 'btVideo2', 'btVideo3'): o['prompt'] = guard(o['prompt'])
    assert n.get('guard') == 15, n
    def warn(o):
        if isinstance(o, dict):
            for v in list(o.values()): warn(v)
        elif isinstance(o, list):
            for i, v in enumerate(o):
                if isinstance(v, dict) and v.get('el') == 'grid-select' and v.get('field') == 'svChar':
                    o.insert(i + 1, {'el': 'text', 'value': 'มีคลิปที่คิดบทไว้แล้ว — เปลี่ยนมุมแล้วต้องคิดบทใหม่ ไม่งั้นเสียงพากย์ยังเป็นบทเดิม', 'className': '!text-[14px] @[640px]:!text-[13px] !text-amber-600 leading-relaxed',
                                     'when': {'op': 'gt', 'a': {'op': 'count', 'from': 'tasks'}, 'b': 0}}); n['warn'] = 1; return
                warn(v)
    warn(c['phases']); assert n.get('warn') == 1
    # --- สี
    c['theme']['vars'].update(LIGHT); c['theme']['modes']['dark'].update(DARK)
    out = json.dumps(c, ensure_ascii=False)
    for a, b in COLORS.items(): n[a] = len(re.findall(a, out, re.I)); out = re.sub(a, b, out, flags=re.I)
    a = 'ring-[var(--ev-accent)]/15'   # Tailwind ผสมความใสกับ var ไม่ได้ ⇒ ได้วงแหวนสีฟ้าค่าเริ่มต้นของ Tailwind
    n['ring'] = out.count(a); assert n['ring'] == 3; out = out.replace(a, 'ring-[#d6457f]/20')
    json.loads(out); open(p, 'w', encoding='utf-8').write(out + nl); print(p, 'แก้แล้ว', n)


if __name__ == '__main__':
    ps = [a for a in sys.argv[1:] if not a.startswith('--')]
    for p in ps:
        if 'public' in p and '--allow-public' not in sys.argv: sys.exit('ตัวขายต้องใส่ --allow-public หลังหัวหน้าแผนกผ่าน')
        main(p)

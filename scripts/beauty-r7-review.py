#!/usr/bin/env python3
"""บิวตี้ r7: แก้ตามผลตรวจคนนอกห้อง 22 ธ.ค. 2569 (docs/room/2026-12-22-beauty-test.md ของห้อง easybear)
ต้นเหตุที่เห็นจากไฟล์จริง:
 - ติ่งใต้ฝาเซรั่ม + โลโก้หลุดขอบ = อยู่ใน "ภาพเปิด" (btFrame) ก่อนทำวิดีโอแล้ว
 - ไม่เห็นเนื้อเซรั่ม = คลิปที่มีภาพเปิดไม่ได้รับบอร์ด (engine ไม่ส่ง refs เมื่อมี startFrame) และภาพเปิดไม่มีเนื้อ
 - ลิปมีสีตั้งแต่ต้น = บอร์ดฉาก 1 ปากเปล่าแล้ว แต่ FRAMING สั่ง "exact product shade, opaque" ทั้งคลิป (ช่วง 2-3 ของคลิปยาวยังสั่งสีเต็มเหมือนเดิม)
ใช้: python3 scripts/beauty-r7-review.py beauty-dev.json
"""
import copy, json, sys
MAC = 'โคลสอัพมาโคร เจาะเฉพาะจุดบนใบหน้า'
LIP, SKIN = 'lip product, focus on lips', 'serum or cream, focus on cheek skin'
BASE, EYE = 'powder, cushion or foundation, focus on cheek skin', 'eye, brow or mascara product, focus on eye and brow'
eq = lambda v: {'op': 'eq', 'a': '{item.pCat}', 'b': v}

V_LIP1 = ('\nFRAMING: extreme macro of the LIPS only (upper lip to chin); no nose, eyes or face; pastel blur. Lips start BARE; colour appears only where the bullet '
          'glides, then exact shade, opaque; clean lip edge, no smudge on skin. Whole lipstick stays in frame by the lips to the end.')
V_CHEEK = '\nFRAMING: extreme macro of ONE CHEEK only (nose tip to chin, side-on) to the very end; no eyes, brows or face; pastel blur. Never zoom out. '
V_SKIN = V_CHEEK + "The product's glossy texture is clearly seen on the cheek, then smoothed in. Whole product and logo stay in frame; closed cap, no drip."
V_BASE = V_CHEEK + 'The applicator pats the cheek; a hand always holds the product, never floating. Whole product stays in frame.'
V_EYE = ('\nFRAMING: extreme macro of ONE EYE and BROW only (brow to cheekbone), fingertips and product; no lips, face or room; pastel blur. Never zoom out. '
         'Formula only on applicator, lashes, lid or brow; skin under the eye stays clean.')
PACE_OLD = 'slow motion (serum drip, lipstick glide, puff pats, brow strokes); no cuts'
PACE_NEW = 'slow, gentle application; no cuts'

F_IN = ' The whole product sits inside the frame with clear space on every side, held by a hand, front label and logo fully visible.'
F_CHEEK_OLD_HEAD = 'FRAMING: extreme macro of ONE CHEEK only, side-on, from the nose tip down to the jawline; '
F_CHEEK_TAIL = ' The eyes and brows are OUT of frame (cut above the cheekbone); no full face; soft pastel blur.'
F_SKIN = (F_CHEEK_OLD_HEAD + "a small fresh glossy dab of the product's own texture is clearly visible on the cheek." + F_IN +
          ' The cap is closed and clean: nothing sticks out of it, hangs or drips.' + F_CHEEK_TAIL)
F_BASE = F_CHEEK_OLD_HEAD + 'the applicator touches the cheek.' + F_IN + ' Nothing floats.' + F_CHEEK_TAIL
F_EYE_ADD = ' Formula only on the applicator, lashes, lid or brow; the skin under the eye is clean.' + F_IN

B_ADD = {LIP: ' · ช่อง 1 ปากเปล่าไม่มีสี · ขอบปากคม ไม่เลอะ', BASE: ' · มีมือถือสินค้าทุกช่อง ห้ามลอย', EYE: ' · เนื้อสินค้าห้ามอยู่ใต้ตา'}
B_CHEEK = '\nกรอบทุกช่อง รวมฉากสุดท้าย: แก้มข้างเดียว ปลายจมูกถึงกราม ห้ามเห็นตาและคิ้ว (ตัดเหนือโหนกแก้ม)'

P_CHEEK_OLD = 'แก้ม = แตะ ตบ หรือเกลี่ยเนื้อสินค้าบนแก้ม · ตา/คิ้ว = ปัดมาสคาร่าบนขนตาหรือเขียนคิ้ว)'
P_CHEEK_NEW = ('เซรั่ม/ครีม = ฉาก 2 เห็นเนื้อสินค้าเป็นหยดหรือปื้นเงาชัดบนแก้ม s2en ต้องเขียน clearly visible glossy texture on the cheek · ฉาก 3 เกลี่ยเนื้อนั้นช้า ๆ ยังเห็นเนื้อ · ฉาก 4 ซึมจนผิวฉ่ำ · '
               'แป้ง/คุชชัน/รองพื้น = พัฟหรือหัวแต่งแตะแก้ม มืออีกข้างถือตลับหรือขวดตลอด ห้ามเขียนให้สินค้าลอยหรือวางเอง · '
               'ตา/คิ้ว = ปัดบนขนตา ทาเปลือกตา หรือเขียนคิ้ว เนื้อสินค้าอยู่บนแปรงและจุดที่ทาเท่านั้น ห้ามแตะหรือป้ายใต้ตา ผลเปลี่ยนแบบสมจริง)')
P_END_OLD = ' · ฉาก 1 และ 5 ถือสินค้าชิดจุดนั้น\n'
P_END_NEW = (' · ฉาก 1 และ 5 มือถือสินค้าทั้งชิ้นอยู่ในกรอบ เห็นฉลากครบ ชิดจุดนั้น · สินค้าที่มีฝา ฝาปิดสนิท ห้ามเขียนว่าหยดหรือไหลออกจากสินค้า\n'
             '- คำเคลม: ห้ามบอกระยะเวลาของผล (ทั้งวัน ตลอดวัน กี่ชั่วโมง) ถ้าผู้ใช้ไม่ได้ให้มา · กันแดด ห้ามชวนเข้าใจว่าตากแดดได้เต็มที่ เช่น ท้าแดด ลุยแดด\n')

def patch(path):
    raw = open(path, encoding='utf-8').read(); c = json.loads(raw); ops = {o['id']: o for o in c['ops']}
    assert json.dumps(c, ensure_ascii=False) == raw.rstrip('\n'), 'รูปแบบไฟล์ไม่ตรง'
    if PACE_OLD not in raw: print('ทำไปแล้ว'); return
    def sub(o, old, new, n):       # แทนข้อความในสตริงใบ แล้วนับให้ตรง
        cnt = 0
        def w(x):
            nonlocal cnt
            if isinstance(x, dict): return {k: w(v) for k, v in x.items()}
            if isinstance(x, list): return [w(v) for v in x]
            if isinstance(x, str) and old in x: cnt += x.count(old); return x.replace(old, new)
            return x
        r = w(o); assert cnt == n, (old[:50], cnt, n); return r
    for vid in ('btVideo', 'btVideo2', 'btVideo3'):
        pr = ops[vid]['prompt'] = sub(ops[vid]['prompt'], PACE_OLD, PACE_NEW, 1)
        ps = pr['parts'][4]['parts'][0]['parts'][0]['value']['parts']; assert len(ps) == 4
        assert ps[0]['when'] == eq(LIP) and ps[2]['when'] == eq(EYE) and ps[1]['when']['list'] == [eq(SKIN), eq(BASE)]
        if vid == 'btVideo': ps[0]['value'] = V_LIP1
        ps[2]['value'] = V_EYE
        ps[1:2] = [{'when': eq(SKIN), 'value': V_SKIN}, {'when': eq(BASE), 'value': V_BASE}]
    fp = ops['btFrame']['prompt']['parts'][1]['parts']; assert len(fp) == 2 and fp[0]['when']['list'] == [eq(SKIN), eq(BASE)]
    fp[1]['value'] += F_EYE_ADD
    fp[0:1] = [{'when': eq(SKIN), 'value': F_SKIN}, {'when': eq(BASE), 'value': F_BASE}]
    for bid in ('btBoard', 'btBoard2', 'btBoard3'):
        z = [p for p in ops[bid]['prompt']['parts'][7]['parts'] if p.get('_r4c')]; assert len(z) == 1
        ps = z[0]['parts']; assert len(ps) == 3 and ps[1]['value'] == B_CHEEK
        if bid == 'btBoard': ps[0]['value'] += B_ADD[LIP]
        ps[2]['value'] += B_ADD[EYE]
        b = copy.deepcopy(ps[1]); b['when']['list'][1]['list'] = [eq(BASE)]; b['value'] += B_ADD[BASE]
        ps[1]['when']['list'][1]['list'] = [eq(SKIN)]; ps.insert(2, b)
    s = ops['btPlan']['systemInstruction']
    s = sub(s, P_CHEEK_OLD, P_CHEEK_NEW, 1)
    # แก้เฉพาะบรรทัดโหมดมาโคร
    m = next(p for p in s['parts'][37]['parts'][5]['parts'] if isinstance(p.get('value'), str) and P_CHEEK_NEW in p['value'])
    assert m['value'].endswith(P_END_OLD); m['value'] = m['value'][:-len(P_END_OLD)] + P_END_NEW
    ops['btPlan']['systemInstruction'] = s
    open(path, 'w', encoding='utf-8').write(json.dumps(c, ensure_ascii=False) + ('\n' if raw.endswith('\n') else ''))
    print(path, 'แก้แล้ว')

for p in sys.argv[1:]:
    assert 'public' not in p, 'r7 ยังไม่อนุญาตขึ้นตัวขาย'
    patch(p)

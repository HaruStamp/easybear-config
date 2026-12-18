#!/usr/bin/env python3
# beauty-dev r1: ปรับเป็นแนว Macro Beauty ตาม feedback ทีมรอบ 1 (18 ธ.ค. 2569 · เช็กลิสต์ docs/room/2026-12-18-beauty-feedback-r1.md ห้อง easybear)
#   1. สินค้า: หมวดบิวตี้ (pCat) · สี/เนื้อสัมผัส (pTex) · ขนาด (pSize) → products.fields + tasks.fields + spawn {parent.fields.X}
#   2.1 ฉาก: หัวข้อฉากโชว์เฉพาะโหมด "เห็นเต็มหน้า" · พรอมต์โหมดอื่นอ่าน svVibe เป็น "" (ไม่ส่งฉากที่ผู้ใช้เลือก/รูปห้อง) + ล็อกพื้นหลังเบลอ
#   2.2 ตัวละคร: เหลือ 3 โหมด (มาโคร=ค่าเริ่ม · มือ · เต็มหน้า) · ลุค: หน้า/ผิว(Glass Skin)/ทรงผม/สีผม/ฟัน/แหวน/เล็บ
#   3. Slow & Smooth เทคเดียว · นางแบบไม่ขยับปากพูด (VO ทับ)
# รันครั้งเดียว (ไม่ idempotent — เจอค่าโหมดมาโครในไฟล์แล้ว = ปฏิเสธ)
import json, os, sys, copy

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PATH = os.path.join(ROOT, sys.argv[1] if len(sys.argv) > 1 else 'beauty-dev.json')
raw = open(PATH, encoding='utf-8').read()

FACE_OLD = 'มีพรีเซนเตอร์ไทย 1 คนในคลิป'
FACE = 'เห็นเต็มหน้า 1 คน'
MACRO = 'โคลสอัพมาโคร เจาะเฉพาะจุดบนใบหน้า'
HANDS = 'เห็นแต่มือ ไม่เห็นหน้า'
NOONE = 'ไม่มีคนในคลิป — โฟกัสสินค้าล้วน'
SRC_AI = 'AI เลือกนาย/นางแบบให้เหมาะกับสินค้า'
SRC_IMG = 'ใช้รูปใบหน้าที่แนบ — ล็อกหน้าเป็นคนเดิมทุกช็อต'
if MACRO in raw:
    sys.exit('รันไปแล้ว (เจอโหมดมาโครในไฟล์)')
assert raw.count(FACE_OLD) > 20
raw = raw.replace(FACE_OLD, FACE)
# ฉากที่ผู้ใช้กำหนด/ฉากชีวิตจริง (เหลือเฉพาะโหมดเต็มหน้า) เดิมสั่ง "ตัดช็อต" → เทคเดียว (Slow & Smooth)
assert raw.count('5 clean-cut shots below') == 6
raw = raw.replace('5 clean-cut shots below', '5 beats of one slow continuous take below')
# ตารางหมวดทั่วไป (มรดกมินิมอล) แถวสกินแคร์ชี้ไปหน้ากระจก/ห้องน้ำ → จุดที่ทา
_sk_old = '- สกินแคร์/เครื่องสำอาง: เนื้อครีมหรือเซรั่มตอนทาลงผิว · ทาหน้ากระจกหรือในห้องน้ำแสงธรรมชาติ · ใช้ตอนเช้าก่อนออกจากบ้านและพกพาระหว่างวัน'
assert raw.count(_sk_old) == 2   # sys + sysEN
raw = raw.replace(_sk_old, '- สกินแคร์/เครื่องสำอาง: เนื้อ/สีสินค้าบนนิ้วหรือผิว · ทาช้า ๆ ตรงจุดที่ใช้ · ผลลัพธ์ผิวฉ่ำหรือสีติดชัดคู่สินค้า')
# บีบข้อความเดิม (ความหมายเดิม) ให้มีที่ว่างใต้เพดาน 3900 สำหรับ FRAMING/LOOK/สินค้า
for a_, b_, n_ in [
    ('- ห้ามวาดใหม่ ห้ามตีความใหม่ ห้ามทำให้เป็นภาพวาดหรือการ์ตูน ห้ามเพิ่มหรือลบรายละเอียดใดของตัวสินค้า',
     '- ห้ามวาดใหม่ ห้ามทำเป็นภาพวาด/การ์ตูน ห้ามเพิ่มหรือลบรายละเอียดสินค้า', 6),
    ('- สไตล์บิวตี้ผิวฉ่ำโทนพาสเทลนุ่มใช้กับ ฉาก พื้นหลัง แสง และเลย์เอาต์ของแผง เท่านั้น ห้ามใช้กับตัวสินค้า — ตัวสินค้าคงสีและวัสดุจริงตามรูปที่แนบเสมอ',
     '- สไตล์ภาพใช้กับฉาก พื้นหลัง แสง เลย์เอาต์ เท่านั้น — สินค้าคงสีและวัสดุจริงตามรูป', 6),
    ('continue exactly where the previous 10 seconds ended (same take, story, product, set, light, palette, person). Do NOT re-introduce the product, restart the story or add an ending before the final scenes.',
     'continue exactly where the previous 10 s ended (same take, product, set, light, person); never re-introduce, restart or end early.', 2),
]:
    assert raw.count(a_) == n_, a_[:40]
    raw = raw.replace(a_, b_)
# ย่อกฎตัวอักษรบนจอในพรอมต์วิดีโอ (~170 ตัว) เผื่อที่ให้ FRAMING/LOOK/PACING ใต้เพดาน 3900
for lang in ('Thai', 'English'):
    a_ = ('; same font, size, colour, outline, position in all scenes; one line, max 5 ' + lang + ' words, never covering the product, crisp, '
          'copied exactly from the quote. The ONLY text allowed anywhere in the video is each scene\'s quoted ' + lang + ' overlay (plus text printed on the product), '
          'only in its own scene, then gone; never two at once. Camera directions, scene labels and timings are instructions — never draw them.')
    b_ = ('; same style in all scenes; one line, max 5 ' + lang + ' words, never over the product, copied exactly from the quote. '
          'Only each scene\'s quoted overlay (and the product\'s own print) may appear, one at a time. Never draw directions, labels or timings.')
    assert raw.count(a_) == 6, lang
    raw = raw.replace(a_, b_)
cfg = json.loads(raw)

def eq(a, b): return {'op': 'eq', 'a': a, 'b': b}
def neq(a, b): return {'op': 'not', 'a': eq(a, b)}
def AND(*xs): return {'op': 'and', 'list': list(xs)}
def OR(*xs): return {'op': 'or', 'list': list(xs)}
def block(*parts): return {'op': 'block', 'sep': '', 'parts': list(parts)}
def part(when, value): return {'when': when, 'value': value}
IS_FACE = eq('{values.svChar}', FACE)
IS_MACRO = eq('{values.svChar}', MACRO)
IS_HANDS = eq('{values.svChar}', HANDS)

# ── A. โหมดมาโครนับเป็น "มีคนเห็นหน้า" ทุกที่ที่เคยเช็กโหมดพรีเซนเตอร์ (รูปหน้าแนบ · ตัวละครสัตว์ · ฟอร์ม)
n_eq = 0
def gen_face(n):
    global n_eq
    if isinstance(n, dict):
        if n.get('op') == 'eq' and n.get('a') == '{values.svChar}' and n.get('b') == FACE and len(n) == 3:
            n_eq += 1
            return OR(eq('{values.svChar}', FACE), eq('{values.svChar}', MACRO))
        return {k: gen_face(v) for k, v in n.items()}
    if isinstance(n, list): return [gen_face(v) for v in n]
    return n
cfg['ops'] = gen_face(cfg['ops'])
cfg['phases'] = gen_face(cfg['phases'])

# ── B. ฉาก: นอกโหมดเต็มหน้า พรอมต์อ่าน svVibe = "" (ไม่ใช้ฉากที่เลือก/รูปห้อง/ข้อความฉาก)
VIBE_GATED = block(part(IS_FACE, '{values.svVibe}'))
n_vibe = 0
def gate_vibe(n):
    global n_vibe
    if isinstance(n, dict):
        out = {}
        for k, v in n.items():
            if k == 'a' and v == '{values.svVibe}':
                n_vibe += 1; out[k] = copy.deepcopy(VIBE_GATED)
            else:
                out[k] = gate_vibe(v)
        return out
    if isinstance(n, list): return [gate_vibe(v) for v in n]
    return n
cfg['ops'] = gate_vibe(cfg['ops'])
assert '{values.svVibe}' not in json.dumps([o.get('prompt') for o in cfg['ops']], ensure_ascii=False).replace(json.dumps(VIBE_GATED, ensure_ascii=False), '')

# ── C. ค่าใหม่
V = cfg['values']
V['svChar'] = MACRO
for k in ('svFace', 'svSkin', 'svHair', 'svHairCol', 'svTeeth', 'svRing', 'svNails'):
    V[k] = ''

# ── D. lookup ตัวละคร (ข้อความใหม่ของเต็มหน้า + เพิ่มมาโคร)
L = cfg['lookups']
PLAN_FACE_AI = ('กฎนางแบบ (เห็นเต็มหน้า): นาย/นางแบบ 1 คน เห็นใบหน้าเต็ม (หน้าผากถึงคาง อย่างมากถึงไหล่) ห้ามครึ่งตัว ห้ามเต็มตัว — '
                'ถือ/ทาสินค้าช้า ๆ ใกล้หน้า สินค้ายังเด่นทุกฉาก · ปากไม่ขยับพูด (เสียงพากย์ทับ) · คนเดิม ทรงผมเดิม เสื้อเดิมทุกฉาก (ระบุสีเสื้อสั้น ๆ คำเดิมใน s*en)')
PLAN_FACE_IMG = ('กฎนางแบบ (เห็นเต็มหน้า): ใช้คนจากรูปใบหน้าที่แนบเป็นคนเดิมทุกฉากทุกคลิป ห้ามเปลี่ยนคน · เห็นใบหน้าเต็ม (อย่างมากถึงไหล่) ห้ามครึ่งตัว/เต็มตัว — '
                 'ถือ/ทาสินค้าช้า ๆ ใกล้หน้า สินค้ายังเด่นทุกฉาก · ปากไม่ขยับพูด · เสื้อเดิมทุกฉาก (ระบุสีเสื้อสั้น ๆ คำเดิมใน s*en)')
PLAN_MACRO = ('กฎนางแบบ (โคลสอัพมาโคร · โหมดหลัก): เห็นเฉพาะจุดบนใบหน้าที่ตรงกับสินค้า (ลิป/กลอส = ริมฝีปาก · เซรั่ม/ครีม/แป้ง/คุชชัน = แก้มและผิว · ตา/คิ้ว/มาสคาร่า = ตาและคิ้ว) '
              'เต็มเฟรมคู่กับสินค้าและนิ้วมือ ห้ามเห็นทั้งหน้า ห้ามเห็นตัวหรือห้อง พื้นหลังที่เหลือเป็นเบลอพาสเทล — '
              's*en ทุกฉากขึ้นต้นด้วย "Extreme macro close-up of ..." · ปากไม่ขยับพูด (เสียงพากย์ทับ)')
PLAN_MACRO_IMG = PLAN_MACRO + ' · ผิว ริมฝีปาก ตา ให้ตรงกับคนในรูปใบหน้าที่แนบ'
BOARD_FACE_AI = 'นางแบบ 1 คน เห็นใบหน้าเต็ม (ไม่เกินไหล่) คนเดิม ผมเดิม เสื้อเดิมทุกช่อง ปากไม่พูด สินค้าเด่นกว่าคน'
BOARD_MACRO = 'โคลสอัพมาโครจุดเดียวบนหน้า (ปาก/แก้ม/ตา) เต็มช่องกับสินค้าและนิ้ว ไม่เห็นทั้งหน้า ตัว หรือห้อง พื้นหลังเบลอ ปากไม่พูด'
BOARD_MACRO_IMG = BOARD_MACRO + ' · ผิว/ริมฝีปาก/ตาตรงกับคนในรูปใบหน้าที่แนบ'
VID_FACE_AI = 'MAIN CHARACTER: one calm model; same person, hair and top in every scene; product stays the focus.'
VID_MACRO = ''   # มาโคร: FRAMING + LOOK พอแล้ว ประหยัดเพดาน
VID_MACRO_IMG = ('CHARACTER CONSISTENCY: the skin, lips and eyes of the person in the attached face image, seen only in macro close-up; '
                 'never another person. Product stays the focus.')
n_lk = 0
for t in ('charPlan', 'charBoard', 'charVideoEN', 'charBoardLook', 'charVideoENLook'):
    tab = L[t]
    for k in list(tab.keys()):
        if not k.startswith(FACE + '|'): continue
        src = k.split('|')[1]
        if src == SRC_AI:
            if t == 'charPlan': tab[k] = PLAN_FACE_AI
            elif t.startswith('charBoard'): tab[k] = BOARD_FACE_AI
            else: tab[k] = VID_FACE_AI
        elif t == 'charPlan':
            tab[k] = PLAN_FACE_IMG
        mk = MACRO + k[len(FACE):]
        if t == 'charPlan': tab[mk] = PLAN_MACRO if src == SRC_AI else PLAN_MACRO_IMG
        elif t.startswith('charBoard'): tab[mk] = BOARD_MACRO if src == SRC_AI else BOARD_MACRO_IMG
        else: tab[mk] = VID_MACRO if src == SRC_AI else VID_MACRO_IMG
        n_lk += 1
    # เผื่อเซฟเก่า (ค่าเดิมก่อนเปลี่ยนชื่อ) — ชี้ไปข้อความเต็มหน้า
    for k in list(tab.keys()):
        if k.startswith(FACE + '|'): tab[FACE_OLD + k[len(FACE):]] = tab[k]

# ── E. ข้อความลุค (อังกฤษ · ใส่ทั้งบท บอร์ด วิดีโอ)
def look_parts(hands_only=False):
    # คืน list ของ part — แต่ละช่องที่ผู้ใช้เลือกเท่านั้น
    fields = ['svSkin', 'svRing', 'svNails'] if hands_only else ['svFace', 'svSkin', 'svHair', 'svHairCol', 'svTeeth', 'svRing', 'svNails']
    return [part(neq('{values.' + f + '}', ''), '{values.' + f + '}; ') for f in fields]
ANY_LOOK = OR(*[neq('{values.' + f + '}', '') for f in ('svFace', 'svSkin', 'svHair', 'svHairCol', 'svTeeth', 'svRing', 'svNails')])
LOOK_EN = block(
    part(AND(neq('{values.svChar}', HANDS), neq('{values.svChar}', NOONE), ANY_LOOK), {'op': 'concat', 'parts': ['\nLOOK: ', block(*look_parts())]}),
    part(AND(IS_HANDS, ANY_LOOK), {'op': 'concat', 'parts': ['\nLOOK: ', block(*look_parts(True))]}),
)
FRAME_EN = block(
    part(IS_MACRO, '\nFRAMING: extreme macro of one facial area (lips, cheek or eye/brow) with fingertips and product filling the frame; no full face, body or room; soft pastel blur.'),
    part(IS_FACE, '\nFRAMING: full-face beauty close-up (at most to the shoulders); never waist-up or full body.'),
    part(IS_HANDS, '\nFRAMING: hands and product fill the frame; soft pastel blur background, no room.'),
)
MOUTH_EN = block(part(OR(IS_MACRO, IS_FACE), ' No talking/lip-sync; lips relaxed or softly smiling; voice-over only.'))
PACE_EN = '\nPACING: slow, smooth slow motion (serum drip, lipstick glide, puff pats, brow strokes); no cuts; product always in frame.'
PROD_EN = block(
    # หมวด (pCat) ไม่ส่งวิดีโอ — บทเขียนจุดโฟกัสตามหมวดลง s*en แล้ว (ประหยัดเพดาน) · สี/ขนาดส่งตรงกันสีเพี้ยน/ขวดผิดสัดส่วน
    part(neq('{item.pTex}', ''), '\nPRODUCT shade/texture: {item.pTex}.'),
    part(neq('{item.pSize}', ''), {'op': 'concat', 'parts': [block(part(eq('{item.pTex}', ''), '\nPRODUCT')), ' size: {item.pSize}.']}),
)
BEAUTY_VIDEO = {'op': 'concat', 'parts': [FRAME_EN, MOUTH_EN, LOOK_EN, PACE_EN, PROD_EN]}

BOARD_TH = {'op': 'concat', 'parts': [
    block(
        # มาโคร/เต็มหน้า: ข้อความ charBoard ครอบมุมภาพแล้ว (ประหยัดเพดาน) · มือ: เติมพื้นหลังเบลอ
        part(IS_HANDS, '\nพื้นหลังเบลอพาสเทล ไม่เห็นห้อง'),
    ),
    LOOK_EN,
    block(
        part(neq('{item.pCat}', ''), '\nสินค้า: {item.pCat}'),
        part(neq('{item.pTex}', ''), ' · สี/เนื้อตรงเฉด: {item.pTex}'),
        part(neq('{item.pSize}', ''), ' · ขนาด: {item.pSize}'),
    ),
]}

PLAN_TH = {'op': 'concat', 'parts': [
    '\n\n— แนว Macro Beauty (สำคัญกว่ากฎทั่วไปหากขัดกัน) —\n',
    '- จังหวะ Slow & Smooth: ทั้งคลิปเป็นเทคเดียวต่อเนื่อง ฉาก 1-5 คือช่วงจังหวะในเทคเดียวกัน ไม่ใช่การตัดภาพ · การเคลื่อนไหวช้านุ่มแบบสโลว์โมชัน (หยดเซรั่มไหลลงแก้มช้า ๆ · ปาดลิปช้า ๆ · แตะพัฟเบา ๆ · ปัดคิ้วช้า ๆ) · camN เป็นการเคลื่อนกล้องช้า เช่น "ดอลลี่อินช้าๆ" "แพนเนิบๆ" ห้ามคำว่า ตัด/สลับ/เร็ว\n',
    '- ถือสินค้าโชว์ฉลากชัดในเฟรมตลอดคลิป (ฉากเนื้อสัมผัสให้เห็นสินค้าในมุมเฟรมด้วย)\n',
    '- ลำดับแนะนำ: ฉาก 1 สินค้าในมือใกล้จุดที่ใช้ → ฉาก 2 โชว์เนื้อ/สีสินค้า → ฉาก 3 ทาช้า ๆ → ฉาก 4 ผลลัพธ์ผิวฉ่ำ/สีติดชัด → ฉาก 5 สินค้าคู่ผลลัพธ์ชวนซื้อ\n',
    '- นางแบบไม่ขยับปากพูดทุกฉาก (เสียงพากย์ทับ) · ห้ามเขียนว่า talking/speaking/says ใน s*en\n',
    block(
        part(IS_MACRO, '- มุมกล้อง: โคลสอัพมาโครทุกฉาก ห้ามเห็นทั้งหน้า ตัว หรือห้อง · ไม่มีฉากหลัง (พื้นหลังเบลอพาสเทลเท่านั้น) ห้ามเขียนสถานที่ใน s*th/s*en\n'),
        part(IS_HANDS, '- มุมกล้อง: มือกับสินค้าเต็มเฟรม · ไม่มีฉากหลัง (พื้นหลังเบลอพาสเทลเท่านั้น) ห้ามเขียนสถานที่ใน s*th/s*en\n'),
        part(IS_FACE, '- มุมกล้อง: ใบหน้าเต็ม (อย่างมากถึงไหล่) ห้ามครึ่งตัว/เต็มตัว\n'),
    ),
    block(
        part(neq('{item.pCat}', ''), '- หมวดสินค้าที่ผู้ใช้เลือก: {item.pCat} → ใช้จุดโฟกัสและท่าทาตามหมวดนี้เท่านั้น\n'),
        part(neq('{item.pTex}', ''), '- สี/เนื้อสัมผัสสินค้า: {item.pTex} → เขียนเฉดและเนื้อนี้ลง s*en ฉากที่เห็นเนื้อสินค้า ห้ามเปลี่ยนสี\n'),
        part(neq('{item.pSize}', ''), '- ขนาดสินค้า: {item.pSize} → สัดส่วนในมือต้องสมจริงตามนี้\n'),
    ),
    block(part(AND(neq('{values.svChar}', NOONE), ANY_LOOK), {'op': 'concat', 'parts': [
        '- ลุคที่ผู้ใช้เลือก (ระบบส่งลุคนี้ให้ภาพและวิดีโอแยกแล้ว — ใช้เป็นข้อมูลประกอบ ห้ามคัดลอกลง s*en): ',
        block(part(IS_HANDS, block(*look_parts(True))), part(neq('{values.svChar}', HANDS), block(*look_parts()))), '\n']}),
        part(AND(neq('{values.svChar}', NOONE), {'op': 'not', 'a': ANY_LOOK}), '- ลุคนางแบบ: ผิวฉ่ำสุขภาพดี เล็บเจลเรียบร้อย คนเดิมทุกฉาก\n')),
    '- s*en ฉากละไม่เกิน 25 คำอังกฤษ: ท่าทาง มุม สินค้า การเคลื่อนไหว — ห้ามบรรยายหน้าตา/ผม/ผิวซ้ำทุกฉาก (พรอมต์วิดีโอมีลุคให้แล้ว · ยาวเกินพรอมต์จะถูกปฏิเสธ)\n',
]}

ops = {o['id']: o for o in cfg['ops']}
# บท: ต่อท้าย systemInstruction (ไม่ติดเพดาน 3900)
si = ops['btPlan']['systemInstruction']
assert si.get('op') == 'concat'
si['parts'].append(PLAN_TH)

# วิดีโอ: แทรกหลังก้อนตัวละคร (part 2 = ตัวละคร · 3 = สัตว์) ทุกช่วง
for vid in ('btVideo', 'btVideo2', 'btVideo3'):
    p = ops[vid]['prompt']['parts']
    assert 'svChar' in json.dumps(p[2], ensure_ascii=False), vid
    p.insert(4, BEAUTY_VIDEO)
# บอร์ด: แทรกหลังก้อนพรีเซนเตอร์ (part 5-6)
for bid in ('btBoard', 'btBoard2', 'btBoard3'):
    p = ops[bid]['prompt']['parts']
    idx = max(i for i, x in enumerate(p[:10]) if 'svChar' in json.dumps(x, ensure_ascii=False))
    p.insert(idx + 1, BOARD_TH)

# ป้ายฉากในพรอมต์วิดีโอ Scene → Beat (ช่วงจังหวะในเทคเดียว ไม่ใช่ตัดภาพ)
for t in ('sceneEN',):
    for k, v in L[t].items():
        L[t][k] = v.replace('Scene ', 'Beat ')

# ── F. สินค้า: ฟิลด์ใหม่ไปถึงคลิปย่อย
C = cfg['collections']
for f in ('pCat', 'pTex', 'pSize'):
    if f not in C['products']['fields']: C['products']['fields'].append(f)
    if f not in C['tasks']['fields']: C['tasks']['fields'].append(f)
sp = ops['btQueue']['spawn']['fields']
for f in ('pCat', 'pTex', 'pSize'):
    sp[f] = '{parent.fields.' + f + '}'

# ── G. UI
LBL = '!text-[13.5px] @[640px]:!text-[13px] !text-[var(--ev-text)] opacity-65 uppercase tracking-[0.14em] font-black px-0.5 mb-2'
GS = '!min-h-[48px] @[420px]:!min-h-0'
def opt(v, l, desc='', icon=''):
    o = {'value': v, 'label': l}
    if desc: o['desc'] = desc
    if icon: o['icon'] = icon
    return o
pform = cfg['phases'][0]['form'][2]['card'][0]['card'][0]['card']
assert any(x.get('field') == 'description' for x in pform[4]['card'])
CAT_OPTS = [
    opt('', 'อัตโนมัติ', 'หมีดูจากชื่อสินค้า', 'auto_awesome'),
    opt('lip product, focus on lips', 'ลิป / กลอส', 'เจาะริมฝีปาก', 'face_retouching_natural'),
    opt('serum or cream, focus on cheek skin', 'เซรั่ม / ครีม', 'เจาะผิวแก้ม', 'water_drop'),
    opt('powder, cushion or foundation, focus on cheek skin', 'แป้ง / คุชชัน / รองพื้น', 'แตะพัฟบนผิว', 'blur_circular'),
    opt('eye, brow or mascara product, focus on eye and brow', 'ตา / คิ้ว / มาสคาร่า', 'เจาะตาและคิ้ว', 'visibility'),
]
pform[5:5] = [
    {'el': 'box', 'className': 'flex flex-col gap-2', 'card': [
        {'el': 'text', 'value': 'หมวดสินค้า', 'className': LBL},
        {'el': 'grid-select', 'field': 'pCat', 'cols': 2, 'contained': True, 'options': CAT_OPTS, 'className': GS}]},
    {'el': 'box', 'className': 'flex flex-col gap-2', 'card': [
        {'el': 'text', 'value': 'สี / เนื้อสัมผัส (ไม่บังคับ)', 'className': LBL},
        {'el': 'input', 'field': 'pTex', 'maxLength': 40, 'placeholder': 'เช่น ลิปชมพูตุ่น · เซรั่มเจลสีฟ้า · เนื้อใส', 'className': '!h-14 !px-4 !rounded-xl !text-[20px] @[640px]:!text-[19px]'}]},
    {'el': 'box', 'className': 'flex flex-col gap-2', 'card': [
        {'el': 'text', 'value': 'ขนาดสินค้า', 'className': LBL},
        {'el': 'grid-select', 'field': 'pSize', 'cols': 4, 'contained': True, 'className': GS, 'options': [
            opt('', 'ไม่ระบุ'), opt('small, fits between fingers', 'เล็ก'),
            opt('regular, fits in one hand', 'ปกติ'), opt('large, needs the whole hand', 'ใหญ่')]}]},
]

sec_list = cfg['phases'][0]['form'][0]['card'][0]['card'][2]['card']
scene_sec, char_sec = sec_list[1], sec_list[2]
assert any(x.get('field') == 'svVibe' for x in scene_sec['card'])
assert any(x.get('field') == 'svChar' for x in char_sec['card'])
scene_sec['when'] = IS_FACE
sec_list[1], sec_list[2] = char_sec, scene_sec   # ตัวละครก่อน ฉากตามหลัง (ฉากขึ้นกับมุม)

cc = char_sec['card']
i_char = next(i for i, x in enumerate(cc) if x.get('field') == 'svChar')
cc[i_char]['options'] = [
    opt(MACRO, 'โคลสอัพมาโคร', 'เจาะปาก / แก้ม / ตา-คิ้ว', 'center_focus_strong'),
    opt(HANDS, 'เห็นแค่มือ', 'มือถือ บีบ ปาดเนื้อสินค้า', 'back_hand'),
    opt(FACE, 'เห็นเต็มหน้า', 'ครบทั้งหน้า · เลือกฉากหลังได้', 'face'),
]
cc[i_char]['cols'] = 1
cc[i_char]['horizontal'] = True   # มือถือ: 3 แถวเต็มกว้าง ไอคอนซ้าย อ่านง่ายกว่า 3 คอลัมน์
SUB = '!text-[14px] @[640px]:!text-[13px] opacity-60'
NOTE = '!text-[13px] @[640px]:!text-[12.5px] opacity-60 leading-relaxed'
def gs(field, label, options, when=None, cols=2):
    b = {'el': 'box', 'className': 'flex flex-col gap-1.5 mt-1', 'card': [
        {'el': 'text', 'value': label, 'className': SUB},
        {'el': 'grid-select', 'field': field, 'cols': cols, 'contained': True, 'options': options, 'className': GS}]}
    if when: b['when'] = when
    return b
def dd(field, label, options, when=None):
    b = {'el': 'box', 'className': 'flex flex-col gap-1.5 mt-1', 'card': [
        {'el': 'text', 'value': label, 'className': SUB},
        {'el': 'dropdown', 'field': field, 'placeholder': 'อัตโนมัติ', 'options': options, 'className': GS}]}
    if when: b['when'] = when
    return b
NOT_HANDS = neq('{values.svChar}', HANDS)
new_ui = [
    {'el': 'text', 'value': 'มุมนี้ไม่มีฉากหลัง — หน้า/มือกับสินค้าเต็มเฟรม พื้นหลังเบลอนุ่ม', 'className': NOTE, 'when': neq('{values.svChar}', FACE)},
    gs('svFace', 'สไตล์ใบหน้า', [
        opt('', 'อัตโนมัติ', 'หมีเลือกให้', 'auto_awesome'),
        opt('Korean beauty face', 'เกาหลีขาวสวย'),
        opt('Western beauty face', 'ฝรั่งสายฝอ'),
        opt('Thai beauty face', 'ไทย'),
        opt('Chinese beauty face', 'จีน')], NOT_HANDS),
    gs('svSkin', 'สีผิว', [
        opt('', 'อัตโนมัติ', 'หมีเลือกให้', 'auto_awesome'),
        opt('fair pink dewy glass skin', 'ขาวอมชมพู', 'Glass Skin ฉ่ำวาว'),
        opt('fair warm dewy glass skin', 'ขาวเหลือง', 'Glass Skin ฉ่ำวาว'),
        opt('healthy tan dewy skin', 'สองสี / แทน', 'ผิวสุขภาพดี')]),
    dd('svHair', 'ทรงผม', [
        opt('', 'อัตโนมัติ'), opt('long straight hair', 'ยาวตรง'), opt('long soft waves', 'ยาวลอนนุ่ม'),
        opt('short bob', 'บ๊อบสั้น'), opt('see-through bangs', 'หน้าม้าซีทรู'),
        opt('high ponytail', 'มัดหางม้า'), opt('messy bun', 'มวยหลวม')], NOT_HANDS),
    dd('svHairCol', 'สีผม', [
        opt('', 'อัตโนมัติ'), opt('black hair', 'ดำธรรมชาติ'), opt('chocolate brown hair', 'น้ำตาลช็อกโกแลต'),
        opt('milk-tea brown hair', 'น้ำตาลชานม'), opt('ash brown hair', 'เทาหม่น (Ash)'),
        opt('honey blonde hair', 'บลอนด์น้ำผึ้ง'), opt('platinum blonde hair', 'บลอนด์แพลทินัม'),
        opt('pastel pink hair', 'ชมพูพาสเทล'), opt('lavender hair', 'ม่วงลาเวนเดอร์'),
        opt('cherry red hair', 'แดงเชอร์รี่'), opt('brown hair, caramel highlights', 'ไฮไลท์คาราเมล'),
        opt('black hair, pink highlights', 'ไฮไลท์ชมพู'), opt('black hair, blue highlights', 'ไฮไลท์น้ำเงิน')], NOT_HANDS),
    gs('svTeeth', 'ฟัน', [
        opt('', 'ไม่จัดฟัน', 'ฟันขาวสวย', 'sentiment_satisfied'),
        opt('metal braces on teeth', 'จัดฟันเหล็ก'),
        opt('clear retainer on teeth', 'รีเทนเนอร์')], NOT_HANDS, 3),
    gs('svRing', 'แหวน', [
        opt('', 'ไม่ใส่'), opt('a dainty ring', 'ใส่แหวน', 'มินิมอล/แฟชั่น')], None, 2),
    gs('svNails', 'เล็บเจล', [
        opt('', 'สุ่ม', 'หมีเลือกให้', 'shuffle'),
        opt('nude gel nails', 'มินิมอล'),
        opt('gel nails with tiny bows', 'ลายโบว์'),
        opt('soft pink gel nails', 'สีสุภาพ')]),
]
cc[i_char + 1:i_char + 1] = new_ui[:1]   # คำอธิบายไม่มีฉากหลัง ใต้ปุ่มเลือกมุมทันที
# ลุค: ต่อจาก "ผู้แสดงเป็นอะไร" + ตัวละคร/รูปหน้า (ก่อนกล่องสัตว์เลี้ยงร่วมแสดง)
i_pets = next(i for i, x in enumerate(cc) if 'svPets' in json.dumps(x, ensure_ascii=False))
look_head = {'el': 'text', 'value': 'ลุคนางแบบ', 'className': '!text-[15px] @[640px]:!text-[14px] font-black !text-[var(--ev-text)] mt-3'}
cc[i_pets:i_pets] = [look_head] + new_ui[1:]


json.dump(cfg, open(PATH, 'w', encoding='utf-8'), ensure_ascii=False)
print('ok', PATH, 'eq→or', n_eq, 'vibe gated', n_vibe, 'lookups+macro', n_lk)

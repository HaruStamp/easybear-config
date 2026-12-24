#!/usr/bin/env python3
"""บิวตี้ r16 (24 ธ.ค. · หัวหน้าแผนก my1hbq5l8l95): หมวดแป้ง พัฟแนบแก้มจนจบ + ข้อความบนจอไม่เกิน 3 ชุด
เหตุ: r15b คลิป 1 พัฟออกแล้วแวบกลับมุมล่างขวา · คลิป 2 วาดข้อความผิด "สีเบะจอ่อน" "กดสั่งงซื้อเลย"
- จำนวนข้อความบังคับตอนจัดคิว (btQueue) ไม่ฝากไว้กับ AI เขียนบท: ชื่อสินค้า · ov2 · ฉากสุดท้าย "กดสั่งเลย"
- ฉากที่ข้อความว่าง: วิดีโอไม่มีบรรทัด overlay · บอร์ดเขียน "ไม่มี (ภาพสะอาด)" · หมวดอื่นคำสั่งเหมือนเดิมทุกตัวอักษร (ยกเว้นกฎบท)
ใช้: python3 scripts/beauty-r16-puff-stays.py beauty-dev.json"""
import json, sys
CTA = 'กดสั่งเลย'
SUBS = [  # (เดิม, ใหม่, จำนวนที่ต้องเจอ)
    ('แตะแก้มจุดเดิมตั้งแต่ฉาก 1 ถึงฉาก 4 มือที่ถือพัฟ', 'แตะแก้มจุดเดิมตั้งแต่ฉาก 1 ถึงฉากสุดท้าย ไม่ออกจากภาพเลย มือที่ถือพัฟ', 1),
    ('s1en-s4en เขียน puff hand entering', 'ทุก s*en เขียน puff hand entering', 1),
    ('· ฉาก 5 มือพัฟออกทางขวาไปแล้ว เหลือมือเดียวถือสินค้าปิดสนิทนิ่ง ๆ ฉลากชัด ·',
     '· ฉาก 5 พัฟแนบแก้มจุดเดิมค้างนิ่ง s5en เขียน puff resting still on the cheek อีกมือถือสินค้าปิดสนิทนิ่ง ๆ ฉลากชัด ·', 1),
    ('ฉาก 4 ให้พูดวิธีใช้หรือสีแทน เช่น แตะพัฟเบา ๆ',
     'ฉาก 4 ให้พูดวิธีใช้หรือสีแทน เช่น แตะพัฟเบา ๆ'
     '\n- สินค้าแป้ง คุชชัน รองพื้น: ov1 = ชื่อสินค้าสั้น ๆ · ov2 = จุดเด่นที่ผู้ใช้ให้มา ไม่เกิน 4 คำ · ผู้ใช้ไม่ได้ให้จุดเด่นมาและตลับโปร่งใสเห็นเนื้อแป้ง ให้ ov2 เป็น ตลับใสเห็นสีชัด ตรงตัว · ห้ามใช้คำ เบจ ใน ov', 1),
    ('pats one cheek spot above the product, never behind or below; last beat: exits right for good.',
     'pats one cheek spot above the product, then rests there to the end; never leaves or goes below.', 3),
    ('presses the applicator on the lower cheek at mid-height, leaving the top quarter of the photo as bare cheek skin only;',
     'presses the applicator on the lower cheek near the jaw, leaving the top third of the photo as bare cheek skin only;', 1),
]
def walk(o, fn):
    if isinstance(o, dict):
        for k in o: o[k] = walk(o[k], fn)
    elif isinstance(o, list):
        for i in range(len(o)): o[i] = walk(o[i], fn)
    return fn(o)
for p in sys.argv[1:]:
    assert 'public' not in p, 'ยังไม่อนุญาตขึ้นตัวขาย'
    raw = open(p, encoding='utf-8').read(); assert CTA not in raw, 'แก้ไปแล้ว'
    for old, new, n in SUBS:
        assert raw.count(json.dumps(old, ensure_ascii=False)[1:-1]) == n, (old[:50], n)
        raw = raw.replace(json.dumps(old, ensure_ascii=False)[1:-1], json.dumps(new, ensure_ascii=False)[1:-1])
    d = json.loads(raw)
    base = d['lookups']['zoneCat']['base']
    eq = lambda a, b: {'op': 'eq', 'a': a, 'b': b}
    is_base = {'op': 'or', 'list': [eq('{parent.fields.pCat}', base),
               {'op': 'and', 'list': [eq('{parent.fields.pCat}', ''), eq('{item.fields.zone}', 'base')]}]}
    f = next(o for o in d['ops'] if o['id'] == 'btQueue')['spawn']['fields']
    for n in range(3, 16):
        cur = '{item.fields.ov%d}' % n; assert f['ov%d' % n] == cur
        when, then = is_base, ''
        if n % 5 == 0:   # ท้ายช่วง = ฉากสุดท้ายของคลิปหรือไม่ (ไม่มีฉากถัดไป)
            last = {'op': 'and', 'list': [{'op': 'not', 'a': eq(cur, '')}] + ([eq('{item.fields.s%den}' % (n + 1), '')] if n < 15 else [])}
            then = {'op': 'cond', 'when': last, 'then': {'op': 'cond', 'when': eq('{values.svLang}', 'English'), 'then': cur, 'else': CTA}, 'else': ''}
        f['ov%d' % n] = {'op': 'cond', 'when': when, 'then': then, 'else': cur}
    hit = {'video': 0, 'board': 0}
    def fix(o):
        if not isinstance(o, dict) or not isinstance(o.get('value'), str): return o
        for n in range(1, 16):
            q = '"{item.ov%d}"' % n; full = {'op': 'not', 'a': eq('{item.ov%d}' % n, '')}
            if o['value'] in (' Thai overlay: ' + q, ' Overlay: ' + q):
                hit['video'] += 1
                return {**o, 'value': {'op': 'block', 'sep': '', 'parts': [{'when': full, 'value': o['value']}]}}
            if o['value'] == ' · Overlay: ' + q:
                hit['board'] += 1
                return {**o, 'value': {'op': 'block', 'sep': '', 'parts': [{'when': full, 'value': o['value']},
                        {'when': eq('{item.ov%d}' % n, ''), 'value': ' · Overlay: ไม่มี (ภาพสะอาด)'}]}}
        return o
    d['ops'] = walk(d['ops'], fix)
    assert hit == {'video': 60, 'board': 15}, hit
    open(p, 'w', encoding='utf-8').write(json.dumps(d, ensure_ascii=False)); print(p, 'แก้แล้ว', hit)

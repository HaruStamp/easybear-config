#!/usr/bin/env python3
# หัวหน้าแผนก my75t3y2yw0d ข้อ ④ 28 ธ.ค.: พอดแคสต์ไม่พูดจุดเด่นที่ลูกค้ากรอก (ตัวขายเดิม 0/3)
# สาเหตุ: คำสั่งมีช่อง "สิ่งที่อยากให้พูดถึง" = item.usp แต่ฟอร์มไม่มีช่องนี้ · ที่ลูกค้ากรอก (description, itemInfoN) เข้าไปเป็นรายละเอียดเฉย ๆ ไม่มีกฎให้พูด
# แก้เฉพาะ systemInstruction ของ mnPlan · เติมกฎเมื่อมีสินค้า + กรอกข้อมูลมา + ไม่ใช่โหมดใช้บทเอง · รันซ้ำได้ · ใช้: python3 scripts/podcast-say-features.py
import json
MARK = 'กฎจุดเด่นที่ผู้ใช้กรอกมา'
RULE = ('\n\n★ ' + MARK + ' (ชนะกฎ "ช่วงละ 1 ประเด็น" และ "ข้อมูลไม่พอดีให้ตัดทิ้ง"): ผู้ใช้กรอกข้อมูลสินค้ามาเพราะอยากให้คนดูได้ยิน '
 '→ ในบทพูด (vo) ต้องมีจุดเด่นจากข้อมูลนั้นอย่างน้อย 2 ข้อ (ให้มาข้อเดียว = 1 ข้อ) ใช้คำของผู้ใช้หรือคำที่ความหมายเท่ากัน · ให้จุดเด่นเป็นใจความของเรื่อง คือเป็นคำตอบหรือเหตุผลที่คนในเรื่องยกขึ้นมาคุย ไม่ใช่อ่านรายการ '
 '· ห้ามแทนที่ด้วยเคล็ดลับหรือความรู้ที่ผู้ใช้ไม่ได้ให้มา · caption พูดจุดเด่นเดียวกับในบท · ห้ามเพิ่มจุดเด่นที่ผู้ใช้ไม่ได้กรอก')
EQ = lambda a, b: {'op': 'eq', 'a': a, 'b': b}
NOT = lambda a: {'op': 'not', 'a': a}
AND = lambda *l: {'op': 'and', 'list': list(l)}
ONE = AND(NOT(EQ('{item.hasProduct}', 'ไม่มี')), NOT(EQ('{item.hasProduct}', 'หลายชิ้น')), NOT(EQ('{item.useScript}', '1')), NOT(EQ('{item.description}{item.usp}', '')))
MANY = AND(EQ('{item.hasProduct}', 'หลายชิ้น'), NOT(EQ('{item.useScript}', '1')), NOT(EQ('{item.itemInfo1}{item.itemInfo2}{item.itemInfo3}{item.itemInfo4}{item.itemInfo5}{item.usp}', '')))
PART = {'op': 'block', 'sep': '', 'parts': [{'when': ONE, 'value': RULE}, {'when': MANY, 'value': RULE + ' · หลายชิ้น: ชิ้นที่กรอกข้อมูลมา ได้ชิ้นละอย่างน้อย 1 ข้อ'}]}
for v in ('dev', 'public'):
    f = f'podcast-{v}.json'; raw = open(f, encoding='utf-8').read(); c = json.loads(raw)
    parts = next(o for o in c['ops'] if o['id'] == 'mnPlan')['systemInstruction']['parts']
    if MARK in json.dumps(parts, ensure_ascii=False): print(f, 'มีแล้ว'); continue
    at = [i for i, x in enumerate(parts) if 'ย้ำครั้งสุดท้าย (VC-5321' in json.dumps(x, ensure_ascii=False)]
    assert len(at) == 1, (f, 'หาก้อนโหมดใช้บทเองไม่เจอ', at)
    parts.insert(at[0], PART)   # ก่อนโหมดใช้บทเอง กับกฎเล่าข่าว (มีใน dev) เพื่อให้สองอันนั้นยังชนะ
    for kw in ({'indent': 2}, {'indent': 1}, {}, {'separators': (',', ':')}):   # คงรูปแบบไฟล์เดิม diff จะได้มีแค่ที่เติม
        nl = '\n' if raw.endswith('\n') else ''
        if json.dumps(json.loads(raw), ensure_ascii=False, **kw) + nl == raw: open(f, 'w', encoding='utf-8').write(json.dumps(c, ensure_ascii=False, **kw) + nl); print(f, 'เติมกฎแล้ว'); break
    else: raise SystemExit(f + ': ไม่รู้รูปแบบไฟล์ ไม่เขียนทับ')

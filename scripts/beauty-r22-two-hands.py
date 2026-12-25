#!/usr/bin/env python3
"""บิวตี้ r22 (25 ธ.ค.): โหมด "เห็นแค่มือ" มือโผล่เป็น 3 มือ (พี่หมีแจ้ง)
เหตุที่น่าจะใช่: ไม่มีคำสั่งกำหนดจำนวนมือ และบทใช้ 2 มือจับสินค้าก่อน แล้วค่อยเพิ่มหลังมือให้ทาในเทคเดียวกัน
แก้: คนเดียว 2 มือ แบ่งหน้าที่คงที่ทั้งคลิป (ขวา = ถือสินค้า · ซ้าย = ผิวที่ทา) ทั้งบท สตอรีบอร์ด วิดีโอ · แตะเฉพาะโหมดเห็นแค่มือ
ใช้: python3 scripts/beauty-r22-two-hands.py beauty-dev.json   (public ต้องใส่ --allow-public หลังหัวหน้าแผนกผ่าน)"""
import json, sys
H = 'เห็นแต่มือ ไม่เห็นหน้า'
PLAN = (' · **ทั้งคลิปมีมือของคนเดียว ไม่เกิน 2 มือ หน้าที่คงที่ทุกฉาก:** มือขวาเข้าจากขอบขวา ถือสินค้าหรือหัวทาเสมอ · มือซ้ายเข้าจากขอบซ้าย เป็นมือเปล่า ใช้หลังมือหรือท้องแขนเป็นผิวที่ทา '
        '· ห้าม 2 มือช่วยกันจับสินค้า ห้ามสลับมือ · สินค้าที่มีหัวทาแยก (หลอดหยด แปรง พัฟ): มือขวาถือหัวทา ตัวขวดหรือตลับตั้งบนพื้นโต๊ะพาสเทล ห้ามมีมืออื่นถือ '
        '· s*th/s*en ระบุทุกครั้งว่ามือไหนทำอะไร เช่น the right hand holds the tube, the back of the left hand is bare skin ห้ามเขียน hands ลอย ๆ')
BOARD = ' · ทุกช่องไม่เกิน 2 มือ: ขวาถือสินค้า ซ้ายเป็นผิวที่ทา'
VOLD = 'Hands only: hands and forearms holding or using the product; never a face, head, shoulders or body; natural hands, correct fingers.'
VNEW = ('HANDS: one person, exactly two hands, same roles all clip. RIGHT hand alone holds the product or applicator; LEFT hand, from the left edge, is empty: product goes on its skin. '
        'No third hand or arm; a pack not held stands on the table. Never a face, head or body; correct fingers.')
BR_OLD = 'ย้ำ: ทุกช่องห้ามมีหน้า ศีรษะ ไหล่ ตัวคน — รีแอ็กชันใช้มือ/สัตว์'
BR_NEW = 'ย้ำ: ทุกช่องห้ามมีหน้า ศีรษะ ไหล่ ตัวคน · ห้ามมีมือที่สาม'   # ถอด 'รีแอ็กชันใช้มือ' ที่ชวนวาดมือเพิ่ม · เพดานคำสั่ง 3900
args = [a for a in sys.argv[1:] if not a.startswith('--')]
for p in args:
    assert 'public' not in p or '--allow-public' in sys.argv, 'ยังไม่อนุญาตขึ้นตัวขาย'
    raw = open(p, encoding='utf-8').read(); c = json.loads(raw)
    if 'exactly two hands' in raw: print(p, 'ทำไปแล้ว'); continue
    assert json.dumps(c, ensure_ascii=False) == raw.rstrip('\n'), 'รูปแบบไฟล์ไม่ตรง'
    L = c['lookups']; n = dict(plan=0, board=0, video=0, again=0)
    for t, k in (('charPlan', 'plan'), ('charBoard', 'board'), ('charBoardLook', 'board'), ('charVideoEN', 'video'), ('charVideoENLook', 'video')):
        for key, v in L[t].items():
            if not key.startswith(H + '|'): continue
            if k == 'video': assert v == VOLD, key; L[t][key] = VNEW
            else: L[t][key] = v + (PLAN if k == 'plan' else BOARD)
            n[k] += 1
    def walk(o):
        if isinstance(o, dict):
            for k, v in o.items():
                if isinstance(v, str) and BR_OLD in v: o[k] = v.replace(BR_OLD, BR_NEW); n['again'] += 1
                else: walk(v)
        elif isinstance(o, list):
            for v in o: walk(v)
    walk(c['ops'])
    assert n['plan'] >= 2 and n['board'] == 8 and n['video'] == 8 and n['again'] == 3, n
    open(p, 'w', encoding='utf-8').write(json.dumps(c, ensure_ascii=False) + ('\n' if raw.endswith('\n') else '')); print(p, 'แก้แล้ว', n)

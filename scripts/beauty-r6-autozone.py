#!/usr/bin/env python3
"""บิวตี้ r6: หมวดสินค้า "อัตโนมัติ" (ค่าเริ่มต้น) ต้องล็อกกรอบเหมือนเลือกหมวดเอง (22 ธ.ค. 2569)
ต้นเหตุ: btFrame / FRAMING ของ btVideo / startFrame ดู pCat ตรงตัว · อัตโนมัติ = ว่าง ⇒ ไม่ล็อกโซน (เซรั่มเห็นตา+ปาก เทสสดตัวขาย 22 ธ.ค.)
แก้: บทตอบ zone มาด้วยเมื่อผู้ใช้ไม่เลือกหมวด → ตอนจัดคิวแปลงเป็นค่า pCat ชุดเดิม · เลือกหมวดเอง = เท่าเดิมทุกตัวอักษร
ใช้: python3 scripts/beauty-r6-autozone.py beauty-dev.json
"""
import json, sys
CAT = {'lip': 'lip product, focus on lips', 'skin': 'serum or cream, focus on cheek skin',
       'base': 'powder, cushion or foundation, focus on cheek skin', 'eye': 'eye, brow or mascara product, focus on eye and brow'}
RULE = ('- ผู้ใช้ไม่ได้เลือกหมวด: ดูจากชื่อ ข้อมูล และรูปสินค้า แล้วใส่ฟิลด์ "zone" ในทุก object ของ JSON เป็นค่าใดค่าหนึ่ง: '
        '"lip" (ลิปสติก ลิปกลอส ลิปทินท์ ลิปบาล์ม) · "skin" (เซรั่ม ครีม โทนเนอร์ กันแดด มาสก์ โลชั่น) · "base" (แป้ง คุชชัน รองพื้น คอนซีลเลอร์ บลัช ไฮไลต์) · '
        '"eye" (มาสคาร่า อายไลเนอร์ อายแชโดว์ ดินสอคิ้ว) · "other" (ไม่ใช่ 4 แบบนี้) → ใช้จุดโฟกัสและท่าทาของ zone นั้นจุดเดียวทั้งคลิป\n')

def patch(path):
    raw = open(path, encoding='utf-8').read(); c = json.loads(raw); ops = {o['id']: o for o in c['ops']}
    assert 'zoneCat' not in c['lookups'], 'ใส่แล้ว'
    c['lookups']['zoneCat'] = CAT
    hits = []
    def walk(o):
        if isinstance(o, dict):
            ps = o.get('parts')
            if isinstance(ps, list):
                for i, p in enumerate(ps):
                    if isinstance(p, dict) and str(p.get('value', '')).startswith('- หมวดสินค้าที่ผู้ใช้เลือก: {item.pCat}'): hits.append((ps, i))
            for v in o.values(): walk(v)
        elif isinstance(o, list):
            for v in o: walk(v)
    walk(ops['btPlan']['systemInstruction'])
    assert len(hits) == 1, len(hits)
    ps, i = hits[0]
    ps.insert(i + 1, {'when': {'op': 'eq', 'a': '{item.pCat}', 'b': ''}, 'value': RULE})
    f = ops['btQueue']['spawn']['fields']; assert f['pCat'] == '{parent.fields.pCat}'
    f['pCat'] = {'op': 'cond', 'when': {'op': 'eq', 'a': '{parent.fields.pCat}', 'b': ''},
                 'then': {'op': 'lookup', 'table': 'zoneCat', 'key': '{item.fields.zone}', 'fallback': ''}, 'else': '{parent.fields.pCat}'}
    assert json.dumps(json.loads(raw), ensure_ascii=False) == raw.rstrip('\n'), 'รูปแบบไฟล์เปลี่ยน'
    out = json.dumps(c, ensure_ascii=False) + ('\n' if raw.endswith('\n') else '')
    open(path, 'w', encoding='utf-8').write(out); print(path, 'แก้แล้ว')

for p in sys.argv[1:]: patch(p)

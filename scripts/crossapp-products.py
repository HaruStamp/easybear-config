#!/usr/bin/env python3
"""crossapp-products.py — ปุ่ม "โหลดสินค้า" รับไฟล์ "เซฟสินค้า" ข้ามแอป 4 ตัว (พี่หมี 30 พ.ย. "ขยายโหลดสินค้าข้ามแอป")
ต้องใช้ engine ≥ v1.25.5 (crossApp แบบ { from: { appId: true | { map, set, slots } } })

กลุ่มโครงสินค้า:
  SHOP = minimal · hardsell — สินค้า 1 รายการ = สินค้า 1 ชิ้น (10 ช่อง · รูป image..image5 = มุมต่าง ๆ ของชิ้นเดียว) · โครงเหมือนกันทุกไบต์ ⇒ คัดลอกตรง (true)
  JOB  = showhow · podcast — สินค้า 1 รายการ = งาน 1 คลิป (name = หัวข้องาน · prodName = ชื่อสินค้า · hasProduct · ตั้งค่ารายงาน 40+ ช่อง)
ทาง SHOP → JOB: ชื่อสินค้าเป็นทั้งหัวข้องานและ prodName · hasProduct = '1 ชิ้น' · เติม addDefaults ของปุ่ม "เพิ่ม" ของแอปปลายทาง (เหมือนกดเพิ่มเอง)
ทาง JOB → SHOP: ชื่อ = prodName > itemName1 > name · รายละเอียด = description > itemInfo1 · จุดเด่น (usp) → info
ทาง JOB ↔ JOB: ช่องที่ชื่อตรงกันทั้งสองแอป (podcast โคลนจาก showhow) + addDefaults ปลายทาง
ช่องที่ไม่อยู่ในกฎถูกทิ้ง (engine) · ไฟล์ทั้งงานยังกันข้ามแอปเหมือนเดิม · แอปนอกลิสต์ = ปฏิเสธ

ใช้: python3 scripts/crossapp-products.py <ไฟล์ config> [...]   (ระบุแอปจาก config.app.id · รันซ้ำได้ ผลเท่าเดิม)
     build-podcast.py เรียก apply() ตอนท้าย (podcast ห้ามแก้ JSON มือ)
"""
import json, os, sys

HERE = os.path.dirname(os.path.abspath(__file__))
CFG = os.path.dirname(HERE)
SHOP, JOB = ('minimal', 'hardsell'), ('showhow', 'podcast')
IMG = ['image', 'image2', 'image3', 'image4', 'image5']


def _walk(n):
    yield n
    if isinstance(n, dict):
        for v in n.values(): yield from _walk(v)
    elif isinstance(n, list):
        for v in n: yield from _walk(v)


def _add_defaults(c):
    btn = next((n for n in _walk(c.get('phases', [])) if isinstance(n, dict) and n.get('action') == 'add-edit' and n.get('coll') == 'products' and n.get('addDefaults')), None)
    d = {**(c['collections']['products'].get('addDefaults') or {}), **((btn or {}).get('addDefaults') or {})}   # เหมือนกดปุ่ม "เพิ่ม" (ค่าระดับ collection + ของปุ่ม)
    return {k: v for k, v in d.items() if k != 'name'}   # name มาจากไฟล์ต้นทางเสมอ


def _schema(app, override=None):
    if override is not None and override.get('app', {}).get('id') == app: return override
    return json.load(open(os.path.join(CFG, app + '-dev.json'), encoding='utf-8'))


def rule_for(me, c, src):
    """กฎรับไฟล์ของแอป src เข้าแอป me (c = config ของ me)"""
    mine = c['collections']['products']
    if me in SHOP and src in SHOP: return True
    if me in SHOP and src in JOB:
        return {'map': {'name': ['prodName', 'itemName1', 'name'], 'description': ['description', 'itemInfo1'], 'price': ['price'],
                        'promotion': ['promotion'], 'cta': ['cta'], 'info': ['info', 'usp'], 'enabled': ['enabled']},
                'set': {'enabled': 'true'}, 'slots': IMG}
    if me in JOB and src in SHOP:
        m = {'name': ['name'], 'prodName': ['name'], 'description': ['description'], 'price': ['price'], 'promotion': ['promotion'],
             'cta': ['cta'], 'info': ['info'], 'enabled': ['enabled']}
        m = {k: v for k, v in m.items() if k in mine['fields']}
        return {'map': m, 'set': {**_add_defaults(c), 'hasProduct': '1 ชิ้น', 'enabled': 'true'}, 'slots': IMG}
    if me in JOB and src in JOB:
        other = _schema(src)['collections']['products']
        common = [f for f in mine['fields'] if f in other['fields']]
        return {'map': {f: [f] for f in common}, 'set': {**_add_defaults(c), 'enabled': 'true'},
                'slots': [s for s in mine['slots'] if s in other['slots']]}
    return None


def apply(c):
    me = c['app']['id']
    assert me in SHOP + JOB, me
    btns = [n for n in _walk(c.get('phases', [])) if isinstance(n, dict) and n.get('el') == 'load-button' and n.get('expect') == 'products']
    assert len(btns) == 1, (me, len(btns))
    frm = {}
    for src in SHOP + JOB:
        if src == me: continue
        r = rule_for(me, c, src)
        if r is not None: frm[src] = r
    btns[0]['crossApp'] = {'from': frm}
    return c


if __name__ == '__main__':
    for P in sys.argv[1:]:
        raw = open(P, encoding='utf-8').read()
        ind = 2 if raw.startswith('{\n  "') else 1
        c = apply(json.loads(raw))
        out = json.dumps(c, ensure_ascii=False, indent=ind) + ('\n' if raw.endswith('\n') else '')
        open(P, 'w', encoding='utf-8').write(out)
        print(P, '→ crossApp from', list(c and next(n for n in _walk(c['phases']) if isinstance(n, dict) and n.get('el') == 'load-button' and n.get('expect') == 'products')['crossApp']['from'].keys()))

#!/usr/bin/env python3
"""podcast เล่าข่าว: แถบพาดหัว + ป้าย AI ให้โค้ดพิมพ์ทับตอนรวมคลิป (config.clipOverlay) · สั่งโมเดลไม่วาดตัวหนังสือ (22 ธ.ค. 2569)
🔴 Dev เท่านั้น · ต้องมี engine ที่มี overlaySpec.ts ก่อน (engine เก่า + config นี้ = คลิปไม่มีแถบ/ป้าย AI)
ใช้: python3 scripts/podcast-news-codebar.py podcast-dev.json
"""
import json, sys
NEW = ('\n\nON-SCREEN TEXT: none. Clean picture in every shot: no captions, headline bar, lower third, label, badge, logo or letters anywhere; '
       'studio screens stay blank. Keep the lower quarter and the top-right corner free of important details.')

def patch(path):
    if 'public' in path: sys.exit('🔴 Dev เท่านั้น')
    raw = open(path, encoding='utf-8').read(); c = json.loads(raw); n = 0
    def walk(o):
        nonlocal n
        if isinstance(o, dict):
            for k, v in o.items():
                if isinstance(v, str) and 'ON-SCREEN TEXT: every shot, including B-roll' in v: o[k] = NEW; n += 1
                else: walk(v)
        elif isinstance(o, list):
            for i, v in enumerate(o):
                if isinstance(v, str) and 'ON-SCREEN TEXT: every shot, including B-roll' in v: o[i] = NEW; n += 1
                else: walk(v)
    walk(c['ops'])
    assert n == 6, n
    c['clipOverlay'] = {'when': 'item.format=newsread', 'bar': '{item.coverTitle}', 'tag': 'สร้างด้วย AI'}
    open(path, 'w', encoding='utf-8').write(json.dumps(c, ensure_ascii=False, indent=1) + ('\n' if raw.endswith('\n') else ''))
    print(path, 'แก้แล้ว', n, 'ช่วง')

for p in sys.argv[1:]: patch(p)

#!/usr/bin/env python3
"""บิวตี้ r15b (24 ธ.ค. · หัวหน้าแผนก my1glr3spv4m): หมวดแป้ง ข้อความบนจอห้ามทับพัฟหรือตลับ วางบนผิวว่างด้านบน
ใช้: python3 scripts/beauty-r15b-text-clear.py beauty-dev.json"""
import json, sys
SUBS = [
    # ภาพเปิด: พัฟอยู่กลางภาพ เว้นผิวว่างด้านบน
    ('presses the applicator on the cheek in the upper half; the other hand holds the product in the lower half.',
     'presses the applicator on the lower cheek at mid-height, leaving the top quarter of the photo as bare cheek skin only; the other hand holds the product in the lower half.', 1),
    # วิดีโอ: "Never zoom out" ซ้ำกับบรรทัด CAMERA อยู่แล้ว ตัดออกให้มีที่
    ('to the very end; no eyes, brows or face; pastel blur. Never zoom out. Applicator hand', 'all clip; no eyes or face; pastel blur. Text on bare top skin, off puff. Applicator hand', 3),
]
for p in sys.argv[1:]:
    assert 'public' not in p, 'ยังไม่อนุญาตขึ้นตัวขาย'
    raw = open(p, encoding='utf-8').read()
    for old, new, n in SUBS:
        a, b = json.dumps(old, ensure_ascii=False)[1:-1], json.dumps(new, ensure_ascii=False)[1:-1]
        assert raw.count(b) == 0 and raw.count(a) == n, (old[:50], raw.count(a), n)
        raw = raw.replace(a, b)
    json.loads(raw); open(p, 'w', encoding='utf-8').write(raw); print(p, 'แก้แล้ว')

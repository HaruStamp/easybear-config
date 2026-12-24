#!/usr/bin/env python3
"""บิวตี้ r17 (24 ธ.ค.): ลิป ฉากกำลังทา อีกมือต้องถือหลอด
เหตุ: คลิปรีเทนเนอร์ r16 มีหลอดเล็กลอยเอง วิ ~5-8 เพราะ s2en-s4en ไม่ได้เขียนว่ามือถือหลอด (r12 เขียนเองจึงไม่ลอย)
ใช้: python3 scripts/beauty-r17-lip-tube-held.py beauty-dev.json"""
import json, sys
SUBS = [
    ('s2en-s4en เขียน open uncapped tube)', 's2en-s4en ทุกฉากต้องเขียน other hand holding the open uncapped tube · s2th-s4th เขียน อีกมือถือหลอด ห้ามมีหลอดลอยหรือหลอดที่สอง)', 1),
    ('Whole tube and wand stay in frame; wand glides on coloured lips.', 'Other hand holds the one tube in frame; wand glides on the lips.', 3),
]
for p in sys.argv[1:]:
    assert 'public' not in p, 'ยังไม่อนุญาตขึ้นตัวขาย'
    raw = open(p, encoding='utf-8').read()
    for old, new, n in SUBS:
        assert raw.count(old) == n and raw.count(new) == 0, (old, raw.count(old))
        raw = raw.replace(old, new)
    json.loads(raw); open(p, 'w', encoding='utf-8').write(raw); print(p, 'แก้แล้ว')

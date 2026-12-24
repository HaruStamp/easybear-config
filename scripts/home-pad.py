#!/usr/bin/env python3
# ทุกแอป: เว้นที่ท้ายหน้าแรกให้แถบลิขสิทธิ์ จอคอมเตี้ย (สูง <600) แถบเคยทับปุ่ม "โหลดโปรเจกต์เดิม"
# ค่าเดียวกับ minimal-home-pad.py ที่ขึ้นตัวขายมินิมอลแล้ว (e4a283d) แต่รองรับไฟล์ย่อหน้า 1 / 2 / บรรทัดเดียว
# ใช้: home-pad.py <config.json> [...] [--remove] · รันซ้ำได้
import json, sys
STYLE = {'paddingTop': '32px', 'paddingBottom': '96px'}
remove = '--remove' in sys.argv
for path in [a for a in sys.argv[1:] if not a.startswith('--')]:
    raw = open(path, encoding='utf-8').read()
    d = json.loads(raw)
    tail = raw[len(raw.rstrip()):]
    dump = next((lambda x, i=i: json.dumps(x, ensure_ascii=False, indent=i) + tail
                 for i in (1, 2, None) if json.dumps(d, ensure_ascii=False, indent=i) + tail == raw), None)
    if not dump: sys.exit(f'🔴 {path}: รูปแบบไฟล์ไม่ตรง 1/2/บรรทัดเดียว ไม่แตะ')
    home = d['chrome'].get('home')
    if home not in (None, {'style': STYLE}): sys.exit(f'🔴 {path}: มี chrome.home แบบอื่นอยู่แล้ว ไม่ทับ')
    rest = {k: v for k, v in d['chrome'].items() if k != 'home'}
    d['chrome'] = rest if remove else {'home': {'style': STYLE}, **rest}
    open(path, 'w', encoding='utf-8').write(dump(d))
    print(path, 'chrome.home =', d['chrome'].get('home'))

#!/usr/bin/env python3
# มินิมอล: เว้นที่ท้ายหน้าแรกให้แถบลิขสิทธิ์ จอคอมเตี้ย (สูง <600) แถบเคยทับปุ่ม "โหลดโปรเจกต์เดิม" กดไม่ได้ และหน้าเลื่อนไม่ได้
# ค่าเท่ากับที่จอมือถือใช้อยู่แล้ว (pt-8 pb-24) · อ่านผ่าน chrome.home.style ที่ engine มีตั้งแต่ v0.9.56 ⇒ ลิงก์เก่าได้ด้วย
# ใช้: minimal-home-pad.py <config.json> [--remove] · รันซ้ำได้
import json, sys
path = [a for a in sys.argv[1:] if a != '--remove'][0]
raw = open(path, encoding='utf-8').read()
HEAD = '\n  "chrome": {\n'
BLOCK = '    "home": {\n      "style": {\n        "paddingTop": "32px",\n        "paddingBottom": "96px"\n      }\n    },\n'
if raw.count(HEAD) != 1: sys.exit('🔴 หา chrome ชั้นบนไม่ได้พอดี 1 ที่')
has = HEAD + BLOCK in raw
if not has and 'home' in json.loads(raw)['chrome']: sys.exit('🔴 มี chrome.home แบบอื่นอยู่แล้ว ไม่ทับ')
out = raw.replace(HEAD + BLOCK, HEAD)
if '--remove' not in sys.argv: out = out.replace(HEAD, HEAD + BLOCK)
a, b = json.loads(raw), json.loads(out)
a['chrome'].pop('home', None); b['chrome'].pop('home', None)
if a != b: sys.exit('🔴 มีส่วนอื่นเปลี่ยน')
open(path, 'w', encoding='utf-8').write(out)
print('chrome.home =', json.loads(out)['chrome'].get('home'))

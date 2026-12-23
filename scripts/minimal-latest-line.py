#!/usr/bin/env python3
# มินิมอล: ต่อท้ายคำอธิบายหน้าแรกด้วยบรรทัดพาคนใช้ลิงก์เก่าไปรุ่นล่าสุด (ห้องคุมสั่ง 23 ธ.ค. ใบ my0c4t05sidq/my0c9iyohio5)
# เลขรุ่นอ่านจากแถว "public v…" ใน apps/minimal/CLAUDE.md (ทะเบียนตัวขาย) ไม่รับเลขพิมพ์มือ · อัปเดตทะเบียนหลังออกรุ่นก่อน แล้วค่อยรัน
# ใช้: minimal-latest-line.py <config.json> <apps/minimal/CLAUDE.md>   · รันซ้ำได้ (แทนบรรทัดเดิม) · --remove = ถอด
import json, re, sys
args = [a for a in sys.argv[1:] if a != '--remove']
cfg_path, registry = args
raw = open(cfg_path, encoding='utf-8').read()
old = json.loads(raw)['home']['description']
J = '\u2060'  # กันคำ "วาดภาพไม่ได้" ถูกตัดกลางบรรทัด
base = re.sub(r' · วาด\u2060?ภาพ.*$', '', old)
new = base
if '--remove' not in sys.argv:
    vers = re.findall(r'^\| 🌐 public v(\d+\.\d+\.\d+) \|', open(registry, encoding='utf-8').read(), re.M)
    if len(vers) != 1: sys.exit(f'🔴 หาเลขรุ่นตัวขายในทะเบียนไม่ได้พอดี 1 แถว: {vers}')
    new = f'{base} · วาด{J}ภาพ{J}ไม่{J}ได้? เปิดแอปใหม่จากเว็บ AI Refill เพื่อใช้รุ่นล่าสุด ({vers[0]})'
enc = lambda s: json.dumps(s, ensure_ascii=False)
if raw.count(enc(old)) != 1: sys.exit('🔴 คำอธิบายหน้าแรกไม่ได้มีที่เดียวในไฟล์')
out = raw.replace(enc(old), enc(new))
chk = json.loads(out); chk['home']['description'] = old
if chk != json.loads(raw): sys.exit('🔴 มีส่วนอื่นเปลี่ยน')
open(cfg_path, 'w', encoding='utf-8').write(out)
print(new)

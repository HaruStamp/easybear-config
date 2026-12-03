#!/usr/bin/env python3
"""showhow VC-4244/4238/4224 เสียงพูดรวบ: โหมด 5 ช่อง (ฉากละ 2 วิ) บท 5-7 คำ/ฉาก ยาวเกิน
⇒ 4-5 คำ/ฉาก (≈2-2.5 คำ/วิ ตรงตาราง 6/8 ช่อง v146) + บอกเหตุผล · แตะเฉพาะ lookups.lenVo คีย์ 10..60
ใช้: python3 scripts/showhow-vo-pace5.py showhow-dev.json [showhow-public.json] · รันซ้ำไม่เปลี่ยน"""
import json, re, sys
PAT = re.compile(r'ฉากละ 5-7 คำไทย รวมทั้งคลิป (\d+)-(\d+) คำ — ')
def apply(c):
    lv = c['lookups']['lenVo']; n = 0
    for k in ('10', '20', '30', '40', '50', '60'):
        s = lv[k]; scenes = int(k) // 2
        new, m = PAT.subn(lambda _: f'ฉากละ 4-5 คำไทย รวมทั้งคลิป {scenes*4}-{scenes*5} คำ (ยาวกว่านี้เสียงจะรัวรวบฟังไม่รู้เรื่อง) — ', s)
        if m: lv[k] = new; n += m
        else: assert 'ฉากละ 4-5 คำไทย' in s, k
    return n
for p in sys.argv[1:]:
    c = json.load(open(p)); n = apply(c)
    open(p, 'w').write(json.dumps(c, ensure_ascii=False, indent=1) + '\n')
    print(p, 'แก้', n, 'จุด')

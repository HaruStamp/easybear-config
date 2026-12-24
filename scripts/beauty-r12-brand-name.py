#!/usr/bin/env python3
"""บิวตี้ r12 (24 ธ.ค. · ใบ my0g99lb7n5l · หัวหน้าแผนกขอ my18iyyafg47): ชื่อแบรนด์ไม่ถอดเป็นไทยเอง
เหตุ: กฎ overlay ห้ามอังกฤษปน AI เลยถอด OUKEYA เป็น อูเคีย/โอเคีย ไม่ตรงกัน
จอ + แคปชัน + เรื่องย่อ = ตามฉลากหรือที่ลูกค้าพิมพ์ · บทพูด = ไม่มีคำอ่านไทยจากลูกค้า ให้เรียก "ลิปแท่งนี้"
ใช้: python3 scripts/beauty-r12-brand-name.py beauty-dev.json"""
import json, sys
VO = '- ชื่อแบรนด์พูดได้ครั้งเดียว ฉากอื่นใช้ ตัวนี้ หลอดนี้ ชิ้นนี้ แทน'
def sub(s, a, b):
    assert s.count(a) == 1 and b not in s, (s.count(a), a)
    return s.replace(a, b)
for p in sys.argv[1:]:
    assert 'public' not in p, 'ยังไม่อนุญาตขึ้นตัวขาย'
    raw = open(p, encoding='utf-8').read(); d = json.loads(raw); bt = d['brain']['bt']
    old_sys, old_en = bt['sys'], bt['sysEN']
    th = sub(old_sys, 'ห้ามภาษาอังกฤษปน ยกเว้นตัวเลขหรือหน่วยจากข้อมูลสินค้า เช่น SPF50',
        'ห้ามภาษาอังกฤษปน ยกเว้นตัวเลขหรือหน่วยจากข้อมูลสินค้า เช่น SPF50 และชื่อแบรนด์/ชื่อรุ่น\n'
        '- ชื่อแบรนด์ใน ov1-ov5, synopsis และ caption: สะกดตามที่ผู้ใช้พิมพ์หรือตามฉลากทุกตัวอักษร ฉลากเป็นอังกฤษให้คงอังกฤษ ห้ามถอดเสียงเป็นไทยเอง')
    th = sub(th, VO,
        '- ชื่อแบรนด์ใน vo1-vo5: พูดได้เฉพาะเมื่อผู้ใช้พิมพ์ชื่อนั้นเป็นอักษรไทยมาเอง ใช้คำเดิมทุกตัว พูดได้ครั้งเดียว · ผู้ใช้ไม่ได้พิมพ์คำอ่านไทย = ห้ามพูดชื่อแบรนด์และชื่อรุ่น ห้ามเดาคำอ่าน '
        'ให้เรียกชนิดสินค้าแทน เช่น ลิปแท่งนี้ เซรั่มขวดนี้ · ฉากอื่นใช้ ตัวนี้ หลอดนี้ ชิ้นนี้')
    en = sub(old_en, VO, '- ชื่อแบรนด์พูดได้ครั้งเดียว สะกดตามฉลากหรือที่ผู้ใช้พิมพ์ทุกตัวอักษร ฉากอื่นใช้ this one, this shade แทน')
    # แทนเฉพาะสตริงที่เปลี่ยน ไม่จัดรูปแบบไฟล์ใหม่
    out = raw
    for a, b in ((old_sys, th), (old_en, en)):
        ja, jb = json.dumps(a, ensure_ascii=False), json.dumps(b, ensure_ascii=False)
        assert out.count(ja) == 1, out.count(ja); out = out.replace(ja, jb)
    chk = json.loads(out); d['brain']['bt'].update(sys=th, sysEN=en); assert chk == d
    open(p, 'w', encoding='utf-8').write(out); print(p, 'แก้แล้ว')

#!/usr/bin/env python3
"""บิวตี้ r13 (24 ธ.ค. · หัวหน้าแผนก my1exlm1xcll): แป้ง/คุชชัน/ตลับ ห้ามใช้คำ "ฝา"
เหตุ: ลองคลิปแป้งจริง บทเขียน "ฝาใสเห็นสีชัด" แต่ AI วาดบนจอเป็น "ฝ้าใส" = ปัญหาผิว
ใช้: python3 scripts/beauty-r13-no-lid-word.py beauty-dev.json"""
import json, sys
AT = '- ห้ามลอกป้ายชื่อฟิลด์ เช่น "จุดเด่น:" มาเป็นข้อความ'
ADD = ('\n- สินค้าแป้ง คุชชัน รองพื้น หรือของที่อยู่ในตลับ: ห้ามมีคำว่า "ฝา" ใน ov1-ov5, vo1-vo5, s1th-s5th, synopsis และ caption '
       '(ตอนทำคลิปเพี้ยนเป็นคำอื่นที่ความหมายเสีย) · พูดถึงส่วนที่มองทะลุได้ ให้ใช้ "ตลับใส" เช่น ตลับใสเห็นสีชัด')
for p in sys.argv[1:]:
    assert 'public' not in p, 'ยังไม่อนุญาตขึ้นตัวขาย'
    raw = open(p, encoding='utf-8').read(); d = json.loads(raw); old = d['brain']['bt']['sys']
    assert old.count(AT) == 1 and ADD not in old, old.count(AT)
    new = old.replace(AT, AT + ADD)
    ja, jb = json.dumps(old, ensure_ascii=False), json.dumps(new, ensure_ascii=False)
    assert raw.count(ja) == 1
    out = raw.replace(ja, jb); d['brain']['bt']['sys'] = new; assert json.loads(out) == d
    open(p, 'w', encoding='utf-8').write(out); print(p, 'แก้แล้ว')

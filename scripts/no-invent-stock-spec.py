#!/usr/bin/env python3
# หัวหน้าแผนก my2wxszjh8xg 25 ธ.ค.: ① ขายดุ ตัวอย่าง "ของมีจำกัด รีบก่อนหมด" ทำให้บทแต่งว่าของจำกัด ② พอดแคสต์ไม่มีสินค้า แต่งคุณสมบัติ ("เย็นได้นาน")
# แตะเฉพาะ *-dev.json · รันซ้ำได้ · ใช้: python3 scripts/no-invent-stock-spec.py
import json
enc=lambda s: json.dumps(s,ensure_ascii=False)
def leaves(o):
    if isinstance(o,dict): o=list(o.values())
    if isinstance(o,list):
        for v in o: yield from leaves(v)
    elif isinstance(o,str): yield o
def patch(app,pairs):
    p=f'{app}-dev.json'; raw=open(p,encoding='utf-8').read()
    for old,new in pairs:
        ls=set(leaves(json.loads(raw)))
        if any(new in s for s in ls): print(app,'มีแล้ว'); continue
        hit=[s for s in ls if old in s]; assert len(hit)==1,(app,len(hit),old)
        assert hit[0].count(old)==1 and raw.count(enc(hit[0]))==1,(app,old)
        raw=raw.replace(enc(hit[0]),enc(hit[0].replace(old,new))); print(app,'แก้แล้ว')
    json.loads(raw); open(p,'w',encoding='utf-8').write(raw)
patch('hardsell',[
 ('แล้วปิดท้ายกดดันให้ตัดสินใจทันที (เช่น ของมีจำกัด รีบก่อนหมด) — ห้ามหยาบคาย',
  'แล้วปิดท้ายกดดันให้ตัดสินใจทันที (เช่น อยากได้กดเลย อย่ารอ กดตอนนี้เลย) — เร่งด้วยความอยากได้ของคนดู ห้ามพูดว่าของจำกัด ใกล้หมด เหลือน้อย หรือหมดเขต ยกเว้นผู้ใช้ให้ข้อมูลนั้นมาเอง — ห้ามหยาบคาย'),
 ('ไม่แต่งราคา/โปร/ของแถมที่ผู้ใช้ไม่ได้ให้"','ไม่แต่งราคา/โปร/ของแถม/ของจำกัด/ใกล้หมดที่ผู้ใช้ไม่ได้ให้"'),
])
END='ให้ชวนดูแทน เช่น "มาดู...ตัวนี้" ยกเว้นผู้ใช้เขียนประสบการณ์นั้นมาในข้อมูลเอง'
patch('podcast',[(END,END+
 '\n\nกฎห้ามแต่งคุณสมบัติของ (ใช้ทุกคลิปที่พูดถึงของ สินค้า หรือบริการ แม้ไม่ได้ใส่รายการสินค้าและมีแค่ในหัวข้อ): '
 'พูดคุณสมบัติ ผลลัพธ์ วัสดุ ขนาด ระยะเวลา ตัวเลข ราคา โปรโมชั่น หรือจำนวนของที่เหลือ ได้เฉพาะที่ผู้ใช้ให้มาหรือเห็นชัดในรูป '
 'ห้ามเดาจากชื่อหรือประเภทของ เช่น ผู้ใช้บอกแค่ "แก้วเก็บความเย็น" ห้ามเติมว่า เย็นได้นาน น้ำแข็งไม่ละลาย ไม่มีไอน้ำเกาะ '
 '· ข้อมูลน้อยให้เล่าเรื่องคนใช้ สถานการณ์ คำถาม หรือความรู้สึกของคนในเรื่องแทน · ความรู้ทั่วไปที่ไม่ใช่คำอวดของชิ้นนั้นพูดได้ตามปกติ')])

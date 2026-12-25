#!/usr/bin/env python3
# แฟชั่น: ไม่มีรูปสินค้า = บทพูดได้แค่สิ่งที่อยู่ในชื่อ/ข้อมูล · ห้ามอ้างว่าถ่ายจากของจริง (ลองบท 25 ธ.ค. กางเกงลินินไม่มีรูป บทแต่ง "กระเป๋าสองฝั่ง" + "ถ่ายจากงานจริง")
# แตะเฉพาะคำสั่งเขียนบท (mnPlan) ไม่แตะภาพ/วิดีโอ · รันซ้ำได้ · รันหลัง fashion-no-made-up-feel.py
import sys
p=sys.argv[1]; s=open(p,encoding='utf-8').read()
a='nor that it suits every look or body;'
b=a+' if no product photo is attached, vo, ov, title, synopsis and caption mention only garment details written in the product name or user data (never invent pockets, buttons, colour, pattern, length or fit) and fill the other scenes with styling ideas and occasions; never claim it is filmed from the real item (no ถ่ายจากงานจริง ของจริง ตรงปก);'
if b not in s:
    assert s.count(a)==1,s.count(a)
    s=s.replace(a,b); open(p,'w',encoding='utf-8').write(s)

#!/usr/bin/env python3
# แฟชั่น: ห้ามแต่งความรู้สึก/คุณสมบัติผ้าที่ผู้ใช้ไม่ได้ให้ (หัวหน้าแผนก my28955f4xk4 · เจอ "ใส่แล้วไม่ร้อน" 25 ธ.ค.)
# แตะเฉพาะคำสั่งเขียนบท (mnPlan) ไม่แตะภาพ/วิดีโอ · รันซ้ำได้ · ใช้: python3 scripts/fashion-no-made-up-feel.py fashion-dev.json
import sys
p=sys.argv[1]; s=open(p,encoding='utf-8').read()
E=[('hook in scene 1, then fabric / cut / how it feels, size and fit only from the user\'s data,',
    'hook in scene 1, then what the photos show (colour, print, pocket, buttons, stripes, sleeve, cut) and how to style it; fabric feel, comfort, size and fit only from the user\'s data,'),
   ('never invent prices, discounts, stock or sizes the user did not give;',
    'never invent prices, discounts, stock or sizes the user did not give; if the user did not write it, vo, ov, title, synopsis and caption never claim how the fabric feels or performs (no ไม่ร้อน ใส่สบาย ผ้านุ่ม ผ้าดี ทิ้งตัว ระบายอากาศ ไม่ยับ ซักง่าย ทรงสวย ผอม เพรียว) nor that it suits every look or body;')]
for a,b in E:
    if b in s: continue
    assert s.count(a)==1,(s.count(a),a); s=s.replace(a,b)
open(p,'w',encoding='utf-8').write(s)

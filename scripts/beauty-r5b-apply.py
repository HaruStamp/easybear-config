#!/usr/bin/env python3
# beauty r5b (21 ธ.ค. 2569 · ทีม: "เน้นเห็นทาลิป ปัดแก้ม ตามสินค้า สีลิปต้องตรง")
#   เทสสด r5 (Dev 8729cdab): กล้องนิ่งแล้ว แต่บทโหมดมาโครให้ทาจริงแค่ฉาก 3 · ที่เหลือถือแท่งข้างปาก ⇒ สีบนปากไม่ได้มาจากแท่ง
#   แก้: บทโหมดมาโคร ฉาก 2-4 ต้องเห็นการทาจริงทุกฉาก + ลิปสีบนปากค่อย ๆ เป็นสีเนื้อลิปในรูปสินค้า (systemInstruction ไม่ติดเพดาน 3900)
#   รันซ้ำได้ · ใช้: python3 scripts/beauty-r5b-apply.py [beauty-dev.json|beauty-public.json]
import json, os, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PATH = os.path.join(ROOT, sys.argv[1] if len(sys.argv) > 1 else 'beauty-dev.json')
raw = open(PATH, encoding='utf-8').read()
A = 'ไม่มีฉากหลัง (พื้นหลังเบลอพาสเทลเท่านั้น) ห้ามเขียนสถานที่ใน s*th/s*en\\n"}, {"when": {"op": "eq", "a": "{values.svChar}", "b": "เห็นแต่มือ ไม่เห็นหน้า"}'
ADD = ' · ฉาก 2-4 ต้องเห็นการทาจริงบนจุดนั้นทุกฉาก ไม่ใช่แค่ถือ (ลิป = ปาดแท่งลิปบนริมฝีปากบนและล่าง สีบนปากค่อย ๆ เป็นสีเดียวกับเนื้อลิปในรูปสินค้า · แก้ม = แตะ ตบ หรือเกลี่ยเนื้อสินค้าบนแก้ม · ตา/คิ้ว = ปัดมาสคาร่าบนขนตาหรือเขียนคิ้ว) · ฉาก 1 และ 5 ถือสินค้าชิดจุดนั้น'
B = A.replace('ห้ามเขียนสถานที่ใน s*th/s*en\\n"', 'ห้ามเขียนสถานที่ใน s*th/s*en' + ADD + '\\n"', 1)
if B.split('"}, {"when"')[0] in raw:
    print('ทำไปแล้ว'); sys.exit(0)
assert raw.count(A) == 1, raw.count(A)
raw = raw.replace(A, B)
json.loads(raw)
open(PATH, 'w', encoding='utf-8').write(raw)
print('ok', PATH)

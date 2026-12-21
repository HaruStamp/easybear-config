#!/usr/bin/env python3
# beauty r5c (21 ธ.ค. 2569 · เทสสด r5b เหลือ 2 จุด: สีปากอ่อนกว่าแท่ง · การทาเห็นแค่แตะ/ปาดสั้น ไม่เห็นสีเปลี่ยน)
#   แก้ 1 (systemInstruction ไม่ติดเพดาน): บทโหมดมาโคร ลิป = ไล่สีข้ามฉาก ฉาก 2 ปากเปล่า→ปาดล่าง · ฉาก 3 ปาดบน · ฉาก 4 ทาครบทึบ
#          + s*en ต้องเขียนชื่อสีตามรูปสินค้าเป็นอังกฤษชัด ๆ + opaque/full colour ห้าม sheer/nude/soft ถ้าสินค้าไม่ใช่โทนนั้น
#   แก้ 2 (พรอมต์วิดีโอ · ความยาวเท่าเดิม 45 ตัว): "Colour on the lips = the exact product shade." → "Lips: exact product shade, opaque, not paler."
#   รันซ้ำได้ · ใช้: python3 scripts/beauty-r5c-lipshade.py [beauty-dev.json|beauty-public.json]
import json, os, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PATH = os.path.join(ROOT, sys.argv[1] if len(sys.argv) > 1 else 'beauty-dev.json')
raw = open(PATH, encoding='utf-8').read()
OLD1 = '(ลิป = ปาดแท่งลิปบนริมฝีปากบนและล่าง สีบนปากค่อย ๆ เป็นสีเดียวกับเนื้อลิปในรูปสินค้า · '
NEW1 = ('(ลิป = ไล่สีข้ามฉาก: ฉาก 2 ริมฝีปากยังเปล่าไม่มีสี แล้วปาดแท่งลิปช้า ๆ บนปากล่างจนเห็นเส้นสีชัด · '
        'ฉาก 3 ปาดปากบนช้า ๆ · ฉาก 4 ทาครบทั้งปาก สีทึบเต็มเท่าสีแท่ง · ทุกฉากที่มีสีบนปาก s*en ต้องเขียนชื่อสีอังกฤษตามเนื้อลิปในรูปสินค้า '
        '(เช่น deep rose red) + opaque full colour ห้ามคำ sheer/nude/soft/light ถ้าสินค้าไม่ใช่โทนนั้น · ')
OLD2 = 'Colour on the lips = the exact product shade.'
NEW2 = 'Lips: exact product shade, opaque, not paler.'
assert len(NEW2) == len(OLD2)
if NEW1 in raw and OLD2 not in raw:
    print('ทำไปแล้ว'); sys.exit(0)
assert raw.count(OLD1) == 1, ('OLD1', raw.count(OLD1))
n2 = raw.count(OLD2); assert n2 >= 1, n2
raw = raw.replace(OLD1, NEW1).replace(OLD2, NEW2)
json.loads(raw)
open(PATH, 'w', encoding='utf-8').write(raw)
print('ok', PATH, 'OLD2 x', n2)

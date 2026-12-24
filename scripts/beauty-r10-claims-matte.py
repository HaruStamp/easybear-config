#!/usr/bin/env python3
"""บิวตี้ r10 (24 ธ.ค. · ใบ my0g99lb7n5l + คลิปเทียบ OUKEYA ของพี่หมี)
1) บทห้ามแต่งเนื้อ/สัมผัส/ผลที่ลูกค้าไม่ได้ให้ (เคยแต่ง เนื้อซาติน เนียนนุ่ม อวบอิ่ม จากแค่ชื่อ)
2) ลิป: หลอดทั้งชิ้นอยู่ในกรอบ + แมตต์ด้านกว่าเดิม (บอร์ด + วิดีโอ)
3) หน้าแรกจอเตี้ย แถบลิขสิทธิ์ไม่ทับปุ่มโหลดโปรเจกต์เดิม (ค่าเดียวกับมินิมอล)
คงไว้: ปากสีเต็มตั้งแต่เฟรมแรก (คำพี่หมี 23 ธ.ค.) · ใช้: python3 scripts/beauty-r10-claims-matte.py beauty-dev.json"""
import json, sys
R = [  # (เดิม, ใหม่, จำนวนที่ต้องเจอ)
 ('พูดเฉพาะความรู้สึกและผลที่เห็นหลังใช้ เช่น เนียน ฉ่ำ ติดทน',
  'เนื้อ สัมผัส และผลหลังใช้ (เช่น เนื้อซาติน แมตต์ เนียน นุ่ม ลื่น ฉ่ำ อวบอิ่ม ชุ่มชื้น ติดทน สบายผิว) ใส่ใน vo ov synopsis caption ได้เฉพาะคำที่ผู้ใช้เขียนไว้ในชื่อ ข้อมูลสินค้า สี/เนื้อสัมผัส หรือไอเดีย · ผู้ใช้ไม่ได้ให้ = พูดแค่สิ่งที่เห็นในรูป (สี โทนสี ทรงแท่งหรือขวด ฉลาก) ลุคที่เข้ากับสีนั้น และชวนดูหรือชวนเลือกสี ห้ามเดาเนื้อหรือสัมผัสจากรูป (s*en ยังบรรยายเนื้อที่เห็นได้ เพราะใช้วาดภาพ ไม่ได้พูด)', 2),
 ('สั้น กระชับ เน้น benefit', 'สั้น กระชับ เน้น benefit ที่ผู้ใช้ให้มา (ไม่ให้มา = สีหรือลุคที่เห็นในรูป)', 2),
 ('ห้ามพูดสิ่งที่ผู้ใช้ไม่ได้ระบุ: ราคา ส่วนลด รับประกัน สถิติ', 'ห้ามพูดสิ่งที่ผู้ใช้ไม่ได้ระบุ: ราคา ส่วนลด รับประกัน สถิติ เนื้อสินค้า สัมผัส ผลหลังใช้', 2),
 ('พูดถึงสินค้าและประโยชน์', 'พูดถึงสินค้าและประโยชน์เท่าที่ผู้ใช้ให้มา', None),
 ('extreme macro of the LIPS only (upper lip to chin); no nose, eyes or face; pastel blur. Both lips are already fully coated from the FIRST frame in the product\'s exact shade, opaque; never bare or pale; finish as the product (matte = no shine). Applicator glides over coloured lips.',
  'extreme macro of LIPS only (upper lip to chin); no nose or eyes; pastel blur. Lips fully coated from the FIRST frame in the product\'s exact opaque shade, never pale; finish as the product (matte = flat velvet, no shine). Whole tube and wand stay in frame; wand glides on coloured lips.', 3),
 ('ตรงเนื้อลิปในรูป ห้ามซีด/แต้มจุด · แมตต์ห้ามเงา', 'ตรงเนื้อลิปในรูป ห้ามซีด/แต้มจุด · แมตต์=ด้านแห้งแบบกำมะหยี่ ห้ามเงา · หลอดเต็มชิ้นในกรอบ', 3),
 ('- ถ้ารูปที่แนบไม่มีมุมที่บทระบุ ให้ใช้มุมใกล้เคียงที่สุดในรูป ห้ามเดาด้านที่มองไม่เห็น', '- มุมที่รูปไม่มี ใช้มุมใกล้สุดในรูป ห้ามเดา', None),
]
for p in sys.argv[1:]:
    assert 'public' not in p, 'ยังไม่อนุญาตขึ้นตัวขาย'
    s = open(p, encoding='utf-8').read()
    for a, b, n in R:
        a, b = (json.dumps(x, ensure_ascii=False)[1:-1] for x in (a, b))
        c = s.count(a)
        assert c and (n is None or c == n), (c, a[:60])
        s = s.replace(a, b); print(c, a[:50])
    H = '"chrome": {"content"'
    assert s.count(H) == 1 and 'home' not in json.loads(s)['chrome']
    s = s.replace(H, '"chrome": {"home": {"style": {"paddingTop": "32px", "paddingBottom": "96px"}}, "content"')
    json.loads(s); open(p, 'w', encoding='utf-8').write(s); print(p, 'แก้แล้ว')

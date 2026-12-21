#!/usr/bin/env python3
# beauty r5 (21 ธ.ค. 2569 · ทีมทดสอบ: "กล้องซูมเข้าซูมออกบ่อย อยากได้กล้องนิ่งล็อกมุม เห็นแค่ทาลิป/ปัดแก้มตามสินค้า สีลิปต้องตรง")
#   ต้นเหตุ: บทเขียน camN ต่อฉาก แล้ววิดีโอแปลงเป็นท่ากล้อง — มาโคร = "slow drift / very slow push-in" · มือ = "push-in / gentle move"
#            · เต็มหน้า = "zoom-in / pull-back / pan / orbit / dolly / tracking / tilt" + fallback "smooth cinematic camera move"
#            + หัวพรอมต์ "moving smoothly through the 5 scenes" ⇒ Omni ขยับ/ซูมกล้องทุกฉาก
#   แก้: ทุกโหมด ทุกฉาก = กล้องนิ่งบนขาตั้ง (มุมภาพเดิมยังเลือกได้: มาโคร/โคลสอัพ/ท็อปดาวน์/มุมสูง/ต่ำ/ระดับสายตา)
#        + PACING ล็อกกล้องทั้งคลิป ขยับได้แค่มือกับสินค้า · ลิป: สีบนปากตรงสีสินค้า
#        + บทโหมดมาโคร: camN = กล้องนิ่ง
#   รันซ้ำได้ · ใช้: python3 scripts/beauty-r5-static-cam.py [beauty-dev.json|beauty-public.json]
import json, os, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PATH = os.path.join(ROOT, sys.argv[1] if len(sys.argv) > 1 else 'beauty-dev.json')
raw = open(PATH, encoding='utf-8').read()
LOCK = 'static'
REP = [  # (เดิม, ใหม่, จำนวนที่ต้องเจอ)
    ('"very slow push-in, staying at macro distance"', '"' + LOCK + ', same macro distance"', 15),
    ('"slow gentle drift at the same macro distance"', '"' + LOCK + ', same macro distance"', 15),
    ('"slow push-in on the hands and product"', '"' + LOCK + ' on the hands and product"', 15),
    ('"slow gentle move staying on the hands and product"', '"' + LOCK + ' on the hands and product"', 15),
    ('"slow smooth zoom-in toward the product"', '"' + LOCK + ', close on the product"', 15),
    ('"slight pull-back, still face close-up"', '"' + LOCK + ', face close-up"', 15),
    ('"slow pan across the scene"', '"' + LOCK + '"', 15),
    ('"slow orbit moving around the product"', '"' + LOCK + '"', 15),
    ('"smooth dolly move gliding past the product"', '"' + LOCK + '"', 15),
    ('"tracking shot following the hands"', '"' + LOCK + ' on the hands"', 15),
    ('"gentle tilt camera move"', '"' + LOCK + '"', 15),
    ('"fallback": "smooth cinematic camera move"', '"fallback": "' + LOCK + '"', 15),
    ('moving smoothly through the 5 scenes below in order', 'through the 5 scenes below in order', 3),
    ('PACING: slow, smooth slow motion (serum drip, lipstick glide, puff pats, brow strokes); no cuts; product always in frame.',
     'CAMERA: static tripod, no zoom; only hands and product move.\\nPACING: slow motion (serum drip, lipstick glide, puff pats, brow strokes); no cuts; product always in frame.', 3),
    ('FRAMING: extreme macro of the LIPS only (upper lip to chin, nose out), product held at the lips to the very end; no eyes, nose or face; pastel blur. Never zoom out.',
     'FRAMING: extreme macro of the LIPS only (upper lip to chin, nose out), product held at the lips to the very end; no eyes, nose or face; pastel blur. Colour on the lips = the exact product shade.', 3),
    ('camN ห้ามใช้ ซูมออก/ซูมเอาท์/ถอยกล้อง/เผยทั้งหน้า', 'camN ทุกฉาก = กล้องนิ่ง (ตั้งขาตั้ง ล็อกมุม ห้ามซูมเข้า/ซูมออก/ถอยกล้อง/เผยทั้งหน้า)', None),
]
n = 0
for a, b, cnt in REP:
    if raw.count(a) == 0 and b.split('"')[1 if b.startswith('"') else 0] and b in raw:
        continue  # ทำไปแล้ว
    if cnt is not None:
        assert raw.count(a) == cnt, (a[:60], raw.count(a))
    else:
        assert raw.count(a) >= 1, (a[:60], 0)
    raw = raw.replace(a, b); n += 1
json.loads(raw)
open(PATH, 'w', encoding='utf-8').write(raw)
print('ok', PATH, 'แก้', n)

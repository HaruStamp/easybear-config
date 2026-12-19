#!/usr/bin/env python3
# beauty r4c (19 ธ.ค. 2569 · เทสสด r4b เซรั่ม: ภาพเปิดดี แต่บอร์ด 4/5 ช่องเห็นตา ⇒ วิดีโอ (บอร์ดเป็น ref) ถอยไปเห็นตาตั้งแต่วิ 7)
#   ต้นเหตุ: บอร์ดโหมดมาโครบอกแค่ "จุดเดียวบนหน้า (ปาก/แก้ม/ตา)" ไม่ล็อกกรอบตามหมวด
#   ⇒ เพิ่มบรรทัดกรอบตาม pCat ต่อจาก "สินค้า: …" ทุก op บอร์ด (เฉพาะโหมดโคลสอัพมาโคร) · รันซ้ำได้
#   ใช้: python3 scripts/beauty-r4c-board.py [beauty-dev.json|beauty-public.json]
import json, os, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PATH = os.path.join(ROOT, sys.argv[1] if len(sys.argv) > 1 else 'beauty-dev.json')
d = json.load(open(PATH, encoding='utf-8'))
MAC = {"op": "eq", "a": "{values.svChar}", "b": "โคลสอัพมาโคร เจาะเฉพาะจุดบนใบหน้า"}
def cat(*vals): return {"op": "or", "list": [{"op": "eq", "a": "{item.pCat}", "b": v} for v in vals]}
NEW = {"op": "block", "sep": "", "_r4c": 1, "parts": [
  {"when": {"op": "and", "list": [MAC, cat("lip product, focus on lips")]},
   "value": "\nกรอบทุกช่อง รวมฉากสุดท้าย: ริมฝีปากถึงคาง ห้ามเห็นตาและจมูก"},
  {"when": {"op": "and", "list": [MAC, cat("serum or cream, focus on cheek skin", "powder, cushion or foundation, focus on cheek skin")]},
   "value": "\nกรอบทุกช่อง รวมฉากสุดท้าย: แก้มข้างเดียว ปลายจมูกถึงกราม ห้ามเห็นตาและคิ้ว (ตัดเหนือโหนกแก้ม)"},
  {"when": {"op": "and", "list": [MAC, cat("eye, brow or mascara product, focus on eye and brow")]},
   "value": "\nกรอบทุกช่อง รวมฉากสุดท้าย: ตาและคิ้วข้างเดียว คิ้วถึงโหนกแก้ม ห้ามเห็นปากและจมูก"},
]}
n = 0
def walk(o):
    global n
    if isinstance(o, dict):
        for v in o.values(): walk(v)
    elif isinstance(o, list):
        for i, x in enumerate(o):
            if isinstance(x, dict) and x.get('op') == 'block' and any(isinstance(p, dict) and p.get('value') == "\nสินค้า: {item.pCat}" for p in x.get('parts', [])):
                if not (i + 1 < len(o) and isinstance(o[i+1], dict) and o[i+1].get('_r4c')):
                    o.insert(i + 1, json.loads(json.dumps(NEW))); n += 1
                return
        for x in o: walk(x)
for op in d['ops']:
    if op.get('type') == 'image' and 'สตอรีบอร์ด' in json.dumps(op.get('prompt'), ensure_ascii=False):
        walk(op['prompt']); print('op', op['id'])
json.dump(d, open(PATH, 'w', encoding='utf-8'), ensure_ascii=False)
print('ok', PATH, 'แทรก', n)

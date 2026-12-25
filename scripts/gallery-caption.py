#!/usr/bin/env python3
# บิวตี้ · ขายดุ · โชว์ฮาว (มินิมอลใช้ minimal-v73): กล่องแคปชัน + แฮชแท็กใต้คลิปในหน้าคลัง (ทีมแจ้ง 25 ธ.ค. ว่าแคปชันหาย)
# ต้นเหตุ: กล่องแคปชันมีที่เดียวคือหน้าผลิตมุมมองการ์ด · โหมดออโต้ (ค่าเริ่ม) เปิดเป็นมุมมองตาราง และหน้าคลังไม่มีกล่องนี้
# ใช้: gallery-caption.py <config.json> [--allow-public] · รันซ้ำได้ · แตะแค่การ์ดในหน้าคลัง
import copy, json, sys

args = [a for a in sys.argv[1:] if not a.startswith('--')]
path = args[0]
if 'public' in path.split('/')[-1] and '--allow-public' not in sys.argv:
    sys.exit('🔴 ไฟล์ตัวขาย ต้องใส่ --allow-public')
raw = open(path, encoding='utf-8').read()
d = json.loads(raw)
FMT = [f for f in ((i, e) for i in (None, 1, 2) for e in ('', '\n')) if json.dumps(d, ensure_ascii=False, indent=f[0]) + f[1] == raw]
if not FMT:
    sys.exit('🔴 รูปแบบไฟล์ไม่ตรง จะทำให้ต่างทั้งไฟล์')
before = copy.deepcopy(d)

BOX = {
    "el": "box",
    "when": "item.caption!=",
    "className": "mt-2 flex-1 flex flex-col gap-1.5 rounded-2xl border border-[var(--ev-border)] bg-[var(--ev-surface)] p-2.5 @[420px]:p-3",
    "card": [
        {"el": "text", "value": "{item.caption}",
         "className": "!text-[13px] !text-[var(--ev-text)] leading-relaxed whitespace-pre-line break-words"},
        {"el": "text", "value": "{item.hashtags}", "when": "item.hashtags!=",
         "className": "!text-[12.5px] leading-relaxed font-bold !text-[var(--ev-accent)] break-words"},
        {"el": "copy-button", "value": "{item.caption}\n\n{item.hashtags}", "label": "คัดลอกแคปชัน",
         "icon": "content_copy", "variant": "ghost",
         "className": "w-full mt-auto justify-center !min-h-[48px] @[420px]:!min-h-0 @[420px]:!h-10 !rounded-xl !text-[13px] !px-2 font-bold whitespace-nowrap border border-[var(--ev-border)] !bg-[var(--ev-bg)]"},
    ],
}


def gallery(o):
    """repeat ของ tasks ที่แสดงเฉพาะคลิปที่มีวิดีโอ = การ์ดหน้าคลัง"""
    if isinstance(o, dict):
        if o.get('el') == 'repeat' and o.get('coll') == 'tasks' and o.get('where') == 'slots.video!=':
            yield o
        for v in o.values():
            yield from gallery(v)
    elif isinstance(o, list):
        for v in o:
            yield from gallery(v)


g = list(gallery(d['phases']))
if len(g) != 1 or len(g[0]['card']) != 1:
    sys.exit('🔴 หาการ์ดหน้าคลังไม่ได้พอดี 1 ที่')


# ปุ่มเลือกและป้ายชื่อเกาะขอบการ์ดด้วย absolute ⇒ ห่อส่วนคลิปไว้ในกล่องของตัวเอง แล้ววางแคปชันใต้กล่องนั้น
outer = g[0]['card'][0]
if outer.get('className') == 'relative group flex flex-col':
    g[0]['card'][0] = {"el": "box", "className": "flex flex-col h-full", "card": [outer, BOX]}
elif outer.get('className') == 'flex flex-col h-full':
    outer['card'][1] = BOX
else:
    sys.exit('🔴 โครงการ์ดคลังไม่ตรงที่รู้จัก')

chk = copy.deepcopy(d)
bg, cg = list(gallery(before['phases']))[0], list(gallery(chk['phases']))[0]
for r in (bg, cg):
    if r['card'][0]['className'] == 'flex flex-col h-full':
        r['card'][0] = r['card'][0]['card'][0]
if chk != before:
    sys.exit('🔴 มีส่วนอื่นเปลี่ยน')
open(path, 'w', encoding='utf-8').write(json.dumps(d, ensure_ascii=False, indent=FMT[0][0]) + FMT[0][1])
print('✅ มีกล่องแคปชันในหน้าคลังแล้ว:', path)

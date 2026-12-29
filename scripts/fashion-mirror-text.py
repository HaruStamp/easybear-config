#!/usr/bin/env python3
"""fashion: เซลฟี่หน้ากระจก ตัวหนังสือบนเสื้อกลับด้าน (พี่หมีแจ้ง 29 ธ.ค. · ลูกค้าโพสต์แล้วโดนแจ้งละเมิด)
ต้นเหตุ: คำสั่งภาพเปิดบอกว่า "the photo IS the reflection" ⇒ โมเดลกลับด้านแบบกระจกจริง แล้ววิดีโอต่อจากภาพนั้น (startFrame)
แก้: คงท่าเซลฟี่หน้ากระจก แต่สั่งว่าภาพกลับด้านคืนแล้ว ตัวหนังสืออ่านซ้ายไปขวาตรงรูปสินค้า · แก้ 3 ชุด (บท ภาพเปิด วิดีโอ) เฉพาะ mirror
ใช้: python3 scripts/fashion-mirror-text.py fashion-dev.json fashion-public.json  (รันซ้ำได้)
"""
import json, sys

FIX = [
 # บท
 ("we see her reflection head-to-toe, like a real seller's OOTD video.",
  "we see her head-to-toe like a real seller's OOTD video, un-mirrored (never write \"reflection\")."),
 ("She talks to the reflection the whole time.", "She talks to the mirror the whole time."),
 # ภาพเปิด
 ("mirror selfie: the photo IS the reflection in a full-length mirror — the model holds a smartphone in one hand (phone visible in the reflection), full body head-to-toe visible, relaxed natural stance",
  "mirror-selfie look, already un-mirrored: the model faces us holding a smartphone in one hand (phone visible), full body head-to-toe visible, relaxed natural stance. Any lettering, numbers or print on the garment is kept and reads normally left-to-right, exactly as in the garment photo — never reversed or mirror-written; chest prints, pockets and buttons stay on the same side of the picture as in the garment photo"),
 # วิดีโอ
 ("mirror selfie: we see the model's reflection in a full-length mirror; she holds a smartphone in one hand (visible in the reflection, natural slight hand-held shake);",
  "mirror selfie, un-mirrored: she faces us, phone in one hand (slight hand-held shake); garment lettering reads left-to-right as in the opening frame, never flipped;"),
]


def apply(c):
    n = [0] * len(FIX)
    def w(o):
        if isinstance(o, str):
            for i, (a, b) in enumerate(FIX):
                if a in o: o = o.replace(a, b); n[i] += 1
            return o
        if isinstance(o, dict): return {k: w(v) for k, v in o.items()}
        if isinstance(o, list): return [w(v) for v in o]
        return o
    return w(c), n


if __name__ == '__main__':
    for P in sys.argv[1:]:
        raw = open(P, encoding='utf-8').read()
        c, n = apply(json.loads(raw))
        out = json.dumps(c, ensure_ascii=False, indent=1) + ('\n' if raw.endswith('\n') else '')
        open(P, 'w', encoding='utf-8').write(out)
        print(P, 'แก้', n, 'จุด')

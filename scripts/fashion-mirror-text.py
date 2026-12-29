#!/usr/bin/env python3
"""fashion: เซลฟี่หน้ากระจก ตัวหนังสือบนเสื้อกลับด้าน (พี่หมีแจ้ง 29 ธ.ค. · ลูกค้าโพสต์แล้วโดนแจ้งละเมิด)
ต้นเหตุ: คำว่า mirror/reflection ในคำสั่ง ⇒ โมเดลกลับด้านทั้งภาพ แล้ววิดีโอต่อจากภาพนั้น (startFrame)
ลองแล้วไม่ได้ผล: คงคำว่า mirror แล้วสั่งห้ามกลับด้าน (un-mirrored, reads left-to-right) = ยังกลับ 4/4 ใบ (c91cf3d)
แก้: เอากระจกออกจากคำสั่ง (บท ภาพเปิด วิดีโอ คำบรรยายห้อง) คงท่าชูมือถือเซลฟี่ OOTD หันหากล้อง · ค่า mirror และชื่อบนจอเหมือนเดิม
ใช้: python3 scripts/fashion-mirror-text.py fashion-dev.json fashion-public.json  (รันซ้ำได้ · รับไฟล์ก่อนแก้เท่านั้น)
"""
import json, os, sys

FRAME = " She stands right behind a tall slim freestanding full-length frame, its edges framing her whole body." if os.environ.get('FRAME') else ""
FIX = [
 # บท
 ("MIRROR SELFIE — ONE continuous take", "OOTD PHONE POSE — ONE continuous take"),
 ("The model stands in front of a full-length mirror holding a smartphone; we see her reflection head-to-toe, like a real seller's OOTD video.",
  "The model faces the camera, smartphone raised in one hand with its back camera toward us, head-to-toe, like a real seller's OOTD video."),
 ("She talks to the reflection the whole time.", "She talks to the camera the whole time."),
 (" If the chosen place has no mirror, put a full-length standing mirror in it.", " No place given = tidy bedroom or dressing room. In sNen / camN never write selfie, mirror or reflection."),
 # ภาพเปิด
 ("mirror selfie: the photo IS the reflection in a full-length mirror — the model holds a smartphone in one hand (phone visible in the reflection), full body head-to-toe visible, relaxed natural stance",
  "straight-on photo taken by a friend standing in front of her: the model faces the camera in an OOTD pose, her own smartphone raised in one hand with its back camera lenses toward us, the phone never covering the garment print; full body head-to-toe visible, relaxed natural stance." + FRAME + " The front of the garment looks exactly like the garment photo: same lettering, readable left to right, every print, pocket and button on the same side of the picture"),
 # วิดีโอ
 ("mirror selfie: we see the model's reflection in a full-length mirror; she holds a smartphone in one hand (visible in the reflection, natural slight hand-held shake);",
  "OOTD phone pose: she faces the camera, smartphone raised in one hand (slight hand-held shake); lettering on the garment stays exactly as in the opening frame;"),
 # เห็นหน้า / ซ่อนหน้า
 ("her face stays fully visible in the reflection.", "her face stays fully visible."),
 ("in front of her face, covering it in the reflection.", "in front of her face, covering it."),
 # ห้อง (กระจกในฉากสะท้อนตัวหนังสือกลับด้านได้ทุกแบบคลิป)
 ("a bright walk-in dressing room with neat clothes rails and a full-length mirror", "a bright walk-in dressing room with neat clothes rails"),
 ("a bright minimal bedroom with a white bed, plants and a full-length standing mirror", "a bright minimal bedroom with a white bed and plants"),
 ("rails, soft shop lights and a fitting-room mirror", "rails, soft shop lights and a fitting-room curtain"),
 ("a big window, neutral tones and a full-length mirror", "a big window and neutral tones"),
 ("exposed brick walls, big windows and a full-length mirror", "exposed brick walls and big windows"),
 ("a round arch and a full-length mirror", "a round arch"),
 ("soft beige tones, arched windows and a full-length mirror", "soft beige tones and arched windows"),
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

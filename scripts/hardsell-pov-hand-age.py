#!/usr/bin/env python3
# 2026-12-06 metabear + VC-5617 (พี่หมีแจ้ง): โหมดมือ POV ได้มือผู้สูงวัยบ่อย — คำสั่งไม่บอกวัยมือ
# ⇒ เติมวัย/ผิวมือท้าย tplScene + tplSceneEN ของ ugc-hand · ใช้: python3 scripts/hardsell-pov-hand-age.py hardsell-dev.json [hardsell-public.json]
import json, sys
ADD_IMG = " The hands belong to a young Thai adult in their twenties: smooth, firm, even-toned skin, no wrinkles, no age spots, no prominent veins, neat short nails."
ADD_VID = " Hands: young Thai adult in their twenties, smooth youthful skin, no wrinkles or age spots."
for p in sys.argv[1:]:
    raw = open(p, encoding='utf-8').read(); c = json.loads(raw); L = c['lookups']
    for t, add in (('tplScene', ADD_IMG), ('tplSceneEN', ADD_VID)):
        if add.strip() not in L[t]['ugc-hand']: L[t]['ugc-hand'] = L[t]['ugc-hand'].rstrip() + add
    ind = 1 if raw.startswith('{\n "') else (2 if raw.startswith('{\n  "') else None)
    out = json.dumps(c, ensure_ascii=False, indent=ind) + ('\n' if raw.endswith('\n') else '')
    open(p, 'w', encoding='utf-8').write(out); print('ok', p)

#!/usr/bin/env python3
"""วิดีโอสั่งครั้งเดียว ไม่สั่งซ้ำเอง (ใบ my2hfuhxgklh · 25 ธ.ค. 2569)

เหตุ: แอปเลิกรอแล้วสั่งสร้างใหม่ ทั้งที่งานเดิมใน Flow ยังเดินอยู่ = เสี่ยงใช้เครดิตซ้ำ
ทำ:   1) op วิดีโอทุกตัว maxAttempts = 1 (ภาพและบทยังลองใหม่ตามค่ากลาง 3)
      2) ข้อความตอนวิดีโอไม่สำเร็จ บอกให้ดูคลังใน Flow ก่อนกดลองใหม่
แตะเฉพาะ 2 อย่างนี้ รันซ้ำได้ (ครั้งที่สองไม่เปลี่ยนอะไร)
ใช้: python3 scripts/video-once.py [แอป-dev|แอป-public ...]   ไม่ใส่ = ครบ 16 ไฟล์
"""
import json, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
APPS = 'minimal hardsell showhow podcast fashion petdance parody beauty'.split()
NVID = dict(minimal=3, hardsell=2, showhow=6, podcast=6, fashion=6, petdance=6, parody=6, beauty=3)

KIND = '{item.meta.errorKind}'
OLD_BTN = 'สร้างวิดีโอไม่สำเร็จ — กดลองใหม่'
NEW_BTN = 'สร้างวิดีโอไม่สำเร็จ · ดูคลังใน Flow ก่อน คลิปอาจเสร็จแล้ว ถ้าไม่มีค่อยกดลองใหม่'
TIMEOUT = 'ดูคลังใน Flow ก่อน คลิปอาจเสร็จแล้ว ถ้าไม่มีค่อยกดลองใหม่ · ถ้า Flow แจ้งว่าติดเงื่อนไข ให้เปลี่ยนรูปตั้งต้น'
HINT = 'ดูคลังใน Flow ก่อนกดลองใหม่ คลิปอาจเสร็จแล้ว · '

is_ = lambda k: {'op': 'eq', 'a': KIND, 'b': k}
# Flow ไม่รับงานตั้งแต่แรก หรือยังไม่ได้สั่ง = ไม่มีคลิปให้ไปดู คงข้อความเดิม
NOCLIP = {'op': 'or', 'list': [is_('noretry'), is_('policy'), is_('unusual'), is_('skipped')]}
not_ = lambda x: {'op': 'not', 'a': x}


def block(*parts):
    return {'op': 'block', 'sep': '', 'parts': [{'when': w, 'value': v} for w, v in parts]}


ERR_VALUE = block(
    (is_('timeout'), TIMEOUT),
    ({'op': 'and', 'list': [not_(is_('timeout')), not_(NOCLIP)]}, {'op': 'concat', 'parts': [HINT, '{item.meta.error}']}),
    (NOCLIP, '{item.meta.error}'),
)
BTN_VALUE = block((NOCLIP, OLD_BTN), (not_(NOCLIP), NEW_BTN))


def walk(o):
    if isinstance(o, dict):
        yield o
        for v in o.values():
            yield from walk(v)
    elif isinstance(o, list):
        for v in o:
            yield from walk(v)


def dump(d, src):
    for kw in (dict(indent=1), dict(indent=2), dict(separators=(',', ':')), dict()):
        for tail in ('', '\n'):
            if json.dumps(json.loads(src), ensure_ascii=False, **kw) + tail == src:
                return json.dumps(d, ensure_ascii=False, **kw) + tail
    raise SystemExit('รูปแบบไฟล์ไม่ตรงแบบที่รู้จัก หยุดไว้ก่อน')


def patch(name):
    app = name.rsplit('-', 1)[0]
    p = ROOT / f'{name}.json'
    src = p.read_text(encoding='utf8')
    d = json.loads(src)
    vids = [o for o in d['ops'] if o.get('type') == 'video']
    assert len(vids) == NVID[app], f'{name}: op วิดีโอ {len(vids)} ตัว คาด {NVID[app]}'
    for o in vids:
        o['maxAttempts'] = 1
    err = btn = 0
    for o in walk(d['phases']):
        card = o.get('card')
        if isinstance(card, list) and any(isinstance(c, dict) and c.get('value') == 'สร้างวิดีโอไม่สำเร็จ' for c in card):
            for c in card:
                if isinstance(c, dict) and c.get('value') in ('{item.meta.error}', ERR_VALUE):
                    c['value'] = ERR_VALUE; err += 1
        if o.get('el') == 'text' and o.get('value') in (OLD_BTN, BTN_VALUE):
            o['value'] = BTN_VALUE; btn += 1
    assert err == 1 and btn >= 1, f'{name}: ข้อความ error {err} ปุ่ม {btn}'
    out = dump(d, src)
    if out != src:
        p.write_text(out, encoding='utf8')
    print(f'{name}: วิดีโอ {len(vids)} · ข้อความ {err}+{btn} · {"เปลี่ยน" if out != src else "เหมือนเดิม"}')


for n in sys.argv[1:] or [f'{a}-{v}' for a in APPS for v in ('dev', 'public')]:
    patch(n)

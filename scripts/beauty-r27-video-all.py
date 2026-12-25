#!/usr/bin/env python3
"""บิวตี้ r27 (25 ธ.ค. · หัวหน้าแผนก my2xdo14vl20) · รันหลัง r26 · รันซ้ำได้ · public ต้องใส่ --allow-public
มีคลิปพัก (รอบทใหม่) แล้วปุ่ม Gen วิดีโอทั้งหมดไม่โผล่ → โผล่เมื่อคลิปที่ไม่ได้พักมีภาพครบ
จำนวนบนปุ่มรวม (วิดีโอ · ภาพ · ลองใหม่ที่พลาด) นับเฉพาะคลิปที่จะสร้างจริง · ไม่มีคลิปพัก = เหมือนเดิมทุกอย่าง"""
import copy, json, sys
GOOD = 'badChar!={values.svChar}'
def cnt(slot=None, w=None): return {'op': 'count', 'from': 'tasks', **({'where': w} if w else {}), **({'slot': slot} if slot else {})}
def left(slot, w=None): return {'op': 'sub', 'a': cnt(None, w), 'b': cnt(slot, w)}
def some(slot): return {'op': 'gt', 'a': left(slot, GOOD), 'b': 0}
ALLBOARD = {'op': 'eq', 'a': cnt('board'), 'b': cnt()}
IMG, VID = ['btBoard3', 'btBoard2', 'btBoard', 'btFrame'], ['btVideo3', 'btVideo2', 'btVideo']


def main(p):
    raw = open(p, encoding='utf-8').read(); c = json.loads(raw); nl = '\n' if raw.endswith('\n') else ''; hit = {'vid': 0, 'img': 0, 'retry': 0}
    assert 'คลิปที่เหลือรอบทใหม่' in raw, 'ต้องรัน r26 ก่อน'
    assert json.dumps(c, ensure_ascii=False) == raw.rstrip('\n'), 'รูปแบบไฟล์ไม่ตรง'
    def label(e, old, new):
        ps = e['label']['parts']; i = [k for k, x in enumerate(ps) if x == old]
        if not i: return False
        assert len(i) == 1; ps[i[0]] = new; return True
    def walk(o):
        if isinstance(o, dict):
            if o.get('el') == 'gen-phase':
                if o.get('ops') == VID and label(o, left('video'), left('video', GOOD)):
                    w = o['when']['list']; k = [i for i, x in enumerate(w) if x == ALLBOARD]; assert len(k) == 1
                    w[k[0]] = {'op': 'not', 'a': some('board')}; w.append(some('video')); hit['vid'] += 1
                elif o.get('ops') == IMG and label(o, left('board'), {'op': 'cond', 'when': some('board'), 'then': left('board', GOOD), 'else': left('board')}): hit['img'] += 1
                elif o.get('ops') == IMG + VID and label(o, left('video'), left('video', GOOD)): hit['retry'] += 1
            for v in list(o.values()): walk(v)
        elif isinstance(o, list):
            for v in o: walk(v)
    walk(c['phases'])
    if hit == {'vid': 0, 'img': 0, 'retry': 0}: print(p, 'ทำไปแล้ว'); return
    assert hit == {'vid': 1, 'img': 1, 'retry': 2}, hit
    open(p, 'w', encoding='utf-8').write(json.dumps(c, ensure_ascii=False) + nl); print(p, 'แก้แล้ว', hit)


if __name__ == '__main__':
    for p in [a for a in sys.argv[1:] if not a.startswith('--')]:
        if 'public' in p and '--allow-public' not in sys.argv: sys.exit('ตัวขายต้องใส่ --allow-public หลังหัวหน้าแผนกผ่าน')
        main(p)

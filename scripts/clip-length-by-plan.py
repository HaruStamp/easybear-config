#!/usr/bin/env python3
"""คลิปยาวตามบทที่วางไว้ ไม่ใช่ตามปุ่มความยาวบนจอ (VC-7780 · my58284g9mj0) · รันซ้ำได้
ทุกจุดที่อยู่ในบริบทของคลิป (repeat/pluck/op ของ tasks) เลิกอ่าน values.svSec · ดูจากฉาก sNen ที่มีจริงในคลิปนั้น
จุดที่วางบทใหม่ (products) ยังอ่านปุ่มเหมือนเดิม · เพิ่มบรรทัดบอกความยาวจริง+เครดิตที่เหลือเหนือปุ่มผลิต"""
import json, re, sys, os
ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..')
APPS = {'showhow': 6, 'petdance': 6, 'parody': 6, 'minimal': 3, 'beauty': 3}
SV = '{values.svSec}'
def F(n): return '{item.fields.s%den}' % n
def has(n): return {'op': 'not', 'a': {'op': 'eq', 'a': F(n), 'b': ''}}
CUT = '{item.fields.cut}'   # ลูกค้ากดข้าม: หยุดที่กี่วินาที (ว่าง = ทำตามบท)
def nocut(): return {'op': 'eq', 'a': CUT, 'b': ''}
def longer(sec):
    """คลิปนี้ต้องยาวเกิน sec วิไหม = บทมีฉากถึง และลูกค้าไม่ได้กดข้ามไว้ก่อนถึง"""
    return {'op': 'and', 'list': [has(sec // 2 + 1), {'op': 'or', 'list': [nocut(), {'op': 'gt', 'a': CUT, 'b': str(sec)}]}]}
def LEN(segs):
    e = '10'
    for k in range(2, segs + 1): e = {'op': 'cond', 'when': longer((k - 1) * 10), 'then': str(k * 10), 'else': e}
    return e
def fix(o, segs):
    if isinstance(o, list): return [fix(x, segs) for x in o]
    if isinstance(o, str):
        m = re.fullmatch(r'values\.svSec>(\d+)', o)
        if m: return longer(int(m[1]))
        if o == SV: return LEN(segs)
        if SV in o:
            a, b = o.split(SV); return {'op': 'concat', 'parts': [x for x in (a, LEN(segs), b) if x != '']}
        return o
    if isinstance(o, dict):
        if o.get('a') == SV and str(o.get('b', '')).isdigit():
            n = int(o['b'])
            if n % 10 == 0 and 10 <= n < segs * 10:
                if o['op'] == 'gt': return longer(n)
                if o['op'] == 'lte': return {'op': 'not', 'a': longer(n)}
            if o['op'] == 'eq' and n == 10: return {'op': 'not', 'a': longer(10)}
        return {k: fix(v, segs) for k, v in o.items()}
    return o
def walk(o, segs):
    """หน้าจอ: เปลี่ยนเฉพาะเนื้อในการ์ดคลิป"""
    if isinstance(o, list): return [walk(x, segs) for x in o]
    if isinstance(o, dict):
        if o.get('el') == 'repeat' and o.get('coll') == 'tasks': return {k: (fix(v, segs) if k == 'card' else walk(v, segs)) for k, v in o.items()}
        if o.get('op') == 'pluck' and o.get('from') == 'tasks': return {k: (fix(v, segs) if k == 'tpl' else walk(v, segs)) for k, v in o.items()}
        return {k: walk(v, segs) for k, v in o.items()}
    return o
def gate(o):
    """ประตูของ op (ไม่มีคลิปในมือ): เปิดเมื่อปุ่มยาวพอ หรือมีคลิปที่บทยาวพอ"""
    if isinstance(o, list): return [gate(x) for x in o]
    m = re.fullmatch(r'values\.svSec>(\d+)', o) if isinstance(o, str) else None
    n = int(m[1]) if m else int(o['b']) if isinstance(o, dict) and o.get('op') == 'gt' and o.get('a') == SV else 0
    if n: return {'op': 'or', 'list': [{'op': 'gt', 'a': SV, 'b': str(n)}, {'op': 'gt', 'a': {'op': 'count', 'from': 'tasks', 'where': 's%den!=' % (n // 2 + 1)}, 'b': 0}]}
    return {k: gate(v) for k, v in o.items()} if isinstance(o, dict) else o
def slot(k): return 'video' + (str(k) if k > 1 else '')
def empty(k): return {'op': 'and', 'list': [{'op': 'eq', 'a': '{item.slots.%s.%s}' % (slot(k), f), 'b': ''} for f in ('base64', 'mediaId')]}
def cnt(cond): return {'op': 'listLen', 'value': {'op': 'pluck', 'from': 'tasks', 'sep': ',', 'tpl': {'op': 'block', 'parts': [{'when': cond, 'value': 'x'}]}}}
def add(xs):
    e = xs[0]
    for x in xs[1:]: e = {'op': 'add', 'a': e, 'b': x}
    return e
# บิวตี้: คลิปที่รอบทใหม่ (badChar ตรงกับคนที่เลือก) แอปไม่ทำอยู่แล้ว จึงไม่นับเครดิต
READY = []
def left(segs): return add([cnt({'op': 'and', 'list': READY + ([longer((k - 1) * 10)] if k > 1 else []) + [empty(k)]}) for k in range(1, segs + 1)])
def anyLeft(segs, frm=1): return {'op': 'or', 'list': [{'op': 'and', 'list': ([longer((k - 1) * 10)] if k > 1 else []) + [empty(k)]} for k in range(frm, segs + 1)]}
def oddWhen(segs): return {'op': 'and', 'list': READY + [anyLeft(segs), {'op': 'not', 'a': {'op': 'eq', 'a': LEN(segs), 'b': SV}}]}
def odd(segs): return cnt(oddWhen(segs))
def old(segs): return cnt({'op': 'and', 'list': READY + [{'op': 'not', 'a': empty(1)}, anyLeft(segs, 2)]})   # มีช่วงแรกแล้วแต่ช่วงหลังขาด
def cutAt(segs):
    """ค่าที่ปุ่มข้ามเขียน: ความยาวที่ทำเสร็จต่อเนื่องจากช่วงแรก · คลิปที่ครบหรือยังไม่เริ่ม = ไม่แตะ"""
    e = CUT
    for k in range(segs, 1, -1): e = {'op': 'cond', 'when': {'op': 'and', 'list': [longer((k - 1) * 10), empty(k)]}, 'then': str((k - 1) * 10), 'else': e}
    return {'op': 'cond', 'when': {'op': 'or', 'list': [empty(1)] + [{'op': 'not', 'a': x} for x in READY]}, 'then': CUT, 'else': e}
def keepCut(segs, tid, s1):
    """จัดคิวซ้ำเขียนทับคลิปเดิมทั้งใบ: บทเดิม = จำว่าข้ามไว้ · บทใหม่ = เริ่มใหม่"""
    mark = lambda i, a, c: {'op': 'concat', 'parts': ['[', i, '¦', a, '¦', c, ']']}
    seen = {'op': 'pluck', 'from': 'tasks', 'sep': ' ', 'tpl': mark('{item.id}', '{item.fields.s1en}', CUT)}
    e = ''
    for n in range(10, segs * 10, 10): e = {'op': 'cond', 'when': {'op': 'contains', 'a': seen, 'b': mark(tid, s1, str(n))}, 'then': str(n), 'else': e}
    return e
IDLE = {'op': 'not', 'a': {'op': 'or', 'list': [{'op': 'eq', 'a': '{values.__runState}', 'b': s} for s in ('running', 'cooldown', 'retrying')]}}
def cost(app, segs):
    """เครดิตของช่วงที่ยังไม่ได้ทำ · ราคาต่อช่วงชุดเดียวกับหน้าตั้งค่า · เพ็ทแดนซ์ใช้ 360p ได้เฉพาะคลิป 10 วิ"""
    omni = {'op': 'contains', 'a': '{values.svModel}', 'b': 'Omni'}
    hi = {'op': 'cond', 'when': omni, 'then': 30, 'else': 15}
    p = {'op': 'cond', 'when': {'op': 'eq', 'a': '{values.svRes}', 'b': '360p'}, 'then': {'op': 'cond', 'when': omni, 'then': 10, 'else': 7}, 'else': hi}
    if app != 'petdance': return {'op': 'mul', 'a': p, 'b': left(segs)}
    short = cnt({'op': 'and', 'list': [{'op': 'not', 'a': longer(10)}, empty(1)]})
    return {'op': 'add', 'a': {'op': 'mul', 'a': p, 'b': short}, 'b': {'op': 'mul', 'a': hi, 'b': {'op': 'sub', 'a': left(segs), 'b': short}}}
def byLen(n, segs):
    c = cnt({'op': 'and', 'list': READY + [anyLeft(segs), {'op': 'eq', 'a': LEN(segs), 'b': str(n)}]})
    return {'op': 'cond', 'when': {'op': 'and', 'list': [{'op': 'not', 'a': {'op': 'eq', 'a': SV, 'b': str(n)}}, {'op': 'gt', 'a': c, 'b': 0}]}, 'then': {'op': 'concat', 'parts': [' ยาว %d วิ ' % n, c, ' คลิป']}, 'else': ''}
BTN = 'self-start justify-center !min-h-[48px] !rounded-xl !text-[14px] font-bold'
def notes(app, segs):
    cls = '!text-[14px] leading-snug '
    some = {'op': 'gt', 'a': {'op': 'count', 'from': 'tasks'}, 'b': 0}
    left_ = left(segs)
    return [
        {'el': 'text', 'id': 'lenCredit', 'className': cls + '!text-[var(--ev-text)]', 'when': {'op': 'and', 'list': [IDLE, some, {'op': 'gt', 'a': left_, 'b': 0}]},
         'value': {'op': 'concat', 'parts': ['วิดีโอที่ยังไม่ได้ทำ ', left_, ' ช่วง ช่วงละ 10 วิ · ใช้ราว ', {'op': 'round', 'value': cost(app, segs)}, ' เครดิต']}},
        {'el': 'text', 'id': 'lenOdd', 'className': cls + '!text-[var(--ev-warn-text,var(--ev-text))] font-semibold', 'when': {'op': 'and', 'list': [IDLE, some, {'op': 'gt', 'a': odd(segs), 'b': 0}]},
         'value': {'op': 'concat', 'parts': ['บทไม่ตรงกับปุ่ม ', SV, ' วิ:'] + [byLen(n, segs) for n in range(10, segs * 10 + 1, 10)] + [' · แอปทำตามความยาวของบท ถ้าอยากเปลี่ยน กดคิดบทใหม่ก่อนทำวิดีโอ']}},
        {'el': 'text', 'id': 'lenOld', 'className': cls + '!text-[var(--ev-text)]', 'when': {'op': 'and', 'list': [IDLE, {'op': 'gt', 'a': old(segs), 'b': 0}]},
         'value': {'op': 'concat', 'parts': ['รวมคลิปเก่าที่ยังไม่ครบ ', old(segs), ' คลิป · พอใจแล้วไม่ต้องทำต่อ กดข้ามได้ คลิปเดิมไม่หาย']}},
        {'el': 'button', 'id': 'lenSkip', 'action': 'set-all', 'coll': 'tasks', 'field': 'cut', 'value': cutAt(segs), 'icon': 'skip_next', 'variant': 'ghost', 'className': BTN, 'when': {'op': 'and', 'list': [IDLE, {'op': 'gt', 'a': old(segs), 'b': 0}]},
         'label': {'op': 'concat', 'parts': ['ข้ามคลิปเก่า ', old(segs), ' คลิป']}},
        {'el': 'button', 'id': 'lenBack', 'action': 'set-all', 'coll': 'tasks', 'field': 'cut', 'value': '', 'icon': 'undo', 'variant': 'ghost', 'className': BTN, 'when': {'op': 'and', 'list': [IDLE, {'op': 'gt', 'a': {'op': 'count', 'from': 'tasks', 'where': 'cut!='}, 'b': 0}]},
         'label': {'op': 'concat', 'parts': ['ทำต่อ ', {'op': 'count', 'from': 'tasks', 'where': 'cut!='}, ' คลิปที่ข้ามไว้']}},
    ]
def panels(c):
    """ป้าย "N วิ / คลิป" นอกการ์ดคลิป → [(สายพ่อแม่, ป้าย)]"""
    hit = []
    def w(o, chain):
        if isinstance(o, dict):
            if o.get('el') == 'repeat' and o.get('coll') == 'tasks': return
            if o.get('el') == 'text' and 'lenSecs' in json.dumps(o.get('value')): hit.append((chain, o))
            for v in o.values(): w(v, chain + [o])
        elif isinstance(o, list):
            for x in o: w(x, chain)
    for i, f in enumerate(c['phases'][0]['form']): w(f, [i])
    return hit
def run(path, app, segs):
    raw = open(path, encoding='utf8').read(); c = json.loads(raw)
    if '"lenCredit"' in raw: return False
    ind = next(i for i in (1, 2, None) if json.dumps(c, ensure_ascii=False, indent=i) == raw.rstrip('\n'))
    READY[:] = [{'op': 'not', 'a': {'op': 'eq', 'a': '{item.fields.badChar}', 'b': '{values.svChar}'}}] if app == 'beauty' else []
    c['phases'] = walk(c['phases'], segs)
    for o in c['ops']:
        if o.get('over') != 'tasks': continue
        for k in list(o):
            if k != 'when': o[k] = fix(o[k], segs)
        if 'when' in o: o['when'] = gate(o['when'])
        m = re.fullmatch(r'(?:board|video)(\d+)', str(o.get('out')))
        if m:
            w = o.get('where'); o['where'] = (w if isinstance(w, list) else [w] if w else []) + ['cut!=%d' % n for n in range(10, int(m[1]) * 10 - 9, 10)]
    c['collections']['tasks']['fields'].append('cut')
    q = [o['spawn'] for o in c['ops'] if (o.get('spawn') or {}).get('into') == 'tasks']; assert len(q) == 1
    q[0]['fields']['cut'] = keepCut(segs, q[0]['id'], q[0]['fields']['s1en'])
    hits = panels(c); main = [h for h in hits if h[0][0] == 3]; assert len(main) == 1, [h[0][0] for h in hits]
    box, row = main[0][0][-2:]; at = next(i for i, x in enumerate(box['card']) if x is row)
    box['card'][at + 1:at + 1] = notes(app, segs)
    for _, t in hits: t['value'] = {'op': 'cond', 'when': {'op': 'gt', 'a': odd(segs), 'b': 0}, 'then': 'ยาวตามบท', 'else': t['value']}
    open(path, 'w', encoding='utf8').write(json.dumps(c, ensure_ascii=False, indent=ind) + ('\n' if raw.endswith('\n') else ''))
    return True
if __name__ == '__main__':
    for a, s in APPS.items():
        for v in ('public', 'dev'): print(a, v, 'แก้แล้ว' if run(f'{ROOT}/{a}-{v}.json', a, s) else 'มีแล้ว ข้าม')

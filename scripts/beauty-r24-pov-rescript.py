#!/usr/bin/env python3
"""บิวตี้ r24 (25 ธ.ค. · หัวหน้าแผนกขอแก้ my2rrxjekvkd)
คิดบทตอนโคลสอัพ/เต็มหน้า แล้วสลับมาเห็นแค่มือ: ภาพเป็นหลังมือ แต่เสียงกับตัวหนังสือยังเป็นบทเก่า
แก้: จดในคลิปว่าบทนี้ใช้กับโหมดมือไม่ได้ (ไม่มีฉาก POV) → ไม่สั่งภาพ/วิดีโอ/ปก + แถบบอกเหตุพร้อมปุ่มคิดบทใหม่ (เดิมปุ่มนี้โผล่เฉพาะตอนบทล้ม)
รันหลัง r23 · รันซ้ำได้ · public ต้องใส่ --allow-public หลังหัวหน้าแผนกผ่าน"""
import copy, json, sys
H = 'เห็นแต่มือ ไม่เห็นหน้า'
N = range(1, 16)
NOPOV = {'op': 'not', 'a': {'op': 'contains', 'a': {'op': 'concat', 'parts': ['{item.fields.s%den} ' % k for k in N]}, 'b': 'POV'}}
GENS = ('btBoard3', 'btBoard2', 'btBoard', 'btFrame', 'btVideo3', 'btVideo2', 'btVideo', 'btCover')
BAD = 'badChar={values.svChar}'
def left(w): return {'op': 'gt', 'a': {'op': 'sub', 'a': {'op': 'count', 'from': 'tasks', 'where': w}, 'b': {'op': 'count', 'from': 'tasks', 'where': w, 'slot': 'video'}}, 'b': 0}
IDLE = {'op': 'not', 'a': {'op': 'or', 'list': [{'op': 'eq', 'a': '{values.__runState}', 'b': s} for s in ('running', 'cooldown', 'retrying')]}}
POVPLAN = {'op': 'contains', 'a': {'op': 'concat', 'parts': ['{item.data.plan.0.s%den} ' % k for k in N]}, 'b': 'POV'}   # สินค้านี้คิดบทมุมมือแล้ว
STOP = {'op': 'and', 'list': [left(BAD), {'op': 'not', 'a': left('badChar!={values.svChar}')}]}   # มีแต่คลิปที่บทใช้ไม่ได้
WHY = 'บทนี้คิดไว้สำหรับมุมอื่น กดคิดบทใหม่ก่อน'
BTN = 'w-full justify-center !min-h-[48px] !rounded-xl !text-[15px] @[640px]:!text-[14px] font-bold !bg-gradient-to-b !from-[#db4c86] !to-[#c03a70] !text-white'
def banner():
    return {'el': 'box', 'when': {'op': 'and', 'list': [IDLE, left(BAD)]}, 'className': 'flex flex-col gap-2.5 bg-amber-500/[0.07] border border-amber-500/25 rounded-2xl p-3 @[420px]:p-3.5', 'card': [
        {'el': 'text', 'value': 'สลับเป็นเห็นแค่มือแล้ว แต่บทเดิมยังพูดถึงมุมเก่า', 'className': '!text-[15px] font-bold leading-relaxed'},
        {'el': 'text', 'value': 'คิดบทใหม่ แล้วกดใช้บทใหม่ เสียงพากย์จะได้ตรงกับภาพ', 'className': '!text-[14px] opacity-70 leading-relaxed'},
        {'el': 'repeat', 'coll': 'products', 'card': [
            {'el': 'gen-button', 'op': 'btPlan', 'force': True, 'icon': 'psychology', 'variant': 'solid', 'className': BTN,
             'label': {'op': 'concat', 'parts': ['คิดบทใหม่ · ', '{item.name}']}, 'when': {'op': 'and', 'list': [left('badKey={item.id}|{values.svChar}'), {'op': 'not', 'a': POVPLAN}]}},
            {'el': 'gen-phase', 'ops': ['btPlan', 'btQueue', 'btClean'], 'perProduct': True, 'icon': 'playlist_add', 'variant': 'solid', 'className': BTN,
             'label': {'op': 'concat', 'parts': ['ใช้บทใหม่ · ', '{item.name}']}, 'when': {'op': 'and', 'list': [left('badKey={item.id}|{values.svChar}'), POVPLAN]}}]}]}


def main(p):
    raw = open(p, encoding='utf-8').read(); c = json.loads(raw); nl = '\n' if raw.endswith('\n') else ''; n = {}
    if '"badChar"' in raw: print(p, 'ทำไปแล้ว'); return
    assert 'FIRST-PERSON POV' in raw, 'ต้องรัน r23 ก่อน'
    assert json.dumps(c, ensure_ascii=False) == raw.rstrip('\n'), 'รูปแบบไฟล์ไม่ตรง'
    O = {o['id']: o for o in c['ops']}
    c['collections']['tasks']['fields'] += ['badChar', 'badKey', 'redraw']
    f = O['btQueue']['spawn']['fields']
    f['badChar'] = {'op': 'cond', 'when': copy.deepcopy(NOPOV), 'then': H, 'else': ''}
    f['badKey'] = {'op': 'cond', 'when': copy.deepcopy(NOPOV), 'then': '{item.fields.__parentId}|' + H, 'else': ''}
    # บอร์ดที่วาดจากบทเก่ามีหน้า และวิดีโอใช้บอร์ดเป็นภาพอ้างอิง ⇒ คลิปที่ยังไม่เสร็จต้องวาดบอร์ดใหม่
    f['redraw'] = {'op': 'cond', 'when': {'op': 'and', 'list': [{'op': 'gt', 'a': {'op': 'count', 'from': 'tasks', 'where': 'badKey={item.fields.__parentId}|' + H}, 'b': 0}, {'op': 'not', 'a': copy.deepcopy(NOPOV)}]}, 'then': '1', 'else': ''}
    for g in ('btVideo', 'btVideo2', 'btVideo3'):
        b = [x for x in O[g]['refs']['also'] if x.get('from') == 'tasks']; assert len(b) == 1 and 'when' not in b[0]
        b[0]['when'] = {'op': 'not', 'a': {'op': 'eq', 'a': '{item.redraw}', 'b': '1'}}
    for g in GENS:
        w = O[g].get('where'); O[g]['where'] = (w if isinstance(w, list) else [w] if w else []) + ['badChar!={values.svChar}']
    # ด่านในวงจรผลิต: คลิปที่ถูกกันต้องนับว่ายังไม่ครบ ไม่งั้นแอปข้ามสินค้านั้นไปแม้คิดบทใหม่แล้ว · ไม่เรียก AI ไม่ใช้เครดิต
    c['ops'].insert(next(i for i, o in enumerate(c['ops']) if o['id'] == 'btQueue') + 1,
                    {'id': 'btGate', 'type': 'transform', 'over': 'tasks', 'out': '__gate', 'fn': 'setFields', 'pace': False, 'where': BAD, 'setFields': {'fields': {}}, 'aux': True})
    c['ops'].insert(next(i for i, o in enumerate(c['ops']) if o['id'] == 'btGate') + 1,
                    {'id': 'btClean', 'type': 'transform', 'over': 'tasks', 'out': '__clean', 'fn': 'setFields', 'pace': False, 'where': ['redraw=1', 'slots.video='], 'aux': True,
                     'setFields': {'where': ['redraw=1', 'slots.video='], 'fields': {'redraw': ''}, 'clearSlots': ['board', 'board2', 'board3', 'frame', 'cover', 'video2', 'video3']}})
    c['auto']['productLoop']['gens'].insert(0, 'btGate')
    def add(e, cond, why):
        e['disabledWhen'] = {'op': 'or', 'list': [cond, e['disabledWhen']]} if 'disabledWhen' in e else cond
        e.setdefault('reason', why)
    def walk(o):
        if isinstance(o, dict):
            if o.get('el') in ('gen-button', 'retry-button') and (o.get('op') in GENS or any(x in GENS for x in o.get('chain') or [])):
                add(o, {'op': 'eq', 'a': '{item.badChar}', 'b': '{values.svChar}'}, WHY); n['item'] = n.get('item', 0) + 1
            if o.get('el') == 'run-button' or (o.get('el') == 'gen-phase' and any(x in GENS for x in o.get('ops') or [])): add(o, copy.deepcopy(STOP), WHY); n['run'] = n.get('run', 0) + 1
            for v in list(o.values()): walk(v)
        elif isinstance(o, list):
            for v in o: walk(v)
    walk(c['phases'])
    # แถบบอกเหตุ + ปุ่มคิดบทใหม่: ใต้ปุ่มเลือกมุม (แทนข้อความเตือนเดิม) และบนหน้าผลิต
    def warn(o):
        if isinstance(o, dict):
            for v in list(o.values()): warn(v)
        elif isinstance(o, list):
            for i, v in enumerate(o):
                if isinstance(v, dict) and v.get('el') == 'text' and str(v.get('value', '')).startswith('มีคลิปที่คิดบทไว้แล้ว'): o[i] = banner(); n['warn'] = n.get('warn', 0) + 1
                else: warn(v)
    warn(c['phases'])
    pg = c['phases'][0]['form'][3]['card'][0]['card']; assert pg[2]['el'] == 'box' and pg[1]['el'] == 'row'
    pg.insert(1, banner())
    assert n.get('warn') == 1 and n.get('run', 0) >= 9 and n.get('item', 0) >= 14, n
    open(p, 'w', encoding='utf-8').write(json.dumps(c, ensure_ascii=False) + nl); print(p, 'แก้แล้ว', n)


if __name__ == '__main__':
    for p in [a for a in sys.argv[1:] if not a.startswith('--')]:
        if 'public' in p and '--allow-public' not in sys.argv: sys.exit('ตัวขายต้องใส่ --allow-public หลังหัวหน้าแผนกผ่าน')
        main(p)

#!/usr/bin/env python3
"""บิวตี้ r25 (25 ธ.ค. · หัวหน้าแผนกขอแก้ my2snb1724eb) · รันหลัง r24 · รันซ้ำได้ · public ต้องใส่ --allow-public
① งานที่เซฟจากรุ่นก่อนไม่มีเครื่องหมาย badChar จึงไม่ถูกกันตอนสลับมาเห็นแค่มือ → ดูจากตัวบท (มีคำว่า POV ไหม) แทน
   ระหว่างที่ยังมีคลิปเก่าไม่ได้ติดเครื่องหมาย (HOLD) ไม่สั่งภาพ/วิดีโอ/ปกเลย กันที่ op.when จึงครอบปุ่ม งานค้างหลังโหลด และคำสั่งจากระบบนอก
   กดใช้บทใหม่ หรือ ทำคลิปอื่นก่อน = btStamp ติดเครื่องหมายให้ทุกคลิป แล้วกลับไปกันรายคลิปแบบ r24
② มาสคาร่าโหมดมือ: เสียงห้ามพูดเรื่องปัดขนตา เพราะภาพปัดบนหลังมือ"""
import copy, importlib.util, json, os, sys
_s = importlib.util.spec_from_file_location('r24', os.path.join(os.path.dirname(os.path.abspath(__file__)), 'beauty-r24-pov-rescript.py'))
r24 = importlib.util.module_from_spec(_s); _s.loader.exec_module(r24)
H, GENS, left = r24.H, r24.GENS, r24.left
POV = ','.join('s%den' % k for k in r24.N) + '~POV'   # หลายช่องคั่น , = มีคำนี้ในช่องใดช่องหนึ่ง
HAND = {'op': 'eq', 'a': '{values.svChar}', 'b': H}
def n(w=None):
    q = {'op': 'count', 'from': 'tasks', **({'where': w} if w else {})}
    return {'op': 'sub', 'a': q, 'b': {**q, 'slot': 'video'}}
LEFTBAD = {'op': 'and', 'list': [HAND, {'op': 'gt', 'a': {'op': 'sub', 'a': n(), 'b': n(POV)}, 'b': 0}]}   # คลิปยังไม่เสร็จที่บทไม่ใช่มุมมือ
HOLD = {'op': 'and', 'list': [left('badSeen='), LEFTBAD]}
ITEMBAD = {'op': 'and', 'list': [HAND, {'op': 'or', 'list': [r24.NOPOV, HOLD]}]}
PRODBAD = {'op': 'and', 'list': [HAND, left('refs.prod~{item.id}'), {'op': 'not', 'a': {'op': 'contains', 'b': ',{item.id},',
          'a': {'op': 'concat', 'parts': [',', {'op': 'refUnion', 'from': 'tasks', 'key': 'prod', 'where': POV}, ',']}}}]}
OLDSYS, NEWSYS = 'มาสคาร่า = ปัดจากโคนขึ้นปลาย', 'มาสคาร่า = หมุนดูหัวแปรงชัด ๆ หรือปาดเนื้อบนหลังมือ (ภาพทาบนหลังมือ ห้ามพูดเรื่องปัดขนตา โคนขนตา หรือปลายขนตา)'


def main(p):
    raw = open(p, encoding='utf-8').read(); c = json.loads(raw); nl = '\n' if raw.endswith('\n') else ''; hit = {}
    if '"badSeen"' in raw: print(p, 'ทำไปแล้ว'); return
    assert '"badChar"' in raw, 'ต้องรัน r24 ก่อน'
    assert json.dumps(c, ensure_ascii=False) == raw.rstrip('\n'), 'รูปแบบไฟล์ไม่ตรง'
    swap = [('stop', r24.STOP, {'op': 'or', 'list': [HOLD, r24.STOP]}), ('bad', left(r24.BAD), LEFTBAD),
            ('item', {'op': 'eq', 'a': '{item.badChar}', 'b': '{values.svChar}'}, ITEMBAD), ('prod', left('badKey={item.id}|{values.svChar}'), PRODBAD)]
    def walk(o):
        for k, v in (list(o.items()) if isinstance(o, dict) else list(enumerate(o)) if isinstance(o, list) else []):
            for name, a, b in swap:
                if v == a: o[k] = copy.deepcopy(b); hit[name] = hit.get(name, 0) + 1; break
            else: walk(v)
    walk(c['phases'])
    O = {o['id']: o for o in c['ops']}
    c['collections']['tasks']['fields'].append('badSeen')
    # คลิปเดิมจากเซฟเก่า (ยังไม่มีเครื่องหมาย) ที่บทไม่ใช่มุมมือ แล้วได้บทมุมมือใหม่ = ต้องวาดบอร์ดใหม่
    f = O['btQueue']['spawn']['fields']; f['badSeen'] = '1'
    old = f['redraw']['when']['list']; assert len(old) == 2
    oldclip = {'op': 'contains', 'b': ',t_{item.fields.__parentId}_{listIndex},', 'a': {'op': 'pluck', 'from': 'tasks', 'sep': '', 'tpl':
               {'op': 'cond', 'when': {'op': 'and', 'list': [{'op': 'eq', 'a': '{item.badSeen}', 'b': ''}, copy.deepcopy(r24.NOPOV)]}, 'then': ',{item.id},', 'else': ''}}}
    old[0] = {'op': 'or', 'list': [old[0], oldclip]}
    c['ops'].insert(next(i for i, o in enumerate(c['ops']) if o['id'] == 'btClean') + 1,
        {'id': 'btStamp', 'type': 'transform', 'over': 'tasks', 'out': '__stamp', 'fn': 'setFields', 'pace': False, 'where': 'badSeen=', 'aux': True, 'setFields': {'where': ['badSeen='], 'fields': {
            'badChar': {'op': 'cond', 'when': copy.deepcopy(r24.NOPOV), 'then': H, 'else': ''},
            'badKey': {'op': 'cond', 'when': copy.deepcopy(r24.NOPOV), 'then': {'op': 'concat', 'parts': [{'op': 'refUnion', 'from': 'tasks', 'key': 'prod', 'where': 'id={item.id}'}, '|' + H]}, 'else': ''},
            'badSeen': '1'}}})
    WHEN = {'values.svSec>20': {'op': 'gt', 'a': '{values.svSec}', 'b': 20}, 'values.svSec>10': {'op': 'gt', 'a': '{values.svSec}', 'b': 10}}
    for g in GENS:
        w = O[g].get('when')
        if isinstance(w, str):
            if w not in WHEN: assert w.startswith('values.svChar=') and w.count('=') == 1, (g, w); w = {'op': 'eq', 'a': '{values.svChar}', 'b': w.split('=')[1]}
            else: w = WHEN[w]
        O[g]['when'] = {'op': 'and', 'list': [{'op': 'not', 'a': copy.deepcopy(HOLD)}] + ([w] if w else [])}
    def ban(o):
        if isinstance(o, dict):
            if o.get('ops') == ['btPlan', 'btQueue', 'btClean']: o['ops'].append('btStamp'); hit['chain'] = hit.get('chain', 0) + 1
            card = o.get('card')
            if isinstance(card, list) and card and isinstance(card[0], dict) and str(card[0].get('value', '')).startswith('สลับเป็นเห็นแค่มือแล้ว'):
                for b in card[2]['card']: b['disabledWhen'] = {'op': 'not', 'a': {'op': 'eq', 'a': '{item.enabled}', 'b': 'true'}}; b['reason'] = 'เปิดใช้สินค้านี้ก่อน'
                card.append({'el': 'gen-phase', 'ops': ['btStamp'], 'icon': 'skip_next', 'variant': 'ghost', 'className': 'w-full justify-center !min-h-[48px] !rounded-xl !text-[15px] @[640px]:!text-[14px] font-bold',
                             'label': 'ทำคลิปอื่นก่อน', 'when': {'op': 'and', 'list': [HOLD, {'op': 'gt', 'a': n(POV), 'b': 0}]}}); hit['banner'] = hit.get('banner', 0) + 1
            for v in list(o.values()): ban(v)
        elif isinstance(o, list):
            for v in o: ban(v)
    ban(c['phases'])
    s = c['brain']['bt']; assert s['sysHand'].count(OLDSYS) == 1; s['sysHand'] = s['sysHand'].replace(OLDSYS, NEWSYS)
    assert hit.get('stop', 0) >= 9 and hit.get('item', 0) >= 14 and hit.get('prod') == 4 and hit.get('bad') == 2 and hit.get('banner') == 2 and hit.get('chain') == 2, hit
    open(p, 'w', encoding='utf-8').write(json.dumps(c, ensure_ascii=False) + nl); print(p, 'แก้แล้ว', hit)


if __name__ == '__main__':
    for p in [a for a in sys.argv[1:] if not a.startswith('--')]:
        if 'public' in p and '--allow-public' not in sys.argv: sys.exit('ตัวขายต้องใส่ --allow-public หลังหัวหน้าแผนกผ่าน')
        main(p)

#!/usr/bin/env python3
"""บิวตี้ r26 (25 ธ.ค. · หัวหน้าแผนก my2wwjlsc4ai) · รันหลัง r25 · รันซ้ำได้ · public ต้องใส่ --allow-public
① กดทำคลิปอื่นก่อนแล้วเหลือแต่คลิปที่พัก: ปุ่ม Gen ภาพทั้งหมดกดได้แต่เงียบ → จาง + ข้อความบอกเหตุ
② สินค้าถูกปิดใช้: เหตุผลของปุ่มคิดบทใหม่เห็นแค่ตอนชี้เมาส์ → ขึ้นเป็นข้อความ (มือถือเห็น)"""
import copy, importlib.util, json, os, sys
_s = importlib.util.spec_from_file_location('r25', os.path.join(os.path.dirname(os.path.abspath(__file__)), 'beauty-r25-old-save.py'))
r25 = importlib.util.module_from_spec(_s); _s.loader.exec_module(r25)
def noboard(w): q = {'op': 'count', 'from': 'tasks', 'where': w}; return {'op': 'gt', 'a': {'op': 'sub', 'a': q, 'b': {**q, 'slot': 'board'}}, 'b': 0}
PARKED = {'op': 'and', 'list': [noboard('badChar={values.svChar}'), {'op': 'not', 'a': noboard('badChar!={values.svChar}')}]}   # ภาพที่เหลือเป็นของคลิปที่พักทั้งหมด
OFF = {'op': 'not', 'a': {'op': 'eq', 'a': '{item.enabled}', 'b': 'true'}}
TXT = '!text-[14px] opacity-70 leading-relaxed'


def main(p):
    raw = open(p, encoding='utf-8').read(); c = json.loads(raw); nl = '\n' if raw.endswith('\n') else ''; hit = {'pic': 0, 'off': 0}
    if 'คลิปที่เหลือรอบทใหม่' in raw: print(p, 'ทำไปแล้ว'); return
    assert '"badSeen"' in raw, 'ต้องรัน r25 ก่อน'
    assert json.dumps(c, ensure_ascii=False) == raw.rstrip('\n'), 'รูปแบบไฟล์ไม่ตรง'
    def walk(o):
        if isinstance(o, dict):
            card = o.get('card')
            if isinstance(card, list):
                for i, e in enumerate(card):
                    if isinstance(e, dict) and e.get('el') == 'gen-phase' and e.get('ops') == ['btBoard3', 'btBoard2', 'btBoard', 'btFrame']:
                        e['disabledWhen'] = {'op': 'or', 'list': [copy.deepcopy(PARKED), e['disabledWhen']]}
                        card.insert(i + 1, {'el': 'text', 'value': 'คลิปที่เหลือรอบทใหม่ กดคิดบทใหม่ก่อน', 'className': TXT, 'when': {'op': 'and', 'list': [copy.deepcopy(e['when']), copy.deepcopy(PARKED)]}})
                        hit['pic'] += 1; break
                if card and isinstance(card[0], dict) and str(card[0].get('value', '')).startswith('สลับเป็นเห็นแค่มือแล้ว'):
                    card[2]['card'].append({'el': 'text', 'value': 'ปิดใช้ {item.name} อยู่ เปิดใช้ก่อนแล้วค่อยคิดบทใหม่', 'className': TXT, 'when': {'op': 'and', 'list': [copy.deepcopy(r25.PRODBAD), copy.deepcopy(OFF)]}}); hit['off'] += 1
            for v in list(o.values()): walk(v)
        elif isinstance(o, list):
            for v in o: walk(v)
    walk(c['phases']); assert hit == {'pic': 1, 'off': 2}, hit
    open(p, 'w', encoding='utf-8').write(json.dumps(c, ensure_ascii=False) + nl); print(p, 'แก้แล้ว', hit)


if __name__ == '__main__':
    for p in [a for a in sys.argv[1:] if not a.startswith('--')]:
        if 'public' in p and '--allow-public' not in sys.argv: sys.exit('ตัวขายต้องใส่ --allow-public หลังหัวหน้าแผนกผ่าน')
        main(p)

#!/usr/bin/env python3
"""บิวตี้ r9: feedback พี่หมี 23 ธ.ค. 2569 (คลิปลิป OUKEYA จากตัวขาย r5c)
 1) เลือกจัดฟัน/รีเทนเนอร์แล้วไม่ขึ้น = พรอมต์มีแค่ "LOOK: metal braces on teeth;" ไม่ได้สั่งให้เห็นฟัน · รีเทนเนอร์เป็นแบบใส มองไม่เห็น
 2) สีลิปไม่ตรง = ไม่ได้คุมเนื้อ (แมตต์ออกมาเงา)
 3) ห้ามเริ่มปากซีด (กลัว before/after บน TikTok) = ปากสีเต็มตั้งแต่เฟรมแรก · ยกเลิกไล่สี r5c/r7
ใช้: python3 scripts/beauty-r9-lipteeth.py beauty-dev.json   (public ต้องใส่ --allow-public หลังพี่หมีอนุญาต)
"""
import copy, json, re, sys
MAC, FULL = 'โคลสอัพมาโคร เจาะเฉพาะจุดบนใบหน้า', 'เห็นเต็มหน้า 1 คน'
LIP = 'lip product, focus on lips'
NOLIP = ['serum or cream, focus on cheek skin', 'powder, cushion or foundation, focus on cheek skin', 'eye, brow or mascara product, focus on eye and brow']   # มุมที่ไม่เห็นปาก
BR, RT = 'metal braces on teeth', 'clear retainer on teeth'   # ค่าที่เก็บในโปรเจกต์ลูกค้า คงเดิม
eq = lambda a, b: {'op': 'eq', 'a': a, 'b': b}
AND = lambda *l: {'op': 'and', 'list': list(l)}
isLip = eq('{item.pCat}', LIP)

V_LIP = ('\nFRAMING: extreme macro of the LIPS only (upper lip to chin); no nose, eyes or face; pastel blur. Both lips are already fully coated from the FIRST frame '
         "in the product's exact shade, opaque; never bare or pale; finish as the product (matte = no shine). Applicator glides over coloured lips.")
V_FULL = "\nLips wear the product's exact shade and finish, fully coated from the FIRST frame; never bare or pale."
V_T = {BR: '\nTEETH: lips parted all clip; upper teeth show metal braces: silver bracket on each tooth, one wire.',
       RT: '\nTEETH: lips parted all clip; upper teeth show a retainer: one thin silver wire, no brackets.'}
B_LIP = ('\nกรอบทุกช่อง: ริมฝีปากถึงคาง ห้ามเห็นตา/จมูก · ปากทุกช่องทาลิปเต็มแล้ว สีตรงเนื้อลิปในรูป ห้ามปากเปล่า/ซีด · แมตต์ห้ามเงา')
B_T = {BR: '\nฟัน: เผยอปากทุกช่อง เห็นเหล็กจัดฟันสีเงิน',
       RT: '\nฟัน: เผยอปากทุกช่อง เห็นลวดรีเทนเนอร์พาดฟันบน'}
P_LIP = ('(ลิป = ปากทาลิปเต็มทั้งปากแล้วตั้งแต่ฉาก 1 สีเดียวกับเนื้อลิปในรูปสินค้า ทุกฉากสีเท่ากัน · ฉาก 2 แตะแท่งเบา ๆ กลางปากล่างที่มีสีอยู่แล้ว · ฉาก 3 ปาดแท่งบนปากที่มีสีแล้วช้า ๆ · '
         'ฉาก 4 ลดแท่งลง เม้มปากเบา ๆ แล้วคลาย · ')
P_ALL = ('- สินค้าลิปทุกโหมด: ห้ามเขียนปากเปล่า ปากซีด ก่อนทา หรือเทียบก่อน-หลัง ทั้งในภาพและบทพูด (bare lips / before / after) · s*en ฉากแรกต้องเขียน lips already fully coated ตามด้วยชื่อสีและเนื้อ '
         '(velvet matte / satin / gloss) ตามที่เห็นในรูปสินค้า\n')
P_T = '- ผู้ใช้เลือกจัดฟันหรือรีเทนเนอร์: ฉากที่เห็นปากให้ s*en เขียน lips slightly parted, upper teeth visible · ฉากเม้มปากเม้มสั้นมากแล้วเผยอต่อ ห้ามพูดถึงฟันในบทพูด\n'

NT = {'op': 'not', 'a': eq('{values.svTeeth}', '')}

def patch(path):
    raw = open(path, encoding='utf-8').read(); c = json.loads(raw); ops = {o['id']: o for o in c['ops']}
    assert json.dumps(c, ensure_ascii=False) == raw.rstrip('\n'), 'รูปแบบไฟล์ไม่ตรง'
    if 'already fully coated' in raw: print('ทำไปแล้ว'); return
    look_when = {}
    def find(o, pred, out):
        if isinstance(o, dict):
            if pred(o): out.append(o)
            for v in o.values(): find(v, pred, out)
        elif isinstance(o, list):
            for v in o: find(v, pred, out)
        return out
    def teeth(op, table):
        """บล็อกฟัน · ใช้เงื่อนไขเดียวกับบรรทัด LOOK (กันสัตว์/ไม่มีคน) + ต้องเป็นมุมที่เห็นปาก"""
        lk = [x for x in find(op, lambda o: 'when' in o and 'value' in o and 'LOOK:' in json.dumps(o['value'], ensure_ascii=False)
              and '{values.svTeeth}' in json.dumps(o['value'], ensure_ascii=False), [])]
        assert lk, 'ไม่พบ LOOK'
        w = lk[-1]['when']   # ตัวในสุด
        see = {'op': 'or', 'list': [eq('{values.svChar}', FULL), AND(eq('{values.svChar}', MAC), {'op': 'not', 'a': {'op': 'or', 'list': [eq('{item.pCat}', z) for z in NOLIP]}})]}
        return {'op': 'block', 'sep': '', '_r9': 'teeth', 'parts': [{'when': AND(copy.deepcopy(w), copy.deepcopy(see), eq('{values.svTeeth}', k)), 'value': v} for k, v in table.items()]}
    for vid in ('btVideo', 'btVideo2', 'btVideo3'):
        g = ops[vid]['prompt']['parts'][4]['parts']
        ps = g[0]['parts'][0]['value']['parts']; assert ps[0]['when'] == isLip, vid
        ps[0]['value'] = V_LIP
        t = teeth(ops[vid]['prompt'], V_T)
        g[0]['parts'].append({'when': AND(eq('{values.svChar}', FULL), isLip), 'value': V_FULL})
        g.insert(2, t)
    for bid in ('btBoard', 'btBoard2', 'btBoard3'):
        bp = ops[bid]['prompt']['parts'][7]['parts']
        z = [p for p in bp if isinstance(p, dict) and p.get('_r4c')]; assert len(z) == 1 and json.dumps(isLip, ensure_ascii=False) in json.dumps(z[0]['parts'][0]['when'], ensure_ascii=False), bid
        t = teeth(ops[bid]['prompt'], B_T)
        z[0]['parts'][0]['value'] = B_LIP; bp.append(t)
    s = ops['btPlan']['systemInstruction']; t37 = s['parts'][37]['parts']; n = 0
    for p in find(t37, lambda o: isinstance(o.get('value'), str) and '(ลิป = ไล่สีข้ามฉาก' in o['value'], []):
        p['value'], k = re.subn(r'\(ลิป = ไล่สีข้ามฉาก.*?(?=ทุกฉากที่มีสีบนปาก)', lambda m: P_LIP, p['value']); n += k
    assert n == 1, n
    i = next(i for i, p in enumerate(t37) if isinstance(p, str) and p.startswith('- นางแบบไม่ขยับปากพูด'))
    t37[i] += P_ALL
    t37.insert(i + 1, {'op': 'block', 'sep': '', '_r9': 'teeth', 'parts': [{'when': {'op': 'not', 'a': eq('{values.svTeeth}', '')}, 'value': P_T}]})
    # ภาพ/วิดีโอ: ฟันมีบรรทัดของตัวเองแล้ว ⇒ ถอดออกจาก LOOK (กันซ้ำ + ไม่เปลืองเพดานในมุมที่ไม่เห็นปาก) · บท (btPlan) คงไว้
    m = 0
    for oid in ('btBoard', 'btBoard2', 'btBoard3', 'btVideo', 'btVideo2', 'btVideo3'):
        def strip(o):
            nonlocal m
            if isinstance(o, dict):
                if o.get('_r9') == 'teeth': return
                for v in o.values(): strip(v)
            elif isinstance(o, list):
                k = [x for x in o if not (isinstance(x, dict) and (x == NT or x.get('value') == '{values.svTeeth}; '))]
                m += len(o) - len(k); o[:] = k
                for v in o: strip(v)
        strip(ops[oid]['prompt'])
    print('ถอดฟันจาก LOOK', m)
    left = json.dumps([ops[x]['prompt'] for x in ('btBoard', 'btVideo', 'btVideo2', 'btVideo3', 'btBoard2', 'btBoard3')], ensure_ascii=False).count('{values.svTeeth}; ')
    assert m and left == 0, (m, left)
    open(path, 'w', encoding='utf-8').write(json.dumps(c, ensure_ascii=False) + ('\n' if raw.endswith('\n') else ''))
    print(path, 'แก้แล้ว')

if __name__ == '__main__':
    for p in [a for a in sys.argv[1:] if not a.startswith('--')]:
        assert 'public' not in p or '--allow-public' in sys.argv, 'ยังไม่อนุญาตขึ้นตัวขาย'
        patch(p)

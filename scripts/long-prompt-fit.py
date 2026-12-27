#!/usr/bin/env python3
"""คลิป 20-30 วิ: คำสั่งไม่เกินเพดาน 3900 (เดิมฉากท้ายของช่วงโดนตัดหาย) · my58worgxrtx · รันซ้ำได้
คลิป 10 วิ ไม่เปลี่ยนแม้แต่ตัวอักษรเดียว: ขั้นช่วง 2-3 ใช้เฉพาะคลิปยาว จึงแก้ตรง · ขั้นช่วง 1 และขั้นคิดบทมีเงื่อนไขความยาว
ย่อแต่ถ้อยคำซ้ำ กฎห้าม บทพูด และล็อกสินค้าอยู่ครบ"""
import json, os
ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..')
LONG = {'op': 'not', 'a': {'op': 'eq', 'a': '{item.fields.s6en}', 'b': ''}}   # คลิปนี้มีฉาก 6 = ยาวเกิน 10 วิ
def ost(l): return ("; same font, size, colour, outline, position in all scenes; one line, max 5 %s words, never covering the product, crisp, copied exactly from the quote. The ONLY text allowed anywhere in the video is each scene's quoted %s overlay (plus text printed on the product), only in its own scene, then gone; never two at once. Camera directions, scene labels and timings are instructions — never draw them." % (l, l),
                    "; same font, size, colour, position in all scenes; one line, max 5 %s words, never over the product, copied exactly from the quote. Only each scene's quoted overlay (and the product's own print) may appear, in its own scene, one at a time. Never draw directions, labels or timings." % l)
SHEET = ("\n\nThe LAST reference image is this clip storyboard sheet, a silent guide: follow each scene's panel (pose, framing, product); the sheet must NEVER appear on screen. Every frame is live-action photography.",
         "\n\nThe LAST reference image is the storyboard sheet, a silent guide: follow each scene's panel (pose, framing, product); NEVER show the sheet. Every frame is live-action photography.")
def cont(k): return ("\n\nCONTINUATION SHOT — part %d: continue exactly where the previous 10 seconds ended (same take, story, product, set, light, palette, person). Do NOT re-introduce the product, restart the story or add an ending before the final scenes." % k,
                     "\n\nCONTINUATION SHOT — part %d: continue exactly where the previous 10 s ended (same take, product, set, light, palette, person); never re-introduce, restart or end early." % k)
VIDEO = [ost('Thai'), ost('English'), SHEET, cont(2), cont(3)]
# บอร์ด: ตัดคำอังกฤษในวงเล็บที่แปลซ้ำคำไทย และคำที่พูดสองรอบ
BOARD = [('หัวข้อตัวอักษรสีเข้มที่เข้ากับโทนสีของคลิป (เลือกให้เอง)', 'หัวข้อสีเข้มเข้ากับโทนคลิป'), ('มินิมอลสแกนดิเนเวียน (Scandinavian Minimal)', 'มินิมอลสแกนดิเนเวียน'),
         ('เส้นสายเรียบง่าย (Clean Layout)', 'เส้นสายเรียบง่าย'), ('แสงธรรมชาตินุ่ม (Soft Natural Light)', 'แสงธรรมชาตินุ่ม'),
         ('ทุกประการ ให้ต่อกันเป็นคลิปเดียว · แต่ **ห้าม', 'ทุกประการ · **ห้าม'), ('ฉากในแผงนี้เป็นฉากของตัวเองตามบทด้านล่าง', 'ฉากในแผงนี้ทำตามบทด้านล่าง'), ('แต่งด้วย doodle ลายเส้นวาดมือชิ้นเล็ก (', 'แต่งด้วย doodle ชิ้นเล็ก ('),
         ('(บังคับเคร่งครัด)', '(บังคับ)'), ('สะกดถูกต้อง คมชัด อ่านง่าย', 'สะกดถูก อ่านง่าย')]
# บิวตี้มาโคร: "กล้องนิ่ง ระยะเดิม" เคยพิมพ์ซ้ำทุกฉาก → พูดครั้งเดียวในบรรทัด CAMERA
MACRO = {'op': 'eq', 'a': '{values.svChar}', 'b': 'โคลสอัพมาโคร เจาะเฉพาะจุดบนใบหน้า'}
CAM = '\nCAMERA: static tripod, no zoom;'
def camOnce(o, n):
    """บิวตี้มาโคร: ตัดบรรทัด Camera ของแต่ละฉาก (ค่าเดียวกันทุกฉากอยู่แล้ว) ไปรวมไว้ที่ CAMERA"""
    if isinstance(o, list): return [camOnce(x, n) for x in o]
    if isinstance(o, str):
        if o.startswith(CAM):
            n.append('cam'); return {'op': 'concat', 'parts': [{'op': 'cond', 'when': MACRO, 'then': CAM.replace(', no zoom', ', same macro distance in every beat, no zoom'), 'else': CAM}, o[len(CAM):]]}
        return o
    if isinstance(o, dict):
        if o.get('op') == 'concat' and o['parts'][0] == 'Camera: ' and 'static, same macro distance' in json.dumps(o):
            n.append('beat'); return {'op': 'cond', 'when': MACRO, 'then': '', 'else': o}
        return {k: camOnce(v, n) for k, v in o.items()}
    return o
RULE = '\n- s*en ฉากละไม่เกิน 25 คำอังกฤษ: ท่าทาง มุม สินค้า การเคลื่อนไหว — ห้ามบรรยายหน้าตาสินค้าหรือฉากซ้ำทุกฉาก (ยาวเกินฉากท้ายจะหาย)'
def swap(o, pairs, hit, cond=False):
    if isinstance(o, list): return [swap(x, pairs, hit, cond) for x in o]
    if isinstance(o, dict): return {k: swap(v, pairs, hit, cond) for k, v in o.items()}
    if not isinstance(o, str): return o
    n = o
    for a, b in pairs:
        if a in n: n = n.replace(a, b); hit.add(a)
    return n if n == o or not cond else {'op': 'cond', 'when': LONG, 'then': n, 'else': o}
def run(path, app):
    raw = open(path, encoding='utf8').read(); c = json.loads(raw)
    if 'the storyboard sheet, a silent guide' in raw: return 'มีแล้ว ข้าม'
    ind = next(i for i in (1, 2, None) if json.dumps(c, ensure_ascii=False, indent=i) == raw.rstrip('\n'))
    p = {'minimal': 'mn', 'beauty': 'bt'}[app]; hit = set()
    for o in c['ops']:
        if o['id'] in (p + 'Video2', p + 'Video3'):
            o['prompt'] = swap(o['prompt'], VIDEO, hit)
            if app == 'beauty':
                n = []; o['prompt'] = camOnce(o['prompt'], n); assert sorted(n) == ['beat'] * 5 + ['cam'], n
        elif o['id'] in (p + 'Board2', p + 'Board3'): o['prompt'] = swap(o['prompt'], BOARD, hit)
        elif o['id'] == p + 'Video' and app == 'minimal': o['prompt'] = swap(o['prompt'], VIDEO[:2], hit, True)
        elif o['id'] == p + 'Video': o['prompt'] = swap(o['prompt'], [SHEET], hit, True)
        elif o['id'] == p + 'Board' and app == 'beauty': o['prompt'] = swap(o['prompt'], BOARD, hit, True)
        elif o['id'] == p + 'Plan' and app == 'minimal':
            o['systemInstruction']['parts'].append({'op': 'cond', 'when': {'op': 'gt', 'a': '{values.svSec}', 'b': '10'}, 'then': RULE, 'else': ''})
    if app == 'minimal': assert {a for a, _ in VIDEO + BOARD} == hit, {a[:50] for a, _ in VIDEO + BOARD} - hit
    open(path, 'w', encoding='utf8').write(json.dumps(c, ensure_ascii=False, indent=ind) + ('\n' if raw.endswith('\n') else ''))
    return 'แก้แล้ว %d ข้อ' % len(hit)
if __name__ == '__main__':
    for a in ('minimal', 'beauty'):
        for v in ('public', 'dev'): print(a, v, run(f'{ROOT}/{a}-{v}.json', a))

#!/usr/bin/env python3
# แคปชันหายบางบท: เติมเอง 1 ครั้ง + กล่องบอกว่าไม่มีแคปชันพร้อมปุ่มคิดใหม่ (my305tyckcl8 · bear-product-cave 25 ธ.ค.)
# ใช้: caption-refill.py <ขายดุ|มินิมอล|บิวตี้|โชว์ฮาว|พอดแคสต์ -dev.json> [--allow-public] · รันซ้ำได้
# ทำงานยังไง (config ล้วน ใช้กับเครื่องยนต์เก่า 1.22 ได้):
#   CapFill (llm) → CapSet (setFields) ต่อท้ายจัดคิว (ทำมือ) และต่อจากขั้นวาดบอร์ดช่วงแรก (ออโต้) · เฉพาะคลิปที่แคปชันว่างและยังไม่มีวิดีโอ
#   ★out ของสองขั้นนี้ต้องชื่อ "board": productLoop หยุดคลิปเมื่อ slots[out] ว่าง · ใช้ช่องบอร์ดที่เต็มแล้ว เติมไม่สำเร็จคลิปจึงทำวิดีโอต่อได้
#     ผลของ llm ลง data.board (คนละที่กับรูปใน slots.board) · มีคีย์แล้ว = ไม่ยิงซ้ำ ⇒ เติมเอง 1 ครั้งต่อคลิป
#   CapNew → CapSetNew = ปุ่มกดเอง (retry-button = ทำซ้ำได้ทุกครั้งที่กด)
#   จัดคิวซ้ำ (เพิ่มจำนวนคลิป) เขียนทับ fields ทั้งก้อน ⇒ ช่อง caption ใน spawn ดึงของที่เติมไว้กลับมา
import copy, json, os, sys

args = [a for a in sys.argv[1:] if not a.startswith('--')]
path = args[0]
name = os.path.basename(path)
if 'public' in name and '--allow-public' not in sys.argv:
    sys.exit('🔴 ไฟล์ตัวขาย ต้องใส่ --allow-public')
app = name.split('-')[0]
if app not in ('hardsell', 'minimal', 'beauty', 'showhow', 'podcast'):
    sys.exit('🔴 ไม่รู้จักแอป ' + app)
raw = open(path, encoding='utf-8').read()
d = json.loads(raw)
FMT = [f for f in ((i, e) for i in (None, 1, 2) for e in ('', '\n')) if json.dumps(d, ensure_ascii=False, indent=f[0]) + f[1] == raw]
if not FMT:
    sys.exit('🔴 รูปแบบไฟล์ไม่ตรง จะทำให้ต่างทั้งไฟล์')

P = 'bt' if app == 'beauty' else 'mn'
FILL, SET, NEW, SETNEW = (P + x for x in ('CapFill', 'CapSet', 'CapNew', 'CapSetNew'))
MINE = (FILL, SET, NEW, SETNEW)
PLAN, QUEUE, BOARD = P + 'Plan', P + 'Queue', P + 'Board'


def eq(a, b=''): return {"op": "eq", "a": a, "b": b}
def cond(w, t, e): return {"op": "cond", "when": w, "then": t, "else": e}


# ---------- 1) ขั้นทำงาน ----------
MAXVO = max(int(f[2:]) for f in d['collections']['tasks']['fields'] if isinstance(f, str) and f[:2] == 'vo' and f[2:].isdigit())
STYLE = {
    'hardsell': 'ฮุคแรงแบบขายดุ พูดถึงสินค้าและประโยชน์เท่าที่มีในบท',
    'minimal': 'พูดถึงสินค้าและประโยชน์เท่าที่มีในบท',
    'beauty': 'พูดถึงสินค้าและประโยชน์เท่าที่มีในบท ห้ามบรรยายผลลัพธ์ผิว ปาก หรือตาที่บทไม่ได้พูด',
    'showhow': 'บอกว่าทำอะไรในคลิป ชวนดูจนจบ',
    'podcast': 'ชวนฟังเรื่องที่คุยในคลิป',
}[app]
EN = {"op": "or", "a": {"op": "contains", "a": "{values.svLang}", "b": "อังกฤษ"}, "b": {"op": "contains", "a": "{values.svLang}", "b": "English"}}
# ★ห้ามมีปีกกาในข้อความ: เครื่องยนต์มองเป็นช่องเติมค่าแล้วลบทิ้งเงียบ
SYS = {"op": "block", "sep": "\n", "parts": [
    "เขียนแคปชันกับแฮชแท็กสำหรับโพสต์คลิปสั้น TikTok/Facebook จากบทที่ให้ · ตอบเป็น JSON object เดียว มี 2 คีย์นี้เท่านั้น: \"caption\" กับ \"hashtags\" ค่าเป็นข้อความทั้งคู่ ห้ามเว้นว่าง ห้ามมีข้อความอื่นนอก JSON",
    "caption: 1-2 ประโยค ไม่เกิน 150 ตัวอักษร " + STYLE + " ไม่มี emoji",
    "hashtags: 5-7 อัน ขึ้นต้นด้วย # คั่นด้วยเว้นวรรค ตรงกับเรื่องในคลิป ไม่มีชื่อร้าน",
    {"when": EN, "value": "ภาษา: อังกฤษล้วนทั้ง caption และ hashtags ห้ามมีอักษรไทย"},
    {"when": {"op": "not", "a": EN}, "value": "ภาษา: caption ภาษาไทย · hashtags ไทยปนอังกฤษ"},
    "ห้ามแต่งเพิ่มจากบท: ราคา โปร ของแถม ของจำกัด ใกล้หมด คุณสมบัติ วัสดุ ผลลัพธ์ ตัวเลข",
    "ห้ามอ้างว่าถ่ายจริง ลองใช้จริง ใช้มาแล้ว ตรงปก หรือรีวิวจากผู้ใช้จริง · ห้ามเล่าประสบการณ์ใช้เอง ให้ชวนดูแทน",
]}
PROMPT = {"op": "clamp", "max": 3200, "value": {"op": "block", "sep": "\n", "parts": [
    {"when": "item.productName!=", "value": "ชื่อ: {item.productName}"},
    {"when": "item.synopsis!=", "value": "เรื่องย่อ: {item.synopsis}"},
    "บทพูด:",
] + ["{item.vo%d}" % n for n in range(1, MAXVO + 1)]}}


def llm(i, out, where, run):
    return {"id": i, "type": "llm", "over": "tasks", "out": out, "parse": "json", "where": where, "thinkingLevel": "low", "maxAttempts": 1,
            "systemInstruction": copy.deepcopy(SYS), "prompt": copy.deepcopy(PROMPT), "logRun": run, "aux": True}


# พอดแคสต์ข่าว: ท้ายแคปชันต้องมีที่มาและบอกว่าสร้างด้วย AI เหมือนทางปกติ
NEWS = '\nที่มา: %s\nภาพและผู้ประกาศสร้างด้วย AI'
queue = next(o for o in d['ops'] if o['id'] == QUEUE)
sf = queue['spawn']['fields']
HAS_NEWS = app == 'podcast' and 'newsSrc' in json.dumps(sf['caption'])


def setter(i, out, src, where):
    cap = "{item.data.%s.caption}" % src
    if app == 'podcast':
        cap = {"op": "thaiSpace", "value": cap}
    if HAS_NEWS:
        cap = {"op": "concat", "parts": [cap, {"op": "block", "sep": "", "parts": [{"when": eq("{item.format}", "newsread"), "value": NEWS % "{item.capSrc}"}]}]}
    w = ["caption=", "data.%s.caption!=" % src]
    return {"id": i, "type": "transform", "over": "tasks", "out": out, "fn": "setFields", "pace": False, "where": w + where,
            "setFields": {"where": w, "fields": {"hashtags": "{item.data.%s.hashtags}" % src, "caption": cap}}, "aux": True}


AUTO = ["slots.video=", "status@idle,done"]
ops = [o for o in d['ops'] if o['id'] not in MINE]
at = next(i for i, o in enumerate(ops) if o['id'] == QUEUE) + 1
ops[at:at] = [
    llm(FILL, 'board', ["caption="] + AUTO, "คลิปนี้ยังไม่มีแคปชัน กำลังคิดให้อีกครั้ง…"),
    setter(SET, 'board', 'board', AUTO),
    llm(NEW, 'capNew', ["caption=", "status!=stale"], "กำลังคิดแคปชันใหม่…"),
    setter(SETNEW, '__capNew', 'capNew', []),
]
d['ops'] = ops

g = [x for x in d['auto']['productLoop']['gens'] if x not in MINE]
b = g.index(BOARD) + 1
d['auto']['productLoop']['gens'] = g[:b] + [FILL, SET] + g[b:]


# ---------- 2) จัดคิวซ้ำแล้วแคปชันที่เติมไว้ไม่หาย ----------
def keep(key):
    return {"op": "pluck", "from": "tasks", "by": "prod", "byId": "{item.fields.__parentId}", "sep": "", "tpl": cond(
        eq("{item.fields.clipIndex}", {"op": "add", "a": "{listIndex}", "b": 1}),
        {"op": "coalesce", "parts": ["{item.data.capNew.%s}" % key, "{item.data.board.%s}" % key], "default": ""}, "")}


def refill(key): return cond(eq("{item.fields.%s}" % key), keep(key), "{item.fields.%s}" % key)


if '"pluck"' not in json.dumps(sf['caption']):
    if app == 'podcast':
        old = json.dumps(sf['caption'], ensure_ascii=False)
        new = json.loads(old.replace('"{item.fields.caption}"', json.dumps(refill('caption'), ensure_ascii=False)))
        # บทไม่มีแคปชัน = ช่องต้องว่างจริง (เดิมข่าวเหลือแต่บรรทัดที่มา ระบบจึงมองว่ามีแคปชันแล้ว)
        sf['caption'] = cond(eq(refill('caption')), "", new)
    else:
        if sf['caption'] != '{item.fields.caption}':
            sys.exit('🔴 ช่อง caption ในคิวไม่ตรงที่รู้จัก')
        sf['caption'] = refill('caption')
    if sf['hashtags'] != '{item.fields.hashtags}':
        sys.exit('🔴 ช่อง hashtags ในคิวไม่ตรงที่รู้จัก')
    sf['hashtags'] = refill('hashtags')
if HAS_NEWS:
    sf['capSrc'] = '{parent.fields.newsSrc}'
    if 'capSrc' not in d['collections']['tasks']['fields']:
        d['collections']['tasks']['fields'].append('capSrc')

for t, v in (('opNames', 'กำลังคิดแคปชัน'), ('opIcons', 'chat')):
    if t in d.get('lookups', {}):
        for i in MINE:
            d['lookups'][t][i] = v


# ---------- 3) ปุ่มคิดบท (ทำมือ) เติมต่อให้เลย + กล่องว่าง ----------
def walk(o):
    yield o
    for v in (list(o.values()) if isinstance(o, dict) else o if isinstance(o, list) else []):
        yield from walk(v)


nbtn = 0
for o in walk(d['phases']):
    if isinstance(o, dict) and o.get('el') == 'gen-phase' and (o.get('ops') or [])[:2] == [PLAN, QUEUE]:
        o['ops'] = [x for x in o['ops'] if x not in MINE] + [FILL, SET]
        nbtn += 1

MARK = 'cap-empty'


def empty(extra=None):
    w = {"op": "and", "list": [eq("{item.caption}"), {"op": "not", "a": eq("{item.s1th}")}] + (extra or [])}
    return {"el": "box", "when": w, "className": MARK + " mt-2 flex flex-col gap-2 rounded-2xl border border-dashed border-[var(--ev-border)] bg-[var(--ev-surface)] p-3", "card": [
        {"el": "text", "value": "คลิปนี้ยังไม่มีแคปชัน", "className": "!text-[13px] !text-[var(--ev-text)] leading-relaxed text-center"},
        {"el": "retry-button", "op": NEW, "chain": [NEW, SETNEW], "label": "คิดแคปชันใหม่", "loadingLabel": "กำลังคิด…", "icon": "refresh", "variant": "ghost",
         "disabledWhen": {"op": "eq", "a": "{item.status}", "b": "stale"},
         "className": "w-full justify-center !min-h-[48px] !rounded-xl !text-[14px] !px-2 font-bold whitespace-nowrap border border-[var(--ev-border)] !bg-[var(--ev-bg)]"}]}


def is_box(o): return isinstance(o, dict) and o.get('el') == 'box' and o.get('when') == 'item.caption!=' and 'overflow-y-auto' not in o.get('className', '')


nbox = 0
for o in list(walk(d['phases'])):
    c = o.get('card') if isinstance(o, dict) else None
    if not isinstance(c, list):
        continue
    c[:] = [x for x in c if not (isinstance(x, dict) and str(x.get('className', '')).startswith(MARK))]
    i = next((k for k, x in enumerate(c) if is_box(x)), None)
    if i is not None:
        c.insert(i + 1, empty())
        nbox += 1
    if app == 'podcast' and o.get('when') == eq('{item.cv}', 'caption') and any(isinstance(x, dict) and x.get('el') == 'copy-button' for x in c):
        for x in c:   # แท็บแคปชันของพอดแคสต์: ว่าง = ซ่อนเนื้อเดิมกับปุ่มคัดลอก แล้วโชว์กล่องแทน
            if x.get('el') == 'copy-button' or (x.get('el') == 'box' and 'overflow-y-auto' in x.get('className', '')):
                x['when'] = 'item.caption!='
        for x in walk(c):   # ป้ายหัวแท็บ "พร้อมโพสต์" ขึ้นเฉพาะตอนมีแคปชันจริง
            if isinstance(x, dict) and x.get('el') == 'text' and x.get('value') == 'พร้อมโพสต์':
                x['when'] = 'item.caption!='
        c.append(empty())
        nbox += 1
want = 1 if app == 'podcast' else 2
if nbox != want or nbtn < 2:
    sys.exit('🔴 กล่อง %d (ต้อง %d) · ปุ่มคิดบท %d ไม่ครบ' % (nbox, want, nbtn))

open(path, 'w', encoding='utf-8').write(json.dumps(d, ensure_ascii=False, indent=FMT[0][0]) + FMT[0][1])
print('✅ %s · กล่องว่าง %d ที่ · ปุ่มคิดบท %d ปุ่ม' % (name, nbox, nbtn))

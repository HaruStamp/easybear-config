#!/usr/bin/env python3
# ⚠️ ONE-SHOT BOOTSTRAP — คลอด beauty-dev.json จาก minimal-dev.json (16 ธ.ค. 2569 · mxog158plo3o)
# หลังคลอด beauty-dev.json = source of truth ของตัวเอง · รันซ้ำ = ทับงานที่แก้ไปแล้ว (สคริปต์ปฏิเสธถ้าไฟล์มีอยู่ ใส่ --force เพื่อทับ)
# v1: เปลี่ยนตัวตน/ธีม/ชื่อ op + เปลี่ยนคำสไตล์มินิมอล→บิวตี้ + เติมกฎบิวตี้ใน brain · ยังไม่มีวนลูป+ซ้อนเสียง (งาน engine ถัดไป)
import json, os, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SRC, DST = os.path.join(ROOT, 'minimal-public.json'), os.path.join(ROOT, 'beauty-dev.json')
if os.path.exists(DST) and '--force' not in sys.argv:
    sys.exit('beauty-dev.json มีอยู่แล้ว — ใส่ --force ถ้าตั้งใจทับ')

raw = open(SRC, encoding='utf-8').read()
for a, b in [('mnPlan', 'btPlan'), ('mnTrans', 'btTrans'), ('mnTrA', 'btTrA'), ('mnQueue', 'btQueue'),
             ('mnBoard', 'btBoard'), ('mnVideo', 'btVideo'), ('mnCover', 'btCover'), ('brain.mn', 'brain.bt'),
             ('"mn":', '"bt":')]:
    raw = raw.replace(a, b)

# คำสไตล์ → บิวตี้ (ภาษาไทย)
for a, b in [
    ('สไตล์มินิมอลสแกนดิเนเวียนและโทนพาสเทล', 'สไตล์บิวตี้ผิวฉ่ำโทนพาสเทลนุ่ม'),
    ('มินิมอลสแกนดิเนเวียน', 'บิวตี้ผิวฉ่ำ'),
    ('สินค้าสไตล์มินิมอล', 'สินค้าบิวตี้'),
    ('บ้าน/สวนแบบมินิมอลอบอุ่น', 'ห้องน้ำ/โต๊ะเครื่องแป้งแสงธรรมชาติ'),
    ('ทุกแบบยังเป็นมินิมอล', 'ทุกแบบยังเป็นบิวตี้โฟกัสผิวและสินค้า'),
    ('หมีแว่น มินิมอล', 'หมีแว่น บิวตี้'),
    ('EasyBear Minimal', 'EasyBear Beauty'),
]:
    raw = raw.replace(a, b)
# คำสไตล์ → บิวตี้ (อังกฤษใน prompt วิดีโอ/ภาพ)
for a, b in [
    ('A minimal commercial of approximately 10 seconds', 'A beauty product close-up commercial of approximately 10 seconds'),
    ('A minimal commercial, ~10 s,', 'A beauty product close-up commercial, ~10 s,'),
    ('A minimal product video, ~10 s,', 'A beauty product close-up video, ~10 s,'),
    ('Scandinavian pastel look', 'dewy glossy skin, soft pastel beauty look'),
    ('Scandinavian', 'beauty-editorial'),
    ('beauty-editorial Minimal', 'beauty-editorial'),
    ('"minimal-clip"', '"beauty-clip"'),
    ('cozy lived-in minimal home/garden (Pinterest/MUJI/IKEA)', 'bright bathroom or vanity table (Pinterest beauty vlog)'),
]:
    raw = raw.replace(a, b)

cfg = json.loads(raw)
ACCENT, ACCENT_D = '#d6457f', '#ee5f98'   # ชมพูบิวตี้ — แยกจากมินิมอล(ฟ้า)
def repaint(n):
    if isinstance(n, dict): return {k: repaint(v) for k, v in n.items()}
    if isinstance(n, list): return [repaint(v) for v in n]
    if isinstance(n, str):
        return (n.replace('#2f7fe8', ACCENT).replace('#3f8ef0', ACCENT_D))
    return n
cfg['theme'] = repaint(cfg['theme'])
cfg['title'] = 'หมีแว่น บิวตี้'
cfg['icon'] = 'face_retouching_natural'
cfg['app'] = {'id': 'beauty', 'name': 'หมีแว่น บิวตี้'}
cfg['home']['title'] = 'หมีแว่น บิวตี้'
cfg['home']['tag'] = 'EasyBear Beauty'
cfg['home']['description'] = ('หมีผู้ช่วยทำคลิปรีวิวสินค้าบิวตี้ — แนบรูปสินค้า ใส่จุดเด่น '
                              'แล้วให้หมีทำคลิปโฟกัสใบหน้า ผิว ริมฝีปาก มือถือสินค้า พร้อมบทพากย์ให้จบ')

BEAUTY_RULES = """

กฎเฉพาะคลิปบิวตี้ (สำคัญกว่ากฎทั่วไปหากขัดกัน):
- โฟกัสใกล้ ๆ: ครึ่งล่างของใบหน้า ริมฝีปาก ดวงตา/คิ้ว หรือผิวแก้ม ตามชนิดสินค้า · ไม่ถ่ายไวด์เห็นทั้งตัว
- มือที่ทำเล็บเรียบร้อยถือสินค้าให้เห็นฉลากด้านหน้าตลอดคลิป · นิ้วครบ ห้าม แปลก
- ผิวฉ่ำโกลว์ธรรมชาติ ไม่เกลี่ยแก้ไขเกินจริง · ปากไม่ขยับพูด (เสียงพากย์เล่าแยก)
- ไม่มีข้อความบนภาพ · ไม่มีโลโก้แปลกปลอม
- ห้ามอ้างสรรพคุณทางการแพทย์/รักษา: ห้ามคำว่า รักษา หาย ลดสิว ขาวใน X วัน 100% ปลอดภัยที่สุด อย. (ถ้าผู้ใช้ไม่ได้ระบุ) · พูดเฉพาะความรู้สึกและผลที่เห็นหลังใช้ เช่น เนียน ฉ่ำ ติดทน
- บทพูดจังหวะต่อเนื่อง ประมาณ 20-40 วินาทีเมื่อต่อลูป 10 วินาทีซ้ำ"""
for k in list(cfg['brain'].get('bt', {}).keys()):
    if k in ('sys', 'sysEN') and isinstance(cfg['brain']['bt'][k], str):
        cfg['brain']['bt'][k] += BEAUTY_RULES

cfg['lookups']['opNames'] = {  # คงชื่อเดิมแต่ย้าย key
    ('bt' + k[2:] if k.startswith('mn') else k): v for k, v in cfg['lookups']['opNames'].items()}

json.dump(cfg, open(DST, 'w', encoding='utf-8'), ensure_ascii=False)
print('wrote', DST, os.path.getsize(DST))

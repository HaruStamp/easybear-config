#!/usr/bin/env python3
# ประกอบไฟล์ตัวลูกค้ารอบหน้า (หลัง 26 ธ.ค.) ลงโฟลเดอร์ใหม่ ไม่แตะไฟล์ใน repo · พิมพ์ sha256 ให้หัวหน้าแผนกเทียบ
# ใช้: next-round-public.py <โฟลเดอร์ปลายทางที่ยังไม่มี>
# ขั้น: ตัวลูกค้าบน origin/main → [รอบ 26 ธ.ค. ถ้ายังไม่ขึ้น] → บิวตี้ r26 r27 → กฎห้ามอ้าง/ห้ามแต่ง → เติมแคปชัน
import hashlib, os, shutil, subprocess, sys

HERE = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.dirname(HERE)
out = os.path.abspath(sys.argv[1])
os.makedirs(out)   # มีอยู่แล้ว = ล้ม ไม่ทับของเดิม
work = os.path.join(out, 'as-dev')
os.makedirs(work)
APPS = ['hardsell', 'minimal', 'beauty', 'showhow', 'podcast']
OK26 = {'minimal': 'dccf0938', 'beauty': '871c9c23', 'hardsell': 'b40b8b5c', 'showhow': '0045af7f'}   # หัวหน้าแผนกอนุมัติ 25 ธ.ค.


def run(script, *a, cwd=REPO):
    r = subprocess.run([sys.executable, os.path.join(HERE, script), *a], cwd=cwd, capture_output=True, text=True)
    if r.returncode:
        sys.exit('🔴 ' + script + ' ' + r.stdout + r.stderr)


def pub(a): return os.path.join(out, a + '-public.json')
def sha(p): return hashlib.sha256(open(p, 'rb').read()).hexdigest()


for a in APPS:
    open(pub(a), 'wb').write(subprocess.run(['git', 'show', 'origin/main:%s-public.json' % a], cwd=REPO, capture_output=True, check=True).stdout)
F = '--allow-public'
if sha(pub('minimal'))[:8] != OK26['minimal']:
    run('minimal-v73-gallery-caption.py', pub('minimal'), F)
if sha(pub('beauty'))[:8] != OK26['beauty']:
    for s in ('beauty-r22-two-hands.py', 'beauty-r23-pov-pink.py', 'beauty-r24-pov-rescript.py', 'beauty-r25-old-save.py', 'gallery-caption.py'):
        run(s, pub('beauty'), F)
for a in ('hardsell', 'showhow'):
    if sha(pub(a))[:8] != OK26[a]:
        run('gallery-caption.py', pub(a), F)
for a, h in OK26.items():
    if sha(pub(a))[:8] != h:
        sys.exit('🔴 %s ฐานรอบ 26 ธ.ค. ไม่ตรงที่อนุมัติ: %s' % (a, sha(pub(a))[:8]))
print('✅ ฐานรอบ 26 ธ.ค. ตรงที่อนุมัติครบ 4 แอป')

for s in ('beauty-r26-why-text.py', 'beauty-r27-video-all.py'):
    run(s, pub('beauty'), F)
# สคริปต์กฎอ่านชื่อ <แอป>-dev.json ตายตัว: รันในโฟลเดอร์ที่มีแต่สำเนาไฟล์ลูกค้า
for a in APPS:
    shutil.copy(pub(a), os.path.join(work, a + '-dev.json'))
run('no-real-shoot-claim.py', *APPS, cwd=work)
run('no-invent-stock-spec.py', cwd=work)
for a in APPS:
    shutil.move(os.path.join(work, a + '-dev.json'), pub(a))
    run('caption-refill.py', pub(a), F)
os.rmdir(work)
for a in APPS:
    print(a, sha(pub(a)))

#!/usr/bin/env python3
# กฎกลางแอปขายสินค้า: ภาพ/คลิปเป็น AI ห้ามบทอ้างว่าถ่ายจริง/ใส่จริง (หัวหน้าแผนก my29dxv8b0qj 25 ธ.ค. · เจอแคปชัน "ถ่ายจากงานจริง")
# แตะเฉพาะ systemInstruction ของคำสั่งเขียนบท · รันซ้ำได้ · ใช้: python3 scripts/no-real-shoot-claim.py [แอป ...]
import json,sys
RULE=('\n\nกฎห้ามอ้างว่าเป็นของจริง (ใช้ทุกคลิป ทั้งแบบมีรูปและไม่มีรูปสินค้า): ภาพและคลิปนี้สร้างด้วย AI '
 'ห้ามอ้างว่า ถ่ายจากงานจริง ถ่ายจริง ใส่จริง ลองใช้จริง ภาพจากของจริง ตรงปก รีวิวจากผู้ใช้จริง หรือคำความหมายเดียวกันทั้งไทยและอังกฤษ (real photo, filmed for real, actually worn, real customer review) '
 'ในทุกช่องที่ตอบ: บทพูด ข้อความบนจอ ชื่อคลิป เรื่องย่อ แคปชัน แฮชแท็ก')
OLD_FASHION=' never claim it is filmed from the real item (no ถ่ายจากงานจริง ของจริง ตรงปก);'
APPS={'beauty':('btPlan',24),'minimal':('mnPlan',24),'podcast':('mnPlan',24),'showhow':('mnPlan',3),'hardsell':('mnPlan',8),'fashion':('mnPlan',0)}
def find(o,i):
    if isinstance(o,dict):
        if o.get('id')==i and o.get('type')=='llm': return o
        o=list(o.values())
    if isinstance(o,list):
        for v in o:
            r=find(v,i)
            if r: return r
enc=lambda s: json.dumps(s,ensure_ascii=False)
for a in sys.argv[1:] or APPS:
    op,i=APPS[a]; p=f'{a}-dev.json'; raw=open(p,encoding='utf-8').read()
    leaf=find(json.loads(raw),op)['systemInstruction']['parts'][i]
    if RULE.strip() in leaf: print(a,'มีแล้ว'); continue
    if a=='fashion':
        mark='scenes, speech, on-screen text).\n'
        assert leaf.count(mark)==1 and leaf.count(OLD_FASHION)==1
        new=leaf.replace(OLD_FASHION,'').replace(mark,mark.rstrip('\n')+RULE.replace('\n\n','\n')+'\n')
    else: new=leaf+RULE
    assert raw.count(enc(leaf))==1,(a,raw.count(enc(leaf)))
    raw=raw.replace(enc(leaf),enc(new)); json.loads(raw)
    open(p,'w',encoding='utf-8').write(raw); print(a,'ใส่แล้ว')

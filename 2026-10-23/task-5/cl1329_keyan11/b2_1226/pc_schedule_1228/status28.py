from pathlib import Path
import hashlib
D=Path(__file__).resolve().parent
T=D.parents[2]
A=T/'cl_mainline_coord_resume_20261226/takeover'
def ck(k,x,y):
    print(k,'observed',x,'expected',y,flush=True)
    if x!=y: raise SystemExit(1)
def read(p,h):
    ck('present '+str(p.relative_to(T)),p.is_file(),True)
    b=p.read_bytes()
    ck(p.name,hashlib.sha256(b).hexdigest(),h)
    return b.decode('utf-8-sig').splitlines()
def pair(p,h,c):
    r=read(p.with_name('CLAIMS_'+p.stem+'.txt'),c)
    ck('tail',r[-1],'RESULT: PASS')
    ck('binding',r[1],'draft sha256 after fill: '+h)
    return read(p,h)
doc=pair(A/'RESOURCE_RULE_PARALLEL_20261228.md','ba82b6c0aad7df623d8841e12e8d67a73e10cbb216be64f46c9d9b9d3a294d9d','643c8334b5d154ee0d7119ef7486e0d4906e22a29717fb9c5217ffd4c573a7a3')

import re
names=['STATUS_CUSTODY_ORDERS_20261227.md','QUEUE_FALLBACK_SUPP02_20261226.md','TAKEOVER_RECEIPTS_20261226_r2.md','RECEIPT_R5_FOUR_AND_WATCH_20261226_r3.md','RECEIPT_CARD27_BYTE27_20261227.md','RECEIPT_WOMD_FOUR_FIELDS_PC_20261227.md','DISPATCH_R5_FOUR_CHECKS_SYNTH_PC_20261226.md']
ignore=re.compile('Dense|donor|私件|密文|借菜单|/home/|/mnt/|查看器|受限|单行|封存|研究数值|私表|trace.cuts',re.I)
for p in sorted(A.glob('*.md')):
    if ignore.search(p.name) or re.search('PRIVATE|SECRET|MTR|HOLDOUT|TRUTH|SEALED|RESTRICTED',p.name,re.I):continue
    if re.search('^.*(?:NDP|CUSTODY|FOLD|R5|B3|FALLBACK|PAIR|SAME|UPPER|BOUND|BAND|TOP1|FIRST|MECHANISM|LEGACY|OLD_CELL|WOMD|FOUR|BIND|BYTE27).*md$',p.name,re.I): print('candidate title',p.name)
for k,n in enumerate(names):
    p=A/n
    r=p.with_name('CLAIMS_'+p.stem+'.txt')
    print('ADMIN',n)
    if not r.is_file():
        print('not submitted as evidence',n)
        continue
    v=r.read_text('utf-8-sig').splitlines()
    ck('tail',v[-1],'RESULT: PASS')
    x=p.read_bytes()
    ck('draft',v[1],'draft sha256 after fill: '+hashlib.sha256(x).hexdigest())
    for i,row in enumerate(x.decode('utf-8-sig').splitlines(),1):
        if row.startswith(chr(96)*3+'claims'):break
        if not row.strip() or row.startswith(('C0','| C','[C0','- C0')):continue
        if k==2 and not (38<=i<=46 or re.search('科研[（(]11|同首选|配对带|第一步',row)):continue
        if k==3 and not (16<=i<=21):continue
        if k==4 and not (41<=i<=50):continue
        if k==5 and not (20<=i<=24):continue
        if k==6 and not (10<=i<=14):continue
        for part in re.split('(?<=[。；])',row):
            if ignore.search(part):continue
            msg=re.sub(r'\[C\d+\]|[A-Fa-f0-9]{12,}|\S+[/\\]\S+|[-+]?\d+\.\d+', '',part)
            print(i,msg[:290])
print('Administrative wording only, no downstream references or research files')

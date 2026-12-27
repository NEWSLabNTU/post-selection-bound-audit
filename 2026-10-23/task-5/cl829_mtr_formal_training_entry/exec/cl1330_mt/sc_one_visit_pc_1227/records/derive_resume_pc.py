from pathlib import Path
import sys,hashlib,json,re,os
src=Path(__file__).resolve()
home=src.parent.parent
root=home.parents[3]
rec=home/'records'
out=(rec/(src.stem+'.txt')).open('x',encoding='utf8')
def say(*x):print(*x,file=out,flush=True)
def sha(x):return hashlib.sha256(x).hexdigest()
def ck(name,a,b):
    say(name,'observed',a,'expected',b)
    if a!=b:raise SystemExit(2)
ck('script',sha(src.read_bytes()),sys.argv[1])

import difflib,traceback
sys.excepthook=lambda t,e,b:traceback.print_exception(t,e,b,file=out)
for rel,h in [["cl_mainline_coord_resume_20261226\\takeover\\CLAIMS_RECOVERY_MTR_SCG_12747_PC_20261227.txt","fd4c2b31c52e58def41d3ff1423b1f5ae02fdd64ebf1d1ab112c70f627741e93"],["cl_mainline_coord_resume_20261226\\takeover\\RECOVERY_MTR_SCG_12747_PC_20261227.md","228f9cef35bec4649197fe8ff7b4d5ac569fff1fcafb50b2bef30ae56ae90007"]]:
    raw=(root/rel).read_bytes()
    ck(rel,sha(raw),h)
claims=raw.decode('utf-8-sig').split(chr(96)*3+'claims\n')[1].split(chr(96)*3)[0].strip().splitlines()
ck('bindings',len(claims),26)
pins={}
for line in claims:
    k,t,file,pin=line.split(' | ')
    ck(k+' '+file,sha((root/file[3:]).read_bytes()),pin)
    pins[k]=(root/file[3:],pin)
for k in (1641,1662,1678):
    c=pins['C'+str(k)][0].read_bytes()
    ck(str(k)+' last',c.splitlines()[-1],b'RESULT: PASS')
    ck(str(k)+' bound',pins['C'+str(k-1)][1].encode() in c,True)
ck('owner ID',json.loads(pins['C1680'][0].read_bytes())['message']['id'],'01a2b6de-4618-7c31-9ed8-2fab82641a96')
say('Reason: independent location per recovery L7. Copy accepted receiver, replacing the one local leaf literal only. No edit to existing files.')
old,pin=pins['C1586']
a=old.read_bytes()
before=b'mtr_womd_sc_visit_1227'
after=b'mtr_womd_sc_resume_1227'
ck('source occurrence',(a.count(before),a.count(after)),(1,0))
ck('source line',a.splitlines()[31],b"    pc.TARGET=pc.PRIVATE/'"+before+b"'")
b=a.replace(before,after,1)
ck('undo',sha(b.replace(after,before,1)),pin)
dest=home/'visit_receive_resume.py'
diff=rec/'resume_leaf.diff'
with diff.open('xb') as f:
    f.writelines(difflib.diff_bytes(difflib.unified_diff,a.splitlines(True),b.splitlines(True),old.name.encode(),dest.name.encode()))
with dest.open('xb') as f:f.write(b)
say(diff,sha(diff.read_bytes()))
say(diff.read_text(encoding='utf-8'))
ck('original',sha(old.read_bytes()),pin)
ck('resume',sha(dest.read_bytes()),sha(b))
ck('after',sha(src.read_bytes()),sys.argv[1])
say('RESULT: PASS')

"""P06 29L list delta. Assigned sources only, no operational invocation."""
from pathlib import Path
import sys, hashlib, json, re
W=Path(__file__).resolve().parent
T=W.parents[5]
pins={
 "C6832":["cl1332_mtr_nuplan_118/primary_29a/env_29h/29i/29l/control_list_r2/records/raw_objects.txt","b0b72f4b75f66996e4bb10153aca54cd94c66dfbfdf1ba0ab55488e57cf271c3"],
 "C6813": [
  "cl1332_mtr_nuplan_118/primary_29a/env_29h/29i/29l/P06_DEPLOY_DELTA_29L.sh",
  "a968c7455a009c613512c632aace4b6ce026004f9cf14c7c9013b7dd7be84660"
 ],
 "C6815": [
  "cl1332_mtr_nuplan_118/primary_29a/env_29h/29i/29l/accept_next29l.py",
  "4d0e976997bab3eb16c99c00798e5cff6e5ac8697eac10761cbd9a04316edd05"
 ],
 "C6816": [
  "cl1332_mtr_nuplan_118/primary_29a/env_29h/29i/29l/records/accept_next29l.txt",
  "1be56697863fd7a9a24c6c89c17ec6f07ff2b927693f1d553bc9082a69f7dabc"
 ],
 "C6818": [
  "cl1332_mtr_nuplan_118/primary_29a/env_29h/29i/29l/records/diag_frame29l.txt",
  "80a76adc5a5157a4236d366aca379c5389395f4ea7989ab75ca80095233399b3"
 ]
}
def sha(b):return hashlib.sha256(b).hexdigest()
with (W/'records/compare_raw.txt').open('x',encoding='utf-8') as out:
    def log(*args):print(*args,file=out,flush=True)
    def eq(k,a,b):
        log(k,'observed',a,'expected',b)
        if a!=b:raise SystemExit(k)
    def raw(k):
        path,pin=pins[k]
        b=(T/path).read_bytes()
        eq(k+' '+path,sha(b),pin)
        return b
    def lines(k):return raw(k).decode('utf-8-sig').splitlines()
    def pair(d,c):
        r=lines(c)
        eq(c+' last',r[-1],'RESULT: PASS')
        eq(c+' filled',[x for x in r if x.startswith('draft sha256 after fill:')],['draft sha256 after fill: '+pins[d][1]])
        return lines(d)
    def me():eq('self',sha(Path(__file__).read_bytes()),sys.argv[1])
    import ast
    me()
    for key in ['C6813','C6815','C6816','C6818']:raw(key)
    rows=lines('C6832')
    eq('original example completed',rows[20],'fixture raw rc 0')
    def grab(i,label):
        row=rows[i-1]
        if not row.startswith(label):raise SystemExit('raw label')
        return ast.literal_eval(row[len(label):])
    for i,name in enumerate(('kind','host','step','seed','control','control_ids','files')):
        a=grab(23+2*i,'raw candidate '+name+' ')
        b=grab(24+2*i,'raw hand example '+name+' ')
        if name=='control_ids':
            eq('original raw identity representation',a,[(44,102),(44,103)])
            eq('original hand identity representation',b,[[44,102],[44,103]])
            eq('same identity values once listed',[list(v) for v in a],b)
        else:
            eq('same field '+name,a==b and type(a) is type(b),True)
    first=grab(37,'raw candidate serialization ')
    hand=grab(38,'raw hand serialization ')
    eq('byte equality of the complete original frames',first==hand,True)
    eq('whole frame SHA-256',sha(first),sha(hand))
    me()
    log('RESULT: PASS')
print('Original PC representations only.')

"""P06 29J. Raw diagnosis only. Assigned sources only, no operational invocation."""
from pathlib import Path
import sys, hashlib, json, re
W=Path(__file__).resolve().parent
T=W.parents[4]
pins={
 "C6147": [
  "cl1332_mtr_nuplan_118/primary_29a/env_29h/29i/29j_r2/accept_29j.py",
  "377b44e4ba52936118b9b4ddf22ffa59af5c4ad44a727d7a0d243732a0e902b0"
 ]
}
def sha(b):return hashlib.sha256(b).hexdigest()
with (W/'records/diag_case410.txt').open('x',encoding='utf-8') as out:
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
    me()
    record=T/pins['C6147'][0]
    raw_output=record.parent/'records/accept_29j.txt'
    result=raw_output.read_bytes()
    log('original',raw_output,sha(result))
    log('original script',record,sha(record.read_bytes()))
    for i,s in enumerate(record.read_text(encoding='utf8').splitlines(),1):
        if ('return [raw_disk' in s or 'raw_disk =' in s or 'rows.append(' in s or 'return dict(scope=scope,origin=' in s or
            'other_body' in s or 'def inputs(' in s or 'args = inputs(' in s or 407<=i<=415):
            log('source',i,s)
    for i,s in enumerate(result.decode('utf8').splitlines(),1):
        if s.startswith('R') or i>=70 or s.startswith('self '):log('output',i,s)
    me()
print('P06 29J retained script and output, no import or case execution.')

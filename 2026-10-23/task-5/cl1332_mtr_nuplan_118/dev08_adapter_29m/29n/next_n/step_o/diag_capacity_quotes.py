"""29O P12 and P06 local engineering. Assigned sources only, no operational invocation."""
from pathlib import Path
import sys, hashlib, json, re
W=Path(__file__).resolve().parent
T=W.parents[4]
pins={
 "C6139": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/runtime/capacity_29n.sh",
  "1b524cce5f8703ef36f9a1a318ebb16c85717a8501a210a6cf2529172c40f4ad"
 ],
 "C8406": [
  "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/capacity_29o.sh",
  "fca4b4cbc9bbb9cfe54214fb7a9622b45c7c819ae0666e5a83c18c38220782a8"
 ],
 "C8408": [
  "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/accept_capacity_o.py",
  "989c6d18dfd1829471616503a13c216162b271c2fd7198b3f4416e333b3088ac"
 ],
 "C8412": [
  "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/records/accept_capacity_o.txt",
  "d2bad339317dc0c45f0fbd28358f3d3a661f0bd5cfba0b3b7d1ff6fe473bee35"
 ]
}
def sha(b):return hashlib.sha256(b).hexdigest()
(W/'records').mkdir(exist_ok=True)
with (W/'records/diag_capacity_quotes.txt').open('x',encoding='utf-8') as out:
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
    for k in ('C6139','C8406'):
        buf=raw(k)
        for i,r in enumerate(buf.splitlines(True),1):
            if b"'" in r:
                log(k,'line',i,'bytes',repr(r),'quote columns',[j+1 for j,v in enumerate(r) if v==39])
        log(k,'bytes',len(buf),'CR',buf.count(b'\r'),'LF',buf.count(b'\n'),'total quotes',buf.count(b"'"))
    for k in ('C8408','C8412'):
        for i,r in enumerate(raw(k).splitlines(True),1):
            if b'A.byte form' in r or b'A.original' in r:log(k,i,repr(r))
    me()

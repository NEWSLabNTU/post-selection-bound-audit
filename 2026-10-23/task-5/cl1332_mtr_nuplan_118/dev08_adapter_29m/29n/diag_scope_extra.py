"""Primary 29N item 1. Assigned sources only, no operational invocation."""
from pathlib import Path
import sys, hashlib, json, re
W=Path(__file__).resolve().parent
T=W.parents[2]
pins={
 "C7862": [
  "cl_mainline_coord_resume_20261226/takeover/P06_EXTRA_29N_ORDER_r3.md",
  "539d5f954e8040e9edf8de2e38ad9704754bc423185b68f2497a74382d25f9a9"
 ],
 "C7866": [
  "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/pre_extra_n.py",
  "8e3e5ee61ce9f619a6c4eaf8aa740a67e188e97122d5627dfa7bbd894ec77e5a"
 ],
 "C7867": [
  "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/records/pre_extra_n.txt",
  "abe777aa1a7106510afaa242292a7002bb1a912f687aa5b67f6f89d5dd1f3ec5"
 ],
 "C7868": [
  "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/records/extra_pre_exit.txt",
  "2e965b9c81ffbcae455d1e57d42eb9ff8c136f080070f9b39bdf2ad869a9cf40"
 ]
}
def sha(b):return hashlib.sha256(b).hexdigest()
with (W/'records/diag_scope_extra.txt').open('x',encoding='utf-8') as out:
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
    for k in pins:
        for i,b in enumerate((T/pins[k][0]).read_bytes().splitlines(),1):
            if (k=='C7862' and i==4 or k=='C7866' and b"eq('scope'," in b or k=='C7867' and b'scope observed' in b or k=='C7868'):log(k,i,b.decode('utf-8'))

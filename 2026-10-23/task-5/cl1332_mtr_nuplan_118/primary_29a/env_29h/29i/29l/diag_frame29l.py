"""P06 29L. Assigned sources only, no operational invocation."""
from pathlib import Path
import sys, hashlib, json, re
W=Path(__file__).resolve().parent
T=W.parents[4]
pins={
 "C6813": [
  "cl1332_mtr_nuplan_118/primary_29a/env_29h/29i/29l/P06_DEPLOY_DELTA_29L.sh",
  "a968c7455a009c613512c632aace4b6ce026004f9cf14c7c9013b7dd7be84660"
 ],
 "C6814": [
  "cl1332_mtr_nuplan_118/primary_29a/env_29h/29i/29l/read_delta29l.py",
  "f6947a1b0b27db2325f021f545de3f0c20785fa780482757d7c0b6a57c5dde2f"
 ],
 "C6815": [
  "cl1332_mtr_nuplan_118/primary_29a/env_29h/29i/29l/accept_next29l.py",
  "4d0e976997bab3eb16c99c00798e5cff6e5ac8697eac10761cbd9a04316edd05"
 ],
 "C6816": [
  "cl1332_mtr_nuplan_118/primary_29a/env_29h/29i/29l/records/accept_next29l.txt",
  "1be56697863fd7a9a24c6c89c17ec6f07ff2b927693f1d553bc9082a69f7dabc"
 ],
 "C6820": [
  "cl1332_mtr_nuplan_118/primary_29a/env_29h/29i/29l/PLAN_ORIGIN_29L.md",
  "4295f2d5ef77535f6d47e2b5e54f7b0ad127439a134591f9f9fd683228a7304e"
 ]
}
def sha(b):return hashlib.sha256(b).hexdigest()
with (W/'records/diag_frame29l.txt').open('x',encoding='utf-8') as out:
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
    # Raw source text, the saved first return and a display of Python JSON representations.
    # No import or invocation of either entry, no run of the acceptance script.
    me()
    for k,ranges in [('C6816',[(200,204)]),('C6815',[(334,336),(344,351),(366,374),(425,431),(449,453)]),
                     ('C6813',[(88,90),(115,120),(128,133),(166,167),(185,188)]),
                     ('C6814',[(16,22),(26,34)]),('C6820',[(10,15)])]:
        rows=lines(k)
        for a,b in ranges:
            for n in range(a,b+1):log(k,n,rows[n-1])
    for raw_ids in [[(44,102),(44,103)],[[44,102],[44,103]]]:
        log('exemplar',repr(raw_ids),type(raw_ids[0]),repr((json.dumps(raw_ids,sort_keys=True,separators=(',',':'))+'\n').encode('ascii')))
    me()

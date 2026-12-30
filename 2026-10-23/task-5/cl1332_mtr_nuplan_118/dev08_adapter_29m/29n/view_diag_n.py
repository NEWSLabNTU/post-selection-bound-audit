"""Primary 29N item 1. Assigned sources only, no operational invocation."""
from pathlib import Path
import sys, hashlib, json, re
W=Path(__file__).resolve().parent
T=W.parents[2]
pins={
 "C7603": [
  "cl1332_mtr_nuplan_118/primary_29n/records/step0_29n.txt",
  "90681990b6686e00516dc8bc617bd32b2d81ff9f1ff12e4e70a187d1ea22a926"
 ],
 "C7676": [
  "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/records/check_mode_29n.txt",
  "e88f31ad8ac191fe542b4dd96e8a1f85aabbd7eec6953bfef21b6c30db785f7a"
 ],
 "C7665": [
  "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/RETURN_ENTRY_29N.md",
  "b2cc870bd45469de8b3b41e6ece1c37f625c74a19c09a6fe0c1f677b6de56480"
 ],
 "C7913": [
  "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/records/scan_field_n.txt",
  "b2545d019dfaa5d370c71649418292f80a86e2864dd0edd43fe818cba128b963"
 ]
}
def sha(b):return hashlib.sha256(b).hexdigest()
with (W/'records/view_diag_n.txt').open('x',encoding='utf-8') as out:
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
    for k,v in pins.items():log(k,v[0],(T/v[0]).read_bytes().splitlines()[0])

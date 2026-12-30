"""Primary 29N item 1. Assigned sources only, no operational invocation."""
from pathlib import Path
import sys, hashlib, json, re
W=Path(__file__).resolve().parent
T=W.parents[2]
pins={
 "C5460": [
  "cl1332_mtr_nuplan_118/primary_29a/env_29h/29i/29l/control_list_r2/P06_DEPLOY_DELTA_29L_r2.sh",
  "e0bad52faca36a30b4c92c1b71a5508461badb1e32e58743692fccf646d60b1a"
 ],
 "C7696": [
  "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/P07_VERSION_29N.sh",
  "725b1c646f38800bbfe41d199abdfd16242dada4f46d911b0b5574c2fea43800"
 ],
 "C7852": [
  "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/accept_n07.py",
  "eb5a80433d5a1bf74959cf66d5812806b12597c32061a4549f179d1616df8a73"
 ],
 "C7853": [
  "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/records/accept_n07.txt",
  "5ff32752c7f77480f1db3351187a5feafcc1f59ffd9528c9424ac6ce79555398"
 ],
 "C7858": [
  "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/records/exit07_versions.txt",
  "7b2bf335190218604e0d76bb46f00a347b831b6360e1130b841447b57469f3bd"
 ]
}
def sha(b):return hashlib.sha256(b).hexdigest()
with (W/'records/diag_edges07.txt').open('x',encoding='utf-8') as out:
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
        for i,t in enumerate((T/pins[k][0]).read_text(encoding="utf-8").splitlines(),1):
            if k=='C7858' or any(s in t for s in ('edges.append(', 'sources[key]', 'path_change', 'changed', 'st_ctime_ns', 'def file_id','for fd,parent','for fd, parent','file_id(')):
                log(k,i,t)

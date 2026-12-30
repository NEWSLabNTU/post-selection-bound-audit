"""Primary 29N item 1. Assigned sources only, no operational invocation."""
from pathlib import Path
import sys, hashlib, json, re
W=Path(__file__).resolve().parent
T=W.parents[2]
pins={
 "C5838": [
  "cl_mainline_coord_resume_20261226/takeover/capacity_offline_29n.py",
  "dcd1cccfbff05620f94e3a7c91943129ef93cde1245744ee74ea812f4e7c2fab"
 ],
 "C5839": [
  "cl_mainline_coord_resume_20261226/takeover/records/capacity_offline_29n.txt",
  "49ac6adacd35f3e110233d5b00fd2155e539d1477c760d93b278b95296fb2647"
 ],
 "C7634": [
  "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/accept_capacity.py",
  "4ed53e30182ca27411c9033b9917e619e35464b0c538fbb53006efceda63f261"
 ],
 "C7637": [
  "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/records/accept_capacity.txt",
  "31636c522191333fd4960cb1a56dbb0fa2dbf0177c4ee8aa50709982c2636fb5"
 ],
 "C7638": [
  "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/records/accept_capacity_exit.txt",
  "4afdd809c77310c598d374137307962953d0aa51b9e574e6dc6f2b6a6892f2bd"
 ]
}
def sha(b):return hashlib.sha256(b).hexdigest()
with (W/'records/diag_capacity.txt').open('x',encoding='utf-8') as out:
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
    for k,words in [('C5838',('ACCEPTED_CHECK','len(pins)','len(refs)','len(fixed)')),('C5839',('ACCEPTED_CHECK',)),('C7634',('original static review',)),('C7637',('original static review',)),('C7638',('exit_code',))]:
        data=(T/pins[k][0]).read_bytes()
        log(k, pins[k][0], 'raw sha256',sha(data))
        for i,line in enumerate(data.splitlines(keepends=True),1):
            if any(v.encode() in line for v in words):log('raw',k,i,repr(line))
    me()

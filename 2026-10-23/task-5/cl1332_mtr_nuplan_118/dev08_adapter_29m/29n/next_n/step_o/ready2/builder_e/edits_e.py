"""29O P12 and P06 local engineering. Assigned sources only, no operational invocation."""
from pathlib import Path
import sys, hashlib, json, re
W=Path(__file__).resolve().parent
T=W.parents[6]
pins={
 "C8700": [
  "cl_mainline_coord_resume_20261226/takeover/PRIMARY_PREP_LIVE_LINKS_29O.md",
  "71dab0e3cdd06edab71606e4262862c4d4160c4b21691e436d59461e08fde57d"
 ],
 "C8701": [
  "cl_mainline_coord_resume_20261226/takeover/CLAIMS_PRIMARY_PREP_LIVE_LINKS_29O.txt",
  "3f67eee2372fb98f68883a1a0f93dbfbdde4d4eb7a7a9d0591bcbea83defd637"
 ],
 "C8805": [
  "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/ready2/diag_builder.py",
  "4ff3e66c22c2d0e7697c74da0041829e60504637352a9f208b7d5c08210f1b27"
 ],
 "C8806": [
  "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/ready2/records/diag_builder.txt",
  "f372541880b46f2f3c0d395060f272c50b42fdfb4a0fd30261111c3b263299f5"
 ],
 "C8807": [
  "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/ready2/records/builder_first.js.txt",
  "1dedadd0a78fdfb961644818d954f039768143416539ce5ddcad3aaed0745a07"
 ],
 "C8808": [
  "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/ready2/records/builder_first_error.txt",
  "e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855"
 ],
 "C8809": [
  "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/ready2/records/diag_builder_exit.txt",
  "580dfbac98ed872b0cbcd74a4c168eadcb3199bd2c65c7a5cf577818c8cac9fc"
 ],
 "C8810": [
  "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/ready2/builder_e/REASON.txt",
  "cfd0ce2c111a39a7a2255bc5aa28b4636e8976edaf057a7fc2a4963703f67d5a"
 ]
}
def sha(b):return hashlib.sha256(b).hexdigest()
(W/'records').mkdir(exist_ok=True)
with (W/'records/edits_e.txt').open('x',encoding='utf-8') as out:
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
    import difflib
    me()
    for k in pins:raw(k)
    def pair_edit(k,new,stem,changes):
        old=raw(k).decode('utf8')
        result=old
        for before,after,count in changes:
            eq(stem+' edit '+before,result.count(before),count)
            result=result.replace(before,after)
        delta=''.join(difflib.unified_diff(old.splitlines(True),result.splitlines(True),pins[k][0],new))
        for p,t in [(W/new,result),(W/'records'/(stem+'.diff'),delta)]:
            with p.open('xb') as f:f.write(t.encode('utf8'))
            eq('saved '+p.name,sha(p.read_bytes()),sha(t.encode('utf8')))
        log(stem,delta)
    pair_edit('C8805','diag_builder_e.py','diagnostic',[
        ('T=W.parents[5]','T=W.parents[6]',1),
        ("'records/diag_builder.txt'","'records/diag_builder_e.txt'",1),
        ("msg.encode('utf-8')","json.dumps(msg,ensure_ascii=False).encode('utf-8')",1)])
    pair_edit('C8807','builder_r2.js.txt','builder',[
        ("JSON.parse(JSON.parse(eval(load('hotN'))","JSON.parse(eval(load('hotN'))",2),
        (".spec_template).",".spec_template.",2)])
    me()
    log('RESULT: PASS')

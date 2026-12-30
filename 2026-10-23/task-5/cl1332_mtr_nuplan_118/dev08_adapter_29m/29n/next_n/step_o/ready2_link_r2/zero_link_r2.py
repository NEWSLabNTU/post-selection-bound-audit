"""29O P12 and P06 local engineering. Assigned sources only, no operational invocation."""
from pathlib import Path
import sys, hashlib, json, re
W=Path(__file__).resolve().parent
T=W.parents[5]
pins={
 "C8700": [
  "cl_mainline_coord_resume_20261226/takeover/PRIMARY_PREP_LIVE_LINKS_29O.md",
  "71dab0e3cdd06edab71606e4262862c4d4160c4b21691e436d59461e08fde57d"
 ],
 "C8701": [
  "cl_mainline_coord_resume_20261226/takeover/CLAIMS_PRIMARY_PREP_LIVE_LINKS_29O.txt",
  "3f67eee2372fb98f68883a1a0f93dbfbdde4d4eb7a7a9d0591bcbea83defd637"
 ],
 "C1800": [
  "cl635_skills_release_active/DISPATCH_CHECK_DISCIPLINE_v4.md",
  "32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd"
 ],
 "C8871": [
  "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/ready2/PLAN_LINK06.md",
  "ab5e1966490e7299f8685e5f7779c8ce60b69dfde41347d0fa58132dbe352ee3"
 ],
 "C8870": [
  "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/ready2/records/PLAN_LINK06_gate_first.txt",
  "18b4140310b89274b1af3ce54b23bf1de942083548aabf023965683cdf1af9f5"
 ],
 "C8806": [
  "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/ready2/records/diag_builder.txt",
  "f372541880b46f2f3c0d395060f272c50b42fdfb4a0fd30261111c3b263299f5"
 ],
 "C8809": [
  "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/ready2/records/diag_builder_exit.txt",
  "580dfbac98ed872b0cbcd74a4c168eadcb3199bd2c65c7a5cf577818c8cac9fc"
 ],
 "C8820": [
  "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/ready2/link06.py",
  "49f77acc8e01a0c559e1da3690b85dbc311c5989fcb9e987b42fcfd938977431"
 ],
 "C8821": [
  "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/ready2/WORKER_LINK_06.in.json",
  "ba4550f1e8399abd12d54be19f78e06a620712e1cbd0fee11a44701adc7bdad2"
 ],
 "C8822": [
  "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/ready2/MAP_08_ADMIN.json",
  "a2de390f40bf2bbd91f56ad162087f01b284ce7af157233f5d553013be41a402"
 ],
 "C8823": [
  "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/ready2/accept_link06.py",
  "a944b3525b0fdd45bcad280dd6113d188af9a56dcac40f69f096720b7e7eb84c"
 ],
 "C8805": [
  "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/ready2/diag_builder.py",
  "4ff3e66c22c2d0e7697c74da0041829e60504637352a9f208b7d5c08210f1b27"
 ],
 "C27": [
  "cl_mainline_operations_20261222/REVIEW_RELEASE_07.tsv",
  "36fc431684cd438b7fb9f5c3fb77fdb5952229055c80b4f627df288c56577c6b"
 ]
}
def sha(b):return hashlib.sha256(b).hexdigest()
(W/'records').mkdir(exist_ok=True)
with (W/'records/zero_link_r2.txt').open('x',encoding='utf-8') as out:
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
    order=pair('C8700','C8701')
    for i in [1,2,3,4,6]:log('dispatch',i,order[i-1])
    eq('assignment','118 环境岗' in order[5] and '不得把原登记候选作生效版' in order[5],True)
    for k in pins:raw(k)
    reject=json.loads(raw('C8870'))
    log('first gate',reject)
    eq('retained gate exit',reject['exit_code'],1)
    eq('only first rejection',[x for x in reject['output'].splitlines() if x.startswith('REFUSE')],['REFUSE C8806 diag_builder.txt has newer siblings: diag_builder_exit.txt'])
    eq('summary',reject['output'].splitlines()[-1],'SUMMARY bound=50 refusals=1')
    diag=lines('C8806')
    side=json.loads(raw('C8809'))
    log('original diagnostic',diag[3],diag[-1])
    log('independent exit',side)
    eq('type evidence','spec_template raw Python type dict' in diag,True)
    eq('first generation error',any('is not valid JSON' in x for x in diag),True)
    eq('original exit and sidecar error',(side['exit_code'],"'list' object has no attribute 'encode'" in side['output']),(1,True))
    old=lines('C8871')
    for k in ['C8805','C8806','C8809','C8820','C8821','C8822','C8823']:
        eq('first plan references '+k,[x for x in old if x.startswith(k+' | ')],[k+' | sha | T5\\'+pins[k][0].replace('/','\\')+' | '+pins[k][1]])
    eq('expected names fixed by original',all(n in raw('C8823').decode() for n in ["'PLAN_LINK06.md'","'CLAIMS_PLAN_LINK06.txt'","T=W.parents[5]","'records/accept_link06.txt'"]),True)
    base=(T/pins['C8871'][0]).parent
    for directory in (base,W):
        for name in ['CLAIMS_PLAN_LINK06.txt','records/accept_link06.txt','records/worker_link.diff']:
            eq('no earlier issue or run '+str(directory/name),(directory/name).exists(),False)
    for k in ('PLAN_LINK06.md','accept_link06.py'):eq('unused variant destination '+k,(W/k).exists(),False)
    log('source of approval: dispatch in this conversation, C8806 raw observation and C8809 distinct exit 1 both required. No conflict with original refusals. New folder at identical depth with original tester basename and bytes, same T5 inputs.')
    me()
    log('RESULT: PASS')

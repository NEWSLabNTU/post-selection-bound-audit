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
 "C8874": [
  "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/ready2_link_r2/zero_link_r2.py",
  "397753d0e705d08425b349aea6bd7e4a897208c48c03cc4afd27179f601d880b"
 ],
 "C8875": [
  "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/ready2_link_r2/records/zero_link_r2.txt",
  "d9f7ddf15d623b9196f259d428c60b5211b218db5bcc89c546e177bd163100e8"
 ],
 "C8871": [
  "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/ready2/PLAN_LINK06.md",
  "ab5e1966490e7299f8685e5f7779c8ce60b69dfde41347d0fa58132dbe352ee3"
 ],
 "C8870": [
  "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/ready2/records/PLAN_LINK06_gate_first.txt",
  "18b4140310b89274b1af3ce54b23bf1de942083548aabf023965683cdf1af9f5"
 ],
 "C8805": [
  "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/ready2/diag_builder.py",
  "4ff3e66c22c2d0e7697c74da0041829e60504637352a9f208b7d5c08210f1b27"
 ],
 "C8806": [
  "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/ready2/records/diag_builder.txt",
  "f372541880b46f2f3c0d395060f272c50b42fdfb4a0fd30261111c3b263299f5"
 ],
 "C8809": [
  "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/ready2/records/diag_builder_exit.txt",
  "580dfbac98ed872b0cbcd74a4c168eadcb3199bd2c65c7a5cf577818c8cac9fc"
 ],
 "C8823": [
  "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/ready2/accept_link06.py",
  "a944b3525b0fdd45bcad280dd6113d188af9a56dcac40f69f096720b7e7eb84c"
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
 ]
}
def sha(b):return hashlib.sha256(b).hexdigest()
(W/'records').mkdir(exist_ok=True)
with (W/'records/copy_link_r2.txt').open('x',encoding='utf-8') as out:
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
    pair('C8700','C8701')
    eq('preflight',lines('C8875')[-1],'RESULT: PASS')
    for k in pins:raw(k)
    note="SUPERSEDED-OK diag_builder.txt 本会话统筹对第 2 项两份原证的处置准予并列。diag_builder.py 先打印的原值诊断记录生成器首错，diag_builder_exit.txt 另记该次写副本时出错且退出码为 1。两件各保留其原始用途 [C8805][C8806][C8809]。".encode()
    prior=raw('C8871')
    n=b'\r\n' if b'\r\n' in prior else b'\n'
    anchor=b'SUPERSEDED-OK owner_primary29h.json '
    eq('unique location',prior.count(anchor),1)
    eq('variant line absent',prior.count(note),0)
    change=prior.replace(anchor,note+n+anchor)
    def exclusive(name,data):
        p=W/name
        with p.open('xb') as f:f.write(data)
        eq(name+' readback',sha(p.read_bytes()),sha(data))
        return p.read_bytes()
    diff=b''.join(difflib.diff_bytes(difflib.unified_diff,prior.splitlines(True),change.splitlines(True),fromfile=b'ready2/PLAN_LINK06.md',tofile=b'ready2_link_r2/PLAN_LINK06.md'))
    exclusive('records/plan_only.diff',diff)
    log('diff',diff.decode())
    revised=exclusive('PLAN_LINK06.md',change)
    eq('single insertion',revised.count(note+n),1)
    eq('original without note',sha(revised.replace(note+n,b'')),pins['C8871'][1])
    eq('acceptance and prior scope unchanged',prior.split('## 2'.encode())[1].split(b'SUPERSEDED-OK')[0]==revised.split('## 2'.encode())[1].split(b'SUPERSEDED-OK')[0],True)
    eq('same tester',sha(exclusive('accept_link06.py',raw('C8823'))),pins['C8823'][1])
    eq('same source root',W.parents[5],(T/pins['C8823'][0]).parent.parents[5])
    for k in ('C8871','C8870','C8806','C8809','C8823'):raw(k)
    me()
    log('RESULT: PASS')

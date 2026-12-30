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
 "C8879": [
  "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/ready2_link_r2/accept_link06.py",
  "a944b3525b0fdd45bcad280dd6113d188af9a56dcac40f69f096720b7e7eb84c"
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
 ],
 "C8824": [
  "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/ready2_link_r2/PLAN_LINK06.md",
  "ed2a945140adb327c181bf19e612c50206dde4277381484f95abf342cafa1e0f"
 ],
 "C8825": [
  "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/ready2_link_r2/CLAIMS_PLAN_LINK06.txt",
  "b8d4d2e599771c1f95b8a99fe4dee6632befb4e56d07ac709e29b52de8b5090f"
 ],
 "C8826": [
  "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/ready2_link_r2/records/accept_link06.txt",
  "73a390121844b3c3fc13f8cc35964f19039d681588378bc5e1ee35b695658f70"
 ],
 "C8880": [
  "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/ready2_link_r2/records/terminal_link.txt",
  "663b0470c7ea173f9747675fe0afd9ad2e2e38bcdd5bcdc97b3139284c791bea"
 ]
}
def sha(b):return hashlib.sha256(b).hexdigest()
(W/'records').mkdir(exist_ok=True)
with (W/'records/raw_link_module.txt').open('x',encoding='utf-8') as out:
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
    import ast,types
    pair('C8824','C8825')
    src=lines('C8879')
    app=lines('C8820')
    for k in ('C8823','C8821','C8822'):raw(k)
    for row in lines('C8826'):
        if row.startswith(('A.','B.','C.','D.','NameError:','  File "C8820')):log('raw first',row)
    log('raw terminal exit',json.loads(raw('C8880'))['exit_code'])
    for a,b in [(103,109),(151,155),(197,225),(258,265)]:
        for j in range(a,b+1):log('tester',j,src[j-1])
    for j in range(139,145):log('link06',j,app[j-1])
    for n in ast.walk(ast.parse('\n'.join(src))):
        if (isinstance(n,ast.Attribute) and n.attr=='__file__') or (isinstance(n,ast.Name) and n.id=='__file__'):
            log('tester file attr/reference',n.lineno,ast.dump(n))
    obj=types.ModuleType('C8820')
    log('unloaded plain ModuleType keys',list(vars(obj)))
    log('regular script file variable',__file__)
    log('raw compiler code filename',compile('pass','C8820.py','exec',dont_inherit=True).co_filename)
    p=W/'records/worker_link.diff'
    log('existing worker diff',p.name,sha(p.read_bytes()),len(p.read_bytes()))
    me()

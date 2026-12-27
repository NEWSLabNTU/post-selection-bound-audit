"""Planning arithmetic only. No new observation, admission or use of production modules."""
from pathlib import Path
import hashlib,json,re
def read(p,h):
    b=Path(p).read_bytes()
    d=hashlib.sha256(b).hexdigest()
    print(p,d,'expected',h,flush=True)
    if d!=h:raise ValueError(p)
    return b.decode('utf-8-sig')
logs='cl131_post_seed2_tools/phase_b/ssh_log/'
snapshot=read(logs+'9674_10.4.42.241/stdout.txt','84031fa850c43d63ed7ad178b06a2e800b4a4977dc77996e4306674e4d43317a')
mt=read('cl829_mtr_formal_training_entry/exec/cl1321_mt/records/interval.txt','0cf9963922c177e4f925670cd762bc2ad1b537f3daf5266fb57069d5e0a4170a')
status=read('cl1321_keyan10/work/mt21.txt','13867eb9530528d565013e754bca27565308648d1198a6c449c3a40b1d772324')
prior=read('cl1320_hp_origin/records/delta.txt','653615e278cadddc342fe26d24ee4e72e57a98fe4f6782521eab8a66a641c427')
adm=read('cl1320_hp_origin/records/current.txt','3565350a4b6c5133f74d48986fae6e7f38b980f62492d94b89c6832ec6bb7c6')
outer=read(Path(__file__).parent/'T5/cl1312_hp_origin/origin_outer.py','8a6c4d3f56399ba5df78acd44678df8f6bc00305360c8ee03d5f4dea8b6f7451')
# Take just the original GPU administrative header. No job messages.
with open(logs+'9675_10.4.42.241/stdout.txt','rb') as f:
    header=[f.readline().decode('ascii').strip() for _ in range(4)]
if header[1:]!=['1002362','366607','2026-12-17T23:07:46+08:00'] or '06 4287 2339927 target 5858 3150786' not in mt:raise ValueError('scope')
print('9675 bounded L1-4 only, expected two processes, observed',header)
print('MTR 06',next(l for l in mt.splitlines() if l.startswith('06 since 2980 ')))
now=int(re.search(r'^MemAvailable (\d+)',snapshot,re.M)[1])
disk,inodes=map(int,re.search(r'^home_available (\d+) (\d+)',snapshot,re.M).groups())
old,delta,hp,wf,combo,k6=map(int,re.findall(r'\d+',re.search(r'^available (.+)$',prior,re.M)[1]))
base=int(re.search(r'minimum=(\d+)\+',outer)[1])
admin=json.loads(next(l for l in adm.splitlines() if l.startswith('{"fd_used":')))
print('9672',adm.splitlines()[1],'own disk quota result',admin['filesystems']['/home']['user_own'],'observer FD only',admin['rlimits']['NOFILE'][0]-admin['fd_used'])
print('9674',snapshot.splitlines()[1],'home physical',disk,'inodes',inodes,'after HP floor alone',disk-2**31)
print('9674 available',now,'strict cap for 10 planned terms plus 3 CPU totals before additional concurrency',now-base-1)
for name,resid in [('HP_partial',hp),('plus_WF',wf),('plus_WF_retained',combo),('plus_WF_retained_3_new_banks',k6)]:
    print(name,'residual',resid+now-old,'B before uncovered costs, no credit for hypothetical exits')
print('HOLD before P. No free GPU or release evidence. Unknown actual effective limits, incremental peaks and continuous slot. No projected budget accepted as live.')

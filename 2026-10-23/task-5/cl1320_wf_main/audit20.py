"""CL1320 PC only. No execution of reader code or imports from it."""
import datetime as dt, hashlib, json, re
from pathlib import Path
d=Path('cl1320_wf_main')
pins={}
def eq(k,x,y):
    print(k,'observed',x,'expected',y,flush=True)
    if x!=y:raise ValueError(k)
def read(p,h=None):
    p=Path(p)
    v=p.read_bytes()
    s=hashlib.sha256(v).hexdigest()
    if h is not None:eq(p,s,h)
    pins[p.as_posix()]=s
    return v.decode('utf-8-sig')
n=Path('cl_mainline_next_after1319_20261217')
a='3765457794336096effa7b80411a0af5b9c80100cb734e822879b1e29ed43ed1'
read(n/'NEXT_KEYAN10_AFTER_CL1319.md',a)
claims=read(n/'CLAIMS_NEXT_KEYAN10_AFTER_CL1319.txt','58e459bc6ea658f16dd8d2588a37b351f338e5dd49dc76594ff786c5e4e13e1d').splitlines()
eq('gate',[claims[1],claims[2],claims[-1]],['draft sha256 after fill: '+a,'claims: 45 (deferred to executor: 0)','RESULT: PASS'])
b=json.loads(read('cl1318_keyan10/WF_CL1318_BINDING.json','9bab22002e9dc6c0815349caeb81d154c266e6d1fa648b167f17964fce0cf67d'))
read('cl1316_wf_main/bootstrap.py',b['bootstrap_separate'])
p=json.loads(read('cl1318_wf_main/PREPARED.json',b['preparation']))
eq('baseline plan only',p['code_sha_as_in_original_release'],b['plan_code'])
seal=json.loads(read('cl1319_wf_main/RECEIPT_CL1319.json','d7e88a22f4b90a221cbc488e88d598b86ebb9813bea29caf82b99a4a9a8641d8'))
eq('reuse',[seal['ssh'],seal['status'],seal['rc']],[9670,'PASS_SEALED_SHORT_BYTES_ONLY',0])
layout=read(b['layout'],b['layout_line_81_update'][1]).splitlines()
src={}
for name in ('parent','paper_r2','reduced','output','supervisor','readers39/dual','readers39/joint'):
    k='wf16/'+name+'.py'
    row,=[line.split('\t') for line in layout if '\t'+k+'\t' in line]
    eq(k,row[0],p['code'][k])
    src[name]=read(row[2],row[0]).splitlines()
for k,indices in {'parent':{169:'check_three_exits_before_pool',187:'ok=tuple(workers)',193:'issuer.record_thresholds_once',202:'parts.clear()',204:'m.paper.combine',207:'issuer.retain_core_once',222:'issuer.accept_aggregates_once'},'paper_r2':{72:'self.reduced=',115:'core.joint.summarize'},'reduced':{61:"'W1','W2','W3','W4','duals'",90:'NS(**z)'},'output':{129:'self.core_ids16',131:"self._save('SUPPLEMENT_PRIVATE.json'"},'readers39/dual':{7:"('B','W3','W4','N6_S0','W2','W1','S_S0','B_minus_W3')",27:'(b,w3,w4,n6,w2,w1,s,b-t)'}}.items():
    for num,fragment in indices.items():
        line=src[k][num-1]
        print(k,num,line.strip())
        eq('contains '+fragment,fragment in line,True)
eq('pool files',''.join(src['supervisor'][204:206]).replace(' ',''),"need(nota.pendingandset(a.files)=={'THRESHOLD_PRIVATE.json','CENSUS.json','NATIVE_DESCRIPTIVE.json','CORE_PRIVATE.json','SUPPLEMENT_PRIVATE.json'})")
read(d/'HOOK20.txt','b29757f141e59f0857b743d12cba59239d9b8d949918692cbed2228fb0262320')
read(d/'SCOPE20.txt','2ad4f56324887f67e7ff6749891f1029bc39558d3215b551e4e189b0ef21f699')
read(d/'audit20.py')
l=Path('cl131_post_seed2_tools/phase_b/ssh_log/9674_10.4.42.241')
meta=json.loads(read(l/'meta.json','0be3c62a089410419cfb9ad89f0eeac178e866e1c37b7f77dfae603310352de6'))
eq('ssh',[meta['n'],meta['host'],meta['rc']],[9674,'10.4.42.241',0])
read(d/'site20.sh',meta['request_sha256'])
eq('stderr',read(l/'stderr.txt',meta['stderr_sha256']),'')
lines=read(l/'stdout.txt',meta['stdout_sha256']).splitlines()
eq('GPU',lines[0].split(', ')[1],'GPU-0b2c709a-5d79-56b4-b644-14f02a3cc18f')
eq('prior python',lines[6].split()[2],seal['identity']['sha256'])
eq('stats metadata',lines[8],'scipy 1.15.3 expected installed True expected True')
eq('console',read(d/'records/console.txt','2915dfa6ceeb7eb8aca6203c69b9ec20176f9140e2b199283ec9921feb89fe78').splitlines()[:len(lines)],lines)
space,ino=map(int,lines[9].split()[1:3])
mem=int(lines[10].split()[1])
hp=read('cl1319_hp_origin/STATUS_CL1319_r2.md','7faad53ec7fa5144dd535605182ea1bb80d5ccf4acd8fe0b17d43a59bb9e9fc3')
dense=read('cl_mainline_review_1319_20261217/CHECK_1319.txt','bb52f0f1ffd400534f5f286ec03d8d0fc90a228310b9faeba42e39f97c3e6450')
for s in ['118,622,048,256','36,447,775,044']:eq(s,s in hp,True)
eq('three banks','29059829232' in dense,True)
room=36447775044+(mem-118622048256)
print('snapshot',mem,room,room-29059829232,'scenario only, before unpriced costs')
log=next((Path.home()/'.codex/sessions/2026/12/14').glob('*01a27483-73bf-7a93-9cc9-e91ebdeb2a23.jsonl'))
on=False
print('own transcript literal tool strings only through audit invocation, no expansion',log.name)
for i,line in enumerate(log.open(encoding='utf8'),1):
    if not on and 'Close remaining WF-O/first read site readiness' in line:
        on=True
        print('from',i)
    if not on:continue
    q=json.loads(line).get('payload',{})
    if q.get('type') not in ('custom_tool_call','function_call'):continue
    s=str(q.get('input',q.get('arguments','')))
    print(i,q.get('name'),re.findall(r'(?i)\b(?:Remove-Item|Move-Item|rmdir|unlink|rm|kill-session|ssh|scp|sudo)\b',s),'expected [] except scan literals and wrapper names')
out=dict(pc_time=dt.datetime.now().astimezone().isoformat(),scope='CL1320 WF readiness + static handoff only',pins=pins,
    command='python -B -X utf8 cl131_post_seed2_tools/phase_b/ssh_log.py 10.4.42.241 --script cl1320_wf_main/site20.sh --timeout 60',
    site=meta,observations=lines,available_bytes=space,available_inodes=ino,mem_available=mem,
    hp_wf_combo_room_before_other_costs=room,if_dense_banks_also_resident=room-29059829232,
    baseline_plan_only=b['plan_code'],prior_short_seal=9670,hook='after parent:193 before 194, output:131 after core protection',
    hold='GPU0 occupied. Need accepted MTR06 release, real window, HP sequencing and fresh start guards. Need O receipts then A and B for first read.',
    deployment=False,prebook=False,issue=False,read=False,release=False)
with (d/'RECEIPT20.json').open('xb') as f:f.write((json.dumps(out,indent=2)+'\n').encode())

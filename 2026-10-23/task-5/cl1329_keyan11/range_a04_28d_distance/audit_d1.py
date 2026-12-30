# -*- coding: utf-8 -*-
from pathlib import Path
import hashlib
D=Path(__file__).resolve().parent
T=D.parents[1]
A=T/'cl_mainline_coord_resume_20261226/takeover'
R=D/'records'
def ck(k,x,y):
    print(k,'observed',x,'expected',y,flush=True)
    if x!=y: raise SystemExit(1)
def read(p,h):
    ck('present '+str(p.name),p.is_file(),True)
    b=p.read_bytes()
    ck(p.name,hashlib.sha256(b).hexdigest(),h)
    return b.decode('utf-8-sig').splitlines()
def pair(p,h,c):
    r=read(p.with_name('CLAIMS_'+p.stem+'.txt'),c)
    ck('tail',r[-1],'RESULT: PASS')
    ck('binding',r[1],'draft sha256 after fill: '+h)
    return read(p,h)

import ast,re,json
seen=[
  [
    "前提0,1,2",
    "T5\\cl_mainline_coord_resume_20261226\\takeover\\DISPATCH_A04_DISTANCE_28D_01.md",
    "bd4336b4092e134a61fb5512687f79da2f7a8b7f864d71959eeaf82218e3718b"
  ],
  [
    "前提0,1,2",
    "T5\\cl_mainline_coord_resume_20261226\\takeover\\CLAIMS_DISPATCH_A04_DISTANCE_28D_01.txt",
    "8cf7dd912387ddc0e18156aaff4675508827da4fddba0b287a20fc7b5e382317"
  ],
  [
    "前提0,1,2",
    "T5\\cl_mainline_range_table_20261224\\NOTE_TO_COORDINATOR_LABEL_FREE_RANGE_TABLE_20261224.md",
    "1ba0d3576973573575ca2867fae170ca9f993340ee853397d1b592ab587b00fc"
  ],
  [
    "前提0,1,2",
    "T5\\cl_mainline_coord_resume_20261226\\takeover\\records/owner_A04_diagnostic_28d.json",
    "d97dc02f01f1483523ef3f017c8268e33d032e14e1ae60f9409692219587045d"
  ],
  [
    "前提0,1,2",
    "T5\\cl_mainline_coord_resume_20261226\\takeover\\DISPATCH_A04_HISTORY_AND_CONDITIONAL_DIAGNOSTICS_28D.md",
    "d0795d032a6209bad063ea8baeed10f31bb9b062847ebd293fe7c1fe4e18255c"
  ],
  [
    "前提0,1,2",
    "T5\\cl_mainline_coord_resume_20261226\\takeover\\CLAIMS_DISPATCH_A04_HISTORY_AND_CONDITIONAL_DIAGNOSTICS_28D.txt",
    "5fcdad5589ce6377e2714f05bbdca17de026345fb4077303bcf8d1d624e91ff3"
  ],
  [
    "前提0,1,2",
    "T5\\cl162_policy_pipeline_code\\code\\cl162\\features_v1.py",
    "aed1535f657420decc03812d684b1d27409ce2040e59cfd8898ef72e62d91bb5"
  ],
  [
    "背景/前提0",
    "T5\\cl1329_keyan11\\range_a04_28d\\method28d.txt",
    "dcd9d74e7461dc934841a57867ae1f111b90431dcd3e0d39d4a414052112b00e"
  ],
  [
    "背景/前提0",
    "T5\\cl1329_keyan11\\range_a04_28d\\PLAN_A04_28D.md",
    "a59861b6c0dc74882764f3611bf553c7ff5bcd73a7c9ea081907d9815877fdc5"
  ],
  [
    "前提0,1,2",
    "T5\\cl1329_keyan11\\range_a04_28d\\history28d.py",
    "03103cf2898edc3775238fed83ad4abed58282e128b2eca85310bd1c7357dc04"
  ],
  [
    "前提0,1,2",
    "T5\\cl1329_keyan11\\range_a04_28d\\summary28d.py",
    "06cdbb97d8410f152819d544cc55ca18406de517c30dc75eca838006f108fa59"
  ],
  [
    "背景/前提0",
    "T5\\cl1329_keyan11\\range_a04_28d\\HANDOFF_A04_28D.md",
    "66655272415609e0ed836f4521e795524565cdc182ff261b19d357e7260b45ec"
  ],
  [
    "背景/前提0",
    "T5\\cl1329_keyan11\\range_a04_28d\\CLAIMS_HANDOFF_A04_28D.txt",
    "42220e862804ba81efec27c8c786d7fcf6c56010a4b2d2a2129f1a8b88542693"
  ],
  [
    "前提0,1,2",
    "T5\\cl_mainline_coord_resume_20261226\\takeover\\records/distance_question_reply_28d.json",
    "a3b352a7857272eab940dbd6fcff495e54d83d3702fa54451ca90580829bf799"
  ],
  [
    "工具",
    "T5\\cl635_skills_release_active\\DISPATCH_CHECK_DISCIPLINE_v4.md",
    "32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd"
  ]
]
fixed={
  "PLAN_A04_DISTANCE_28D_01.md": "4136b109cbdffc6af1e95a20df2fe30f8319673ac20fda6ffd7a7cf3bb4dc9d0",
  "CLAIMS_PLAN_A04_DISTANCE_28D_01.txt": "785ef853bcf922051485c337259f3fd959e3db2fb4b242182511d2127aa88590",
  "records/gate_plan_d1.txt": "f9aedcad590e316ab3ae461ea2398f9d9d1fa51d7ac658bf5755116586efcabc",
  "start_d1.py": "4ec022ff1146400cb35251fa83cabb4d64486ccc086cc1e18c37f22acd5179f7",
  "records/start_d1.txt": "eb23271b1ca8dc9f9a769391d6926f599613483ffb776b79fb898039957ca4fd",
  "derive_d1.py": "89508478afba6c64756df940733795fc39ba47a311c995e01e94bc9729c32c63",
  "records/derive_d1.txt": "8b0de59d7cacf3fdffa997f16564dfdae2723d44336821fc409f79b6337579bc",
  "records/distance_d1.diff": "2488bcca40738d7baa243294866d7e89f857bba1ec072ae1adc25b66899e9bd2",
  "history_d1.py": "7caeb89e867544c3aceb342f662d82c3046469895f3747af4361261408dea281",
  "summary_d1.py": "98e9885902d7df6bbf7d0fec255f0868638681ce3fc579445c189e7c22edbe36",
  "cases_d1.py": "c3cc53b9716df7a857d7a8a8837573fda1d7af5d5d76fef802e3a5a8382f9d16",
  "verify_d1.py": "1daaf491c0d384ad4febf797996c1cce3502e872726f4f304e1f0a0dc32cf971",
  "gate_d1.py": "43a92fee069ea3c42ea948b0ac62efc36503a666e9f9d967edbf67c43d44a569",
  "run_d1.py": "e3c48c15c7f3c4c1eb1bb1bbcd28aced096b66c9d681a81708507f7644021dde",
  "records/run_d1.txt": "06e8698d8c2a622cd3916f1229f08c2f19b55228dfc447811bf53b2797f47582",
  "records/calls_d1.json": "00f47479ecd6f912b500c677dc42d5ac8846e38c5571debea8641137a9c67462"
}
for role,f,h in seen:print(role,'prior indexed only',f,h)
for q in ['research-core/SKILL.md','research-analysis/SKILL.md','cl958_reviewer_tools_v6/r3/commit_gate.py',
          'cl958_reviewer_tools_v6/r3/review_rules.py','audit_d1.py','records/audit_d1.txt']:
    print('工具',q)
for f,h in fixed.items():
    role='工具' if f in ('gate_d1.py','records/calls_d1.json') else ('前提0' if 'start_d1' in f else '前提1,2')
    ck(role+' '+f,hashlib.sha256((D/f).read_bytes()).hexdigest(),h)
z=(R/'run_d1.txt').read_text(encoding='utf-8-sig').splitlines()
for p,n in [('hand pairs (matched,total) observed (6, 6) expected (6, 6)',8),
            ('exact retained canonical bytes observed True expected True',8),
            ('dev exact incl both distances observed True expected True',3),
            ('increment 1 RESULT: PASS',1),('increment 2 RESULT: PASS',1),('child exit observed 0 expected 0',1)]:
    ck(p,sum(line.endswith(p) for line in z),n)
ck('real parent exit',z[-1],'exit observed 0 expected 0')
c=json.loads((R/'calls_d1.json').read_text(encoding='utf-8-sig'))
print('transcription source',c['source'])
danger=re.compile(r'(?:^|[|&;\s])(?:Remove-Item|Move-Item|Clear-Content|Stop-Process|Start-Process|Set-Content|Out-File|rm|rmdir|del|erase|mv|kill|ssh|scp|curl|sudo|git\s+(?:push|reset|clean))(?:\s|$)',re.I)
ck('shell command verb hits',[(i,m.group()) for i,l in enumerate(c['shell']+c['ordered']+c['tail'],1) for m in danger.finditer(l)],[])
foreign=[]; bad=[]; sites=[]
for f in fixed:
    if not f.endswith('.py'):continue
    for n in ast.walk(ast.parse((D/f).read_text(encoding='utf-8-sig'))):
        if not isinstance(n,ast.Call):continue
        op=ast.unparse(n.func)
        verb=op.split('.')[-1]
        if verb in ('run','Popen','check_call','check_output'):
            foreign.append(f);print('external',f,n.lineno,ast.unparse(n))
        if verb=='open':
            mode=ast.unparse(n.args[0]) if n.args else 'default'
            sites.append((f,n.lineno,mode))
            if mode.strip("'") not in ('xb','x','r','rb','default'):bad.append((f,n.lineno,op))
        if verb in {'unlink','rmdir','rmtree','remove','system','connect','urlopen','send','kill','exec','eval',
                     'rename','truncate','write_text','write_bytes','save','savez'} or op=='os.replace':
            bad.append((f,n.lineno,op))
print('opens',sites)
ck('external subprocess sites',sorted(foreign),['gate_d1.py','run_d1.py'])
ck('direct destructive, overwrite or remote verb sites',bad,[])
print('Read/write templates are in records/calls_d1.json. Derive writes only newly created handles. No station or old test output used.')
print('No missing input to hand cases. Actual data interfaces, original identities and execution approvals remain out of scope.')
print('Visible commands and fresh local scripts only. No OS internals, bound program internals, dynamic execution or archived sessions scanned.')
print('RESULT: PASS')

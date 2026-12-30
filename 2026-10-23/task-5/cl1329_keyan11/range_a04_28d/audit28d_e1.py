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

import ast,re
opened=[
  [
    "前提0,1,2,3",
    "T5\\cl_mainline_coord_resume_20261226\\takeover\\DISPATCH_A04_HISTORY_AND_CONDITIONAL_DIAGNOSTICS_28D.md"
  ],
  [
    "前提0,1,2,3",
    "T5\\cl_mainline_coord_resume_20261226\\takeover\\CLAIMS_DISPATCH_A04_HISTORY_AND_CONDITIONAL_DIAGNOSTICS_28D.txt"
  ],
  [
    "前提0,1,2,3",
    "T5\\cl_mainline_coord_resume_20261226\\takeover\\records/owner_A04_diagnostic_28d.json"
  ],
  [
    "工具",
    "T5\\cl635_skills_release_active\\DISPATCH_CHECK_DISCIPLINE_v4.md"
  ],
  [
    "前提3",
    "T5\\cl_mainline_second_use_20261226\\DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5_SUPP03_r16_THREE_TABLES.md"
  ],
  [
    "前提3",
    "T5\\cl_mainline_second_use_20261226\\DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5_SUPP03_r16_SIGNING_PAGE.md"
  ],
  [
    "前提3",
    "T5\\cl_mainline_second_use_20261226\\DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5.md"
  ],
  [
    "前提3",
    "T5\\cl_mainline_second_use_20261226\\DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5_SUPP02_r9_MERGED_FINAL.md"
  ],
  [
    "前提3",
    "T5\\cl_mainline_coord_resume_20261226\\takeover\\DISPATCH_COMMON_FOUR_R16_SYNTH_20261228.md"
  ],
  [
    "前提3",
    "T5\\cl_mainline_coord_resume_20261226\\takeover\\DISPATCH_COMMON_FOUR_R16_STUDENT_OWNER_28C.md"
  ],
  [
    "前提3",
    "T5\\cl1329_keyan11\\mechanism_common_r16_synth_1228\\student_28c\\PLAN_STUDENT_28C.md"
  ],
  [
    "前提3",
    "T5\\cl1329_keyan11\\mechanism_common_r16_synth_1228\\student_28c\\HANDOFF_STUDENT_28C.md"
  ],
  [
    "前提3",
    "T5\\cl1329_keyan11\\mechanism_common_r16_synth_1228\\student_28c\\student28c.py"
  ],
  [
    "前提3",
    "T5\\cl1329_keyan11\\mechanism_common_r16_synth_1228\\student_28c\\run28c.py"
  ],
  [
    "前提0,2",
    "T5\\cl_mainline_coord_resume_20261226\\takeover\\ORDER_AUX_FOUR_PC_EVIDENCE_20261228.md"
  ],
  [
    "前提0,2",
    "T5\\cl_mainline_coord_resume_20261226\\takeover\\CLAIMS_ORDER_AUX_FOUR_PC_EVIDENCE_20261228.txt"
  ],
  [
    "前提0,2",
    "T5\\cl_mainline_coord_resume_20261226\\takeover\\AUX_REGISTER_20261228_r3.md"
  ],
  [
    "前提0,2",
    "T5\\cl_mainline_coord_resume_20261226\\takeover\\CLAIMS_AUX_REGISTER_20261228_r3.txt"
  ]
]
fixed={
  "method28d.txt": "dcd9d74e7461dc934841a57867ae1f111b90431dcd3e0d39d4a414052112b00e",
  "history28d.py": "03103cf2898edc3775238fed83ad4abed58282e128b2eca85310bd1c7357dc04",
  "summary28d.py": "06cdbb97d8410f152819d544cc55ca18406de517c30dc75eca838006f108fa59",
  "verify28d.py": "357c703ffa2ec8ac4247c4313c613bbb7172231ee5ccb8c30646c1a36a66f0b1",
  "records/start28d.txt": "972fd621719b459c45970aca6775fa9a21b5ae9b1cec587e5956ea928c5ff028",
  "records/scope28d.txt": "d72950ed3cb02aefdf9fa1dd41ecb71327387b5ae54561ec254b1489629f4c00",
  "records/sources28d.txt": "0ade2de07f75ad0b44abecb40e44f2cfda689a52a2873b719419d501638f17a7",
  "start28d.py": "87a32f94b08394e3752e19186a864f6ffd4b7cd392eeb0fc67e0b484f463e606",
  "scope28d.py": "278f45e6367423c7c756bd168992030e3d7945cef2f59575e10eac28b721ee67",
  "sources28d.py": "73e70e44cbcb3c31295064e97c296fbd4b1baf3d66f214c6d8259f6d9e2a0636",
  "PLAN_A04_28D.md": "a59861b6c0dc74882764f3611bf553c7ff5bcd73a7c9ea081907d9815877fdc5",
  "CLAIMS_PLAN_A04_28D.txt": "e959a50b47e667ac690195b94213aa5603cfe8ddb3f0cc15f1b846a4068df6fd",
  "records/gate_plan28d.txt": "245f82ee5caad5c83fab5eaaa6102c22488455e49b79173a28c872eec4758ccc",
  "gate28d.py": "43a92fee069ea3c42ea948b0ac62efc36503a666e9f9d967edbf67c43d44a569",
  "run28d.py": "3316b1192aeb3f8693c61e42c3c001752c131f23ad308eb74f375a215d3f88f5",
  "records/run28d.txt": "3c96d65f6c222d3858d4cb42ed96f6cf00ec53fc95bb6e9823e1efa79872c48a",
  "CONDITIONAL_REGISTER_28D.md": "2af617c23992da218ebb11344f02f732b862c0cfe79ef5964b4b4f8306e8f819",
  "CLAIMS_CONDITIONAL_REGISTER_28D.txt": "b32b2efa9f7203ae065772d4def73a5f6adb2625ba133ffc0171b35fbeb90eeb",
  "records/gate_reg28d.txt": "bbfff0272df57ee8da6e5836a6eab2dbf32c6e715a349775d9d00b552aab0ae8",
  "records/commands28d.txt": "bdd464e89ba38dd1e9b78513df1e64700f38596ffce0fb76195c2253e898367a"
}
for role,path in opened:print(role,'read or bound in named v6 gate',path)
print('前提1,2 T5/cl162_policy_pipeline_code/code/cl162/features_v1.py')
print('前提2 T5/cl1329_keyan11/ruler_1225/t2_01.py')
print('前提2 T5/cl1329_keyan11/b2_1226/pc_fields_four_1227/HANDOFF_WOMD_FOUR_FIELDS_PC_20261227.md')
for p in ['ruler_1225/inv_01.py','ruler_1225/deliv/MAINLINE_RULER_SHEET_20261225_r3.md',
          'b2_1226/pc_byte27_1227/HANDOFF_BYTE27_CARD243_PC_20261227.md',
          'b2_1226/pc_b3_speed_synth_1226_01/B3_SPEED_SYNTH_20261226.md']:
    print('背景 name, headings or source navigation only T5/cl1329_keyan11/'+p)
for p in ['research-core/SKILL.md','research-analysis/SKILL.md','cl958_reviewer_tools_v6/r3/commit_gate.py',
          'cl958_reviewer_tools_v6/r3/review_rules.py','audit28d.py','records/audit28d.txt']:
    print('工具',p)
for name,h in fixed.items():
    role='前提0,1,2,3' if 'start28d' in name or 'scope28d' in name else (
      '前提1,2,3' if 'sources28d' in name else '前提3' if 'REGISTER' in name or 'gate_reg' in name else
      '工具' if name in ('gate28d.py','records/commands28d.txt') else '前提1')
    ck(role+' new '+name,hashlib.sha256((D/name).read_bytes()).hexdigest(),h)
log=(R/'run28d.txt').read_text(encoding='utf-8-sig').splitlines()
for k in (1,2,3):
    ck('property '+str(k),log.count('p%d RESULT: PASS'%k),1)
    print('property',k,'original lines',[(i,l.split(' observed')[0]) for i,l in enumerate(log,1)
         if l.startswith(str(k)+'.')])
ck('child exit','child exit observed 0 expected 0' in log,True)
ck('parent exit',log[-1],'exit observed 0 expected 0')
print('CODEx source: grouped visible commands and exact create/run templates in records/commands28d.txt')
commands=(R/'commands28d.txt').read_text(encoding='utf-8-sig')
danger=re.compile(r'(?:^|[|&;\s])(?:Remove-Item|Move-Item|Clear-Content|Stop-Process|Start-Process|Set-Content|Out-File|rm|rmdir|del|erase|mv|kill|ssh|scp|curl|sudo|git\s+(?:push|reset|clean))(?:\s|$)',re.I)
def classify_transcript(body):
    candidates=[]
    for i,l in enumerate(body.splitlines(),1):
        for m in danger.finditer(l):
            # Retain all lexical hits. A noun inside a negative descriptive
            # sentence of the scope caption is not an executable command name.
            sentences=l.split('. ')
            offset=m.start()+len(m.group())-len(m.group().lstrip())
            start=l.rfind('. ',0,offset)+2
            sentence=l[start:].split('. ')[0].rstrip('.')
            caption=(len(sentences)>=2 and l.startswith('Codex ') and
                     re.fullmatch(r'[A-Za-z0-9 ]+(?:\. [A-Za-z0-9 ]+)+\.',l) and
                     sentence.startswith('No ') and offset>start+3 and
                     len(sentence.split())>=4 and offset+len(m.group().strip())<start+len(sentence))
            print('lexical hit',i,repr(m.group()),'line',repr(l),
                  'role','negative caption, noun' if caption else 'command candidate')
            if not caption:candidates.append((i,m.group()))
    return candidates
ck('shell destructive or outbound candidates',classify_transcript(commands),[])
bad=[]; launched=[]
for name in fixed:
    if not name.endswith('.py'):continue
    tree=ast.parse((D/name).read_text(encoding='utf-8-sig'))
    for n in ast.walk(tree):
        if not isinstance(n,ast.Call):continue
        op=ast.unparse(n.func)
        short=op.split('.')[-1]
        if short in ('run','Popen','check_call','check_output'):
            launched.append(name);print('external',name,n.lineno,ast.unparse(n))
        if short in {'unlink','rmdir','rmtree','remove','system','connect','urlopen','send','kill','exec','eval',
                     'rename','truncate','open','write_text','write_bytes','write','save','savez'} or op=='os.replace':
            bad.append((name,n.lineno,op))
ck('expected direct subprocess sites',sorted(launched),['gate28d.py','run28d.py'])
ck('direct destructive, file-write, network or dynamic-exec sites',bad,[])
print('dataclasses.replace is immutable fixture construction. Shell creates new logs only. v6 writes its own receipt.')
print('No remote commands or SSH rows. No missing input to these synthetic cases. Original support, eligibility and site rights are not premises here.')
print('Coverage ends before this transcript writer and handoff. No interpreter internals, gate internals, dynamic calls, hidden session history or other sessions scanned.')
print('RESULT: PASS')

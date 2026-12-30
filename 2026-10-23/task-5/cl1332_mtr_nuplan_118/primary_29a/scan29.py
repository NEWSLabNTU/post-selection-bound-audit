"""v4 C, 29A P06. Read only this NM Codex session, never any task files."""
import hashlib,json,mmap,re,sys
from pathlib import Path
W=Path(__file__).resolve().parent
src=Path('C:/Users/12254/.codex/sessions/2026/12/02/rollout-2026-12-02T23-07-11-01a2374b-9adf-7122-8e4f-82852e1ca366.jsonl')
manual=[
 [
  "\u524d\u63d0 0/1/2/3 C4100",
  "cl_mainline_coord_resume_20261226/takeover/DISPATCH_PRIMARY_29A_r2.md"
 ],
 [
  "\u524d\u63d0 0/1/2/3 C4101",
  "cl_mainline_coord_resume_20261226/takeover/CLAIMS_DISPATCH_PRIMARY_29A_r2.txt"
 ],
 [
  "\u524d\u63d0 0 C1800",
  "cl635_skills_release_active/DISPATCH_CHECK_DISCIPLINE_v4.md"
 ],
 [
  "\u524d\u63d0 0/1/2/3 C3725",
  "cl_mainline_mtr_nuplan_dev_20261226/GATE_WALK_EVIDENCE_R2_MTR_NUPLAN_DEV_20261226.md"
 ],
 [
  "\u524d\u63d0 0/1/2/3 C3734",
  "cl_mainline_coord_resume_20261226/takeover/PREP_DEV0607_LAST_MILE_PC_20261228.md"
 ],
 [
  "\u524d\u63d0 0/1/2/3 C3726",
  "cl_mainline_mtr_nuplan_dev_20261226/CLAIMS_GATE_WALK_EVIDENCE_R2_MTR_NUPLAN_DEV_20261226.txt"
 ],
 [
  "\u524d\u63d0 0/1/2/3 C3735",
  "cl_mainline_coord_resume_20261226/takeover/CLAIMS_PREP_DEV0607_LAST_MILE_PC_20261228.txt"
 ],
 [
  "\u524d\u63d0 0 C27",
  "cl_mainline_operations_20261222/REVIEW_RELEASE_07.tsv"
 ],
 [
  "\u524d\u63d0 0/1/2/3 C3034",
  "cl_mainline_coord_resume_20261226/takeover/RECEIPT_NUPLAN_DEV_PC_AND_START_EVIDENCE_20261226_r2.md"
 ],
 [
  "\u524d\u63d0 0/1/2/3 C3035",
  "cl_mainline_coord_resume_20261226/takeover/CLAIMS_RECEIPT_NUPLAN_DEV_PC_AND_START_EVIDENCE_20261226_r2.txt"
 ],
 [
  "\u524d\u63d0 0/1/2/3 C3036",
  "cl_mainline_coord_resume_20261226/takeover/REVIEW_NUPLAN_0607_GATE_R2_AND_241_20261226.md"
 ],
 [
  "\u524d\u63d0 0/1/2/3 C3037",
  "cl_mainline_coord_resume_20261226/takeover/CLAIMS_REVIEW_NUPLAN_0607_GATE_R2_AND_241_20261226.txt"
 ],
 [
  "\u524d\u63d0 0/1/2/3 C3052",
  "cl_mainline_coord_resume_20261226/takeover/RECEIPT_NUPLAN_DEV_START_PC_20261226.md"
 ],
 [
  "\u524d\u63d0 0/1/2/3 C3053",
  "cl_mainline_coord_resume_20261226/takeover/CLAIMS_RECEIPT_NUPLAN_DEV_START_PC_20261226.txt"
 ],
 [
  "\u524d\u63d0 0/1/2/3 C3748",
  "cl1332_mtr_nuplan_118/exec/dev0607_gate26_pc01/HANDOFF_DEV0607_PC26.md"
 ],
 [
  "\u524d\u63d0 0/1/2/3 C3749",
  "cl1332_mtr_nuplan_118/exec/dev0607_gate26_pc01/CLAIMS_HANDOFF_DEV0607_PC26.txt"
 ],
 [
  "\u524d\u63d0 1/2/3 C3126",
  "cl1332_mtr_nuplan_118/exec/dev0607_gate26_pc01/prepare.py"
 ],
 [
  "\u524d\u63d0 1/2/3 C3127",
  "cl1332_mtr_nuplan_118/exec/dev0607_gate26_pc01/desk.py"
 ],
 [
  "\u524d\u63d0 1/2 C3129",
  "cl1332_mtr_nuplan_118/exec/dev0607_gate26_pc01/PACK.sha256"
 ],
 [
  "\u524d\u63d0 1/2 C3201",
  "cl1332_mtr_nuplan_118/exec/dev0607_gate26_pc01/start_evidence_pc01/witness.py"
 ],
 [
  "\u524d\u63d0 1/2 C3202",
  "cl1332_mtr_nuplan_118/exec/dev0607_gate26_pc01/start_evidence_pc01/compose.py"
 ],
 [
  "\u524d\u63d0 1/2 C3205",
  "cl1332_mtr_nuplan_118/exec/dev0607_gate26_pc01/start_evidence_pc01/outer.in"
 ],
 [
  "\u524d\u63d0 1/2 C3206",
  "cl1332_mtr_nuplan_118/exec/dev0607_gate26_pc01/start_evidence_pc01/01_s06_f3.in"
 ],
 [
  "\u524d\u63d0 1/2 C3207",
  "cl1332_mtr_nuplan_118/exec/dev0607_gate26_pc01/start_evidence_pc01/02_s06_score.in"
 ],
 [
  "\u524d\u63d0 1/2 C3208",
  "cl1332_mtr_nuplan_118/exec/dev0607_gate26_pc01/start_evidence_pc01/03_s07_f3.in"
 ],
 [
  "\u524d\u63d0 1/2 C3209",
  "cl1332_mtr_nuplan_118/exec/dev0607_gate26_pc01/start_evidence_pc01/04_s07_score.in"
 ],
 [
  "\u524d\u63d0 1/2 C3220",
  "cl1332_mtr_nuplan_118/exec/dev0607_gate26_pc01/start_evidence_pc01/HANDOFF_START_RECORD_PC26.md"
 ],
 [
  "\u524d\u63d0 1/2 C3221",
  "cl1332_mtr_nuplan_118/exec/dev0607_gate26_pc01/start_evidence_pc01/CLAIMS_HANDOFF_START_RECORD_PC26.txt"
 ],
 [
  "\u524d\u63d0 1/2/3 C3322",
  "cl1332_mtr_nuplan_118/exec/dev0607_gate26_pc01/prestart_admin_1228/BINDINGS_0607.in.json"
 ],
 [
  "\u524d\u63d0 1/2/3 C3323",
  "cl1332_mtr_nuplan_118/exec/dev0607_gate26_pc01/prestart_admin_1228/PREFLIGHT_241.in.json"
 ],
 [
  "\u524d\u63d0 1/2/3 C3324",
  "cl1332_mtr_nuplan_118/exec/dev0607_gate26_pc01/prestart_admin_1228/admin_link.py"
 ],
 [
  "\u80cc\u666f \u539f\u63a5\u53e3\u4f8b\u4ec5\u9605\u8bfb",
  "cl1332_mtr_nuplan_118/exec/dev0607_gate26_pc01/prestart_admin_1228/single_admin.py"
 ],
 [
  "\u524d\u63d0 1/2/3 C3328",
  "cl1332_mtr_nuplan_118/exec/dev0607_gate26_pc01/prestart_admin_1228/DELTA_ADMIN_28.txt"
 ],
 [
  "\u524d\u63d0 0/1/2/3 C4110",
  "cl1332_mtr_nuplan_118/exec/dev0607_gate26_pc01/prestart_admin_1228/HANDOFF_ADMIN28.md"
 ],
 [
  "\u524d\u63d0 1/2/3 C4111",
  "cl1332_mtr_nuplan_118/exec/dev0607_gate26_pc01/prestart_admin_1228/CLAIMS_HANDOFF_ADMIN28.txt"
 ],
 [
  "\u5de5\u5177 0",
  "cl1332_mtr_nuplan_118/primary_29a/step0_29a.py"
 ],
 [
  "\u524d\u63d0 0/1/4 C4103",
  "cl1332_mtr_nuplan_118/primary_29a/records/step0_29a.txt"
 ],
 [
  "\u524d\u63d0 4 C4104",
  "cl1332_mtr_nuplan_118/primary_29a/raw_js29.py"
 ],
 [
  "\u524d\u63d0 4 C4105",
  "cl1332_mtr_nuplan_118/primary_29a/records/raw_js29.txt"
 ],
 [
  "\u524d\u63d0 4 C4106",
  "cl1332_mtr_nuplan_118/primary_29a/locate29_generator.js"
 ],
 [
  "\u524d\u63d0 4 C4107",
  "cl1332_mtr_nuplan_118/primary_29a/locate29_generator_r2.diff"
 ],
 [
  "\u524d\u63d0 4 C4108",
  "cl1332_mtr_nuplan_118/primary_29a/locate29_generator_r2.js"
 ],
 [
  "\u524d\u63d0 4 C4109",
  "cl1332_mtr_nuplan_118/primary_29a/locate29_r2.py"
 ],
 [
  "\u524d\u63d0 0/1/2/3 C4114",
  "cl1332_mtr_nuplan_118/primary_29a/records/locate29_r2.txt"
 ],
 [
  "\u524d\u63d0 0/1/2/3 C4118",
  "cl1332_mtr_nuplan_118/primary_29a/source29.py"
 ],
 [
  "\u524d\u63d0 0/1/2/3 C4119",
  "cl1332_mtr_nuplan_118/primary_29a/records/source29.txt"
 ],
 [
  "\u524d\u63d0 1/4 C4120",
  "cl1332_mtr_nuplan_118/primary_29a/entry29.py"
 ],
 [
  "\u524d\u63d0 1/4 C4121",
  "cl1332_mtr_nuplan_118/primary_29a/accept29.py"
 ],
 [
  "\u524d\u63d0 4 C4130",
  "cl1332_mtr_nuplan_118/primary_29a/raw_display29.py"
 ],
 [
  "\u524d\u63d0 4 C4131",
  "cl1332_mtr_nuplan_118/primary_29a/records/raw_display29.txt"
 ],
 [
  "\u524d\u63d0 4 C4132",
  "cl1332_mtr_nuplan_118/primary_29a/display29.js"
 ],
 [
  "\u524d\u63d0 4 C4133",
  "cl1332_mtr_nuplan_118/primary_29a/display29_r2.diff"
 ],
 [
  "\u524d\u63d0 4 C4134",
  "cl1332_mtr_nuplan_118/primary_29a/display29_r2.js"
 ],
 [
  "\u524d\u63d0 4 C4135",
  "cl1332_mtr_nuplan_118/primary_29a/raw_call29.py"
 ],
 [
  "\u524d\u63d0 4 C4136",
  "cl1332_mtr_nuplan_118/primary_29a/records/raw_call29.txt"
 ],
 [
  "\u524d\u63d0 4 C4137",
  "cl1332_mtr_nuplan_118/primary_29a/call29.js"
 ],
 [
  "\u524d\u63d0 4 C4138",
  "cl1332_mtr_nuplan_118/primary_29a/call29_r2.diff"
 ],
 [
  "\u524d\u63d0 4 C4139",
  "cl1332_mtr_nuplan_118/primary_29a/call29_r2.js"
 ],
 [
  "\u524d\u63d0 1/4 C4122",
  "cl1332_mtr_nuplan_118/primary_29a/PLAN_P06_29A.md"
 ],
 [
  "\u524d\u63d0 1/4 C4123",
  "cl1332_mtr_nuplan_118/primary_29a/CLAIMS_PLAN_P06_29A.txt"
 ],
 [
  "\u524d\u63d0 1/4 C4124",
  "cl1332_mtr_nuplan_118/primary_29a/records/accept29.txt"
 ],
 [
  "\u524d\u63d0 1/4 C4125",
  "cl1332_mtr_nuplan_118/primary_29a/DELTA_P06_29A.txt"
 ],
 [
  "\u5de5\u5177 0 release 07",
  "C:/Users/12254/.codex/skills/research-core/SKILL.md"
 ],
 [
  "\u5de5\u5177 0 release 07",
  "C:/Users/12254/.codex/skills/research-analysis/SKILL.md"
 ],
 [
  "\u524d\u63d0 1 C3129 static hash only",
  "cl1332_mtr_nuplan_118/exec/dev0607_gate26_pc01/review/01_s06_f3.request.in"
 ],
 [
  "\u524d\u63d0 1 C3129 static hash only",
  "cl1332_mtr_nuplan_118/exec/dev0607_gate26_pc01/review/01_s06_f3.worker.in"
 ],
 [
  "\u524d\u63d0 1 C3129 static hash only",
  "cl1332_mtr_nuplan_118/exec/dev0607_gate26_pc01/review/01_s06_f3.launch.in"
 ],
 [
  "\u524d\u63d0 1 C3129 static hash only",
  "cl1332_mtr_nuplan_118/exec/dev0607_gate26_pc01/review/01_s06_f3.bindings.in"
 ],
 [
  "\u524d\u63d0 1 C3129 static hash only",
  "cl1332_mtr_nuplan_118/exec/dev0607_gate26_pc01/review/02_s06_score.request.in"
 ],
 [
  "\u524d\u63d0 1 C3129 static hash only",
  "cl1332_mtr_nuplan_118/exec/dev0607_gate26_pc01/review/02_s06_score.worker.in"
 ],
 [
  "\u524d\u63d0 1 C3129 static hash only",
  "cl1332_mtr_nuplan_118/exec/dev0607_gate26_pc01/review/02_s06_score.launch.in"
 ],
 [
  "\u524d\u63d0 1 C3129 static hash only",
  "cl1332_mtr_nuplan_118/exec/dev0607_gate26_pc01/review/02_s06_score.bindings.in"
 ],
 [
  "\u524d\u63d0 1 C3129 static hash only",
  "cl1332_mtr_nuplan_118/exec/dev0607_gate26_pc01/review/03_s07_f3.request.in"
 ],
 [
  "\u524d\u63d0 1 C3129 static hash only",
  "cl1332_mtr_nuplan_118/exec/dev0607_gate26_pc01/review/03_s07_f3.worker.in"
 ],
 [
  "\u524d\u63d0 1 C3129 static hash only",
  "cl1332_mtr_nuplan_118/exec/dev0607_gate26_pc01/review/03_s07_f3.launch.in"
 ],
 [
  "\u524d\u63d0 1 C3129 static hash only",
  "cl1332_mtr_nuplan_118/exec/dev0607_gate26_pc01/review/03_s07_f3.bindings.in"
 ],
 [
  "\u524d\u63d0 1 C3129 static hash only",
  "cl1332_mtr_nuplan_118/exec/dev0607_gate26_pc01/review/04_s07_score.request.in"
 ],
 [
  "\u524d\u63d0 1 C3129 static hash only",
  "cl1332_mtr_nuplan_118/exec/dev0607_gate26_pc01/review/04_s07_score.worker.in"
 ],
 [
  "\u524d\u63d0 1 C3129 static hash only",
  "cl1332_mtr_nuplan_118/exec/dev0607_gate26_pc01/review/04_s07_score.launch.in"
 ],
 [
  "\u524d\u63d0 1 C3129 static hash only",
  "cl1332_mtr_nuplan_118/exec/dev0607_gate26_pc01/review/04_s07_score.bindings.in"
 ],
 [
  "\u5de5\u5177 plan and final gates",
  "cl958_reviewer_tools_v6/r3/gate_all.py"
 ],
 [
  "\u5de5\u5177 4 scan or later document",
  "cl1332_mtr_nuplan_118/primary_29a/scan29.py"
 ],
 [
  "\u5de5\u5177 4 scan or later document",
  "cl1332_mtr_nuplan_118/primary_29a/records/scan29.txt"
 ],
 [
  "\u5de5\u5177 4 scan or later document",
  "cl1332_mtr_nuplan_118/primary_29a/HANDOFF_P06_29A.md"
 ],
 [
  "\u5de5\u5177 4 scan or later document",
  "cl1332_mtr_nuplan_118/primary_29a/CLAIMS_HANDOFF_P06_29A.txt"
 ]
]
risk=re.compile(r'''(?i)(?:^|[\s"';&|])((?:Remove-Item|Move-Item|Clear-Content|Set-Content|Stop-Process|rm|rmdir|mv|del|kill|sudo|ssh|scp|curl|Invoke-WebRequest|git\s+(?:push|restore|reset|clean))\b)|\.(unlink|rmdir|remove|rename|kill|send_signal|rmtree)\s*\(|\*\*\* (Delete|Update) File:''')
def sha(x):return hashlib.sha256(x).hexdigest()
with (W/'records/scan29.txt').open('x',encoding='utf-8') as fo,src.open('rb') as f,mmap.mmap(f.fileno(),0,access=mmap.ACCESS_READ) as m:
    def log(*x):print(*x,file=fo,flush=True)
    def pin():
        me=sha(Path(__file__).read_bytes())
        log('self observed',me,'expected',sys.argv[1])
        if me!=sys.argv[1]:raise SystemExit('scanner')
    pin()
    start=m.find(b'DISPATCH_PRIMARY_29A_r2')
    log('source',src,'from DISPATCH_PRIMARY_29A_r2',start,'to snapshot length',len(m))
    log('Only response_item tool inputs, byte offsets, timestamps, call ids, SHA256 of input, lexical flags; no prior task or external sources.')
    if start<0:raise SystemExit('anchor')
    m.seek(m.rfind(b'\n',0,start)+1)
    calls=[]
    flags=[]
    replay=None
    seen=[None]*len(manual)
    while m.tell()<len(m):
        pos=m.tell()
        raw=m.readline()
        if not raw.endswith(b'\n') or b'response_item' not in raw[:200]:continue
        a=json.loads(raw)
        e=a.get('payload',{})
        kind=e.get('type')
        source=raw.decode('utf-8').lower().replace(chr(92),'/').replace('//','/')
        for j,(role,path) in enumerate(manual):
            if not seen[j] and path.rsplit('/',1)[-1].lower() in source:seen[j]=pos
        if replay and e.get('call_id')==replay and 'output' in e:
            log('Display recovery, original response location',pos,'SHA',sha(raw),'id',replay)
        if kind not in ('function_call','custom_tool_call'):continue
        body=str(e.get('input',e.get('arguments','')))
        if body.startswith('await eval(') and 'new:call29_r2.js' in body:replay=e.get('call_id')
        calls.append(pos)
        hits=[z.group().strip() for z in risk.finditer(body)]
        if hits:flags.append(pos)
        log('call',pos,a.get('timestamp'),e.get('name'),e.get('call_id'),sha(body.encode()),'lex',hits,'ops',re.findall(r"(?:eval\(load\(['\"]([a-z0-9_]+)['\"]\)\)|tools\.([a-z_]+))",body)[:12])
    log('call count',len(calls),'lexical flags by byte offset',flags)
    log('First basename mention in active response items including source literals, not OS open tracing. Manual role map supplements generated references and dynamically composed paths.')
    for j,(role,path) in enumerate(manual):log(role,path,'mention',seen[j] if seen[j] else 'manual')
    log('No server or SSH action in this task. No claim on unobserved process state or a scientific outcome.')
    log('Tools: step0_29a.py, raw_js29.py, locate29_r2.py, source29.py, raw_display29.py, raw_call29.py, accept29.py and scan29.py. Python -IB -X utf8 SCRIPT SELF_SHA. For accept29.py append filled plan hash, claims hash.')
    log('Commands: direct Get-Content and Get-FileHash, exact names. Local-only locations printed in records/locate29_r2.txt, nonrecursive. No automatic traversal of document references except bound gate behavior.')
    log('Original administrative source, old handoff/claims, prepared code and hashes only. Cached prior plan/scan formats reused as drafting tools. No older test runs. No live files behind references.')
    log('JS generator and separate display and wrapper parsing failures: original inputs and outputs are in records/raw_js29.txt, records/raw_display29.txt and records/raw_call29.txt. Snapshots and diffs in this same folder.')
    log('Bound gate_all.py reads its own pinned inputs; no process-level or JS expansion tracing. Manual map supplements dynamic strings. This snapshot precedes the final document and companion gate. Only compilation of text and verification of new deliverables follow.')
    pin()
print('v4 P06 29A local log snapshot only')

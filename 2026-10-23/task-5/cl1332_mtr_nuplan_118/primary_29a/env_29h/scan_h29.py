"""v4 C, 29H P06. Read only this NM Codex session, never any task files."""
import hashlib,json,mmap,re,sys
from pathlib import Path
W=Path(__file__).resolve().parent
src=Path('C:/Users/12254/.codex/sessions/2026/12/02/rollout-2026-12-02T23-07-11-01a2374b-9adf-7122-8e4f-82852e1ca366.jsonl')
manual=[
 [
  "\u524d\u63d0 0/1/2 C4800",
  "cl_mainline_coord_resume_20261226/takeover/P09_P06_APPOINTMENTS_29H.md"
 ],
 [
  "\u524d\u63d0 0 C4801",
  "cl_mainline_coord_resume_20261226/takeover/CLAIMS_P09_P06_APPOINTMENTS_29H.txt"
 ],
 [
  "\u524d\u63d0 0/3/4 C1800",
  "cl635_skills_release_active/DISPATCH_CHECK_DISCIPLINE_v4.md"
 ],
 [
  "\u524d\u63d0 0 C27",
  "cl_mainline_operations_20261222/REVIEW_RELEASE_07.tsv"
 ],
 [
  "\u524d\u63d0 0 C4802",
  "cl_mainline_coord_resume_20261226/takeover/records/owner_primary29h.json"
 ],
 [
  "\u524d\u63d0 0/1 C4803",
  "cl1332_mtr_nuplan_118/primary_29a/collect_29f/HANDOFF_P06_29F.md"
 ],
 [
  "\u524d\u63d0 0 C4804",
  "cl1332_mtr_nuplan_118/primary_29a/collect_29f/CLAIMS_HANDOFF_P06_29F.txt"
 ],
 [
  "\u524d\u63d0 1/3 C4606",
  "cl1332_mtr_nuplan_118/primary_29a/collect_29f/disks06.py"
 ],
 [
  "\u524d\u63d0 1/3 C4607",
  "cl1332_mtr_nuplan_118/primary_29a/collect_29f/runtime06.py"
 ],
 [
  "\u524d\u63d0 0/3 C4611",
  "cl1332_mtr_nuplan_118/primary_29a/collect_29f/records/accept_f.txt"
 ],
 [
  "\u524d\u63d0 0 C4600",
  "cl_mainline_coord_resume_20261226/takeover/P06_ADMIN_COLLECTION_PREP_29F.md"
 ],
 [
  "\u524d\u63d0 0 C4601",
  "cl_mainline_coord_resume_20261226/takeover/CLAIMS_P06_ADMIN_COLLECTION_PREP_29F.txt"
 ],
 [
  "\u524d\u63d0 0/2 C4602",
  "cl1332_mtr_nuplan_118/primary_29a/admin_29d/HANDOFF_P06_29D.md"
 ],
 [
  "\u524d\u63d0 0 C4603",
  "cl1332_mtr_nuplan_118/primary_29a/admin_29d/CLAIMS_HANDOFF_P06_29D.txt"
 ],
 [
  "\u524d\u63d0 0/2 C4412",
  "cl1332_mtr_nuplan_118/primary_29a/admin_29d/DELTA_AND_INPUTS_P06_29D.txt"
 ],
 [
  "\u524d\u63d0 1/2 C4406",
  "cl1332_mtr_nuplan_118/primary_29a/admin_29d/ADMIN06_29D.in.json"
 ],
 [
  "\u524d\u63d0 1/2/3 C4407",
  "cl1332_mtr_nuplan_118/primary_29a/admin_29d/receive06.py"
 ],
 [
  "\u524d\u63d0 1 C3201",
  "cl1332_mtr_nuplan_118/exec/dev0607_gate26_pc01/start_evidence_pc01/witness.py"
 ],
 [
  "\u524d\u63d0 1/2 C3323",
  "cl1332_mtr_nuplan_118/exec/dev0607_gate26_pc01/prestart_admin_1228/PREFLIGHT_241.in.json"
 ],
 [
  "\u524d\u63d0 1 C3206",
  "cl1332_mtr_nuplan_118/exec/dev0607_gate26_pc01/start_evidence_pc01/01_s06_f3.in"
 ],
 [
  "\u524d\u63d0 1 C4612",
  "cl1332_mtr_nuplan_118/primary_29a/collect_29f/DELTA_P06_29F.txt"
 ],
 [
  "\u524d\u63d0 0 C4805",
  "cl1332_mtr_nuplan_118/primary_29a/env_29h/step0_h.py"
 ],
 [
  "\u524d\u63d0 0 C4806",
  "cl1332_mtr_nuplan_118/primary_29a/env_29h/records/step0_h.txt"
 ],
 [
  "\u524d\u63d0 1/3 C4807",
  "cl1332_mtr_nuplan_118/primary_29a/env_29h/P06_ENV_29H.in.json"
 ],
 [
  "\u524d\u63d0 1 C4808",
  "cl1332_mtr_nuplan_118/primary_29a/env_29h/request_h.py"
 ],
 [
  "\u524d\u63d0 1 C4809",
  "cl1332_mtr_nuplan_118/primary_29a/env_29h/DRAFT_SCOPE_H.txt"
 ],
 [
  "\u524d\u63d0 1/3 C4810",
  "cl1332_mtr_nuplan_118/primary_29a/env_29h/request_h_r2.py"
 ],
 [
  "\u524d\u63d0 2/3 C4811",
  "cl1332_mtr_nuplan_118/primary_29a/env_29h/parse_h.py"
 ],
 [
  "\u524d\u63d0 3 C4812",
  "cl1332_mtr_nuplan_118/primary_29a/env_29h/accept_h.py"
 ],
 [
  "\u524d\u63d0 3 C4813",
  "cl1332_mtr_nuplan_118/primary_29a/env_29h/PLAN_P06_29H.md"
 ],
 [
  "\u524d\u63d0 3 C4814",
  "cl1332_mtr_nuplan_118/primary_29a/env_29h/CLAIMS_PLAN_P06_29H.txt"
 ],
 [
  "\u524d\u63d0 3 C4815",
  "cl1332_mtr_nuplan_118/primary_29a/env_29h/records/accept_h.txt"
 ],
 [
  "\u524d\u63d0 1/2/3 C4816",
  "cl1332_mtr_nuplan_118/primary_29a/env_29h/DELTA_AND_PORTS_P06_29H.txt"
 ],
 [
  "\u5de5\u5177 0 \u7b2c07\u7248",
  "C:/Users/12254/.codex/skills/research-core/SKILL.md"
 ],
 [
  "\u5de5\u5177 0 \u7b2c07\u7248",
  "C:/Users/12254/.codex/skills/research-analysis/SKILL.md"
 ],
 [
  "\u5de5\u5177 0/3/4 \u6587\u8bc1",
  "cl958_reviewer_tools_v6/r3/gate_all.py"
 ],
 [
  "\u80cc\u666f \u672c\u4f1a\u8bdd\u5df2\u6709\u6587\u672c\u4ec5\u4f9b\u7248\u5f0f\u6216\u683c\u5f0f\u53c2\u8003",
  "cl1332_mtr_nuplan_118/primary_29a/admin_29d/accept_d.py"
 ],
 [
  "\u80cc\u666f \u672c\u4f1a\u8bdd\u5df2\u6709\u6587\u672c\u4ec5\u4f9b\u7248\u5f0f\u6216\u683c\u5f0f\u53c2\u8003",
  "cl1332_mtr_nuplan_118/primary_29a/collect_29f/scan_f29.py"
 ],
 [
  "\u80cc\u666f \u672c\u4f1a\u8bdd\u5df2\u6709\u6587\u672c\u4ec5\u4f9b\u7248\u5f0f\u6216\u683c\u5f0f\u53c2\u8003",
  "cl1332_mtr_nuplan_118/exec/dev0607_gate26_pc01/prestart_admin_1228/admin_link.py"
 ],
 [
  "\u524d\u63d0 4 \u626b\u63cf",
  "cl1332_mtr_nuplan_118/primary_29a/env_29h/scan_h29.py"
 ],
 [
  "\u524d\u63d0 4 \u626b\u63cf",
  "cl1332_mtr_nuplan_118/primary_29a/env_29h/records/scan_h29.txt"
 ],
 [
  "\u5de5\u5177 4 \u5feb\u7167\u540e\u4ea4\u63a5\u6587\u8bc1",
  "cl1332_mtr_nuplan_118/primary_29a/env_29h/HANDOFF_P06_29H.md"
 ],
 [
  "\u5de5\u5177 4 \u5feb\u7167\u540e\u4ea4\u63a5\u6587\u8bc1",
  "cl1332_mtr_nuplan_118/primary_29a/env_29h/CLAIMS_HANDOFF_P06_29H.txt"
 ]
]
risk=re.compile(r'''(?i)(?:^|[\s"';&|])((?:Remove-Item|Move-Item|Clear-Content|Set-Content|Stop-Process|rm|rmdir|mv|del|kill|sudo|ssh|scp|curl|Invoke-WebRequest|git\s+(?:push|restore|reset|clean))\b)|\.(unlink|rmdir|remove|rename|kill|send_signal|rmtree)\s*\(|\*\*\* (Delete|Update) File:''')
def sha(x):return hashlib.sha256(x).hexdigest()
with (W/'records/scan_h29.txt').open('x',encoding='utf-8') as fo,src.open('rb') as f,mmap.mmap(f.fileno(),0,access=mmap.ACCESS_READ) as m:
    def log(*x):print(*x,file=fo,flush=True)
    def pin():
        me=sha(Path(__file__).read_bytes())
        log('self observed',me,'expected',sys.argv[1])
        if me!=sys.argv[1]:raise SystemExit('scanner')
    pin()
    start=m.find(b'P09_P06_APPOINTMENTS_29H')
    log('source',src,'from P09_P06_APPOINTMENTS_29H',start,'to snapshot length',len(m))
    log('Only response_item tool inputs, byte offsets, timestamps, call ids, SHA256 of input, lexical flags; no prior task or external sources.')
    if start<0:raise SystemExit('anchor')
    m.seek(m.rfind(b'\n',0,start)+1)
    calls=[]
    flags=[]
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
        if kind not in ('function_call','custom_tool_call'):continue
        body=str(e.get('input',e.get('arguments','')))
        calls.append(pos)
        hits=[z.group().strip() for z in risk.finditer(body)]
        if hits:flags.append(pos)
        log('call',pos,a.get('timestamp'),e.get('name'),e.get('call_id'),sha(body.encode()),'lex',hits,'ops',re.findall(r"(?:eval\(load\(['\"]([a-z0-9_]+)['\"]\)\)|tools\.([a-z_]+))",body)[:12])
    log('call count',len(calls),'lexical flags by byte offset',flags)
    log('First basename mention in active response items including source literals, not OS open tracing. Manual role map supplements generated references and dynamically composed paths.')
    for j,(role,path) in enumerate(manual):log(role,path,'mention',seen[j] if seen[j] else 'manual')
    log('No remote command, remote receipt, real observation, station log access, directory traversal or external data. No inference about any missing remote file.')
    log('New PC scripts: step0_h.py, accept_h.py, scan_h29.py via python -IB -X utf8 SCRIPT SELF_SHA. Acceptance adds PLAN_SHA and CLAIMS_SHA. Python used only local preparatory files and synthetic responses.')
    log('PowerShell Get-Content and Get-FileHash on named items, isolated new work and records folder. Added source files via apply_patch and wrote new outputs exclusively. Bound gate_all.py checks cited files by design.')
    log('No prior acceptance invoked. Cached material includes this session template, source and prior handoff format. No operational transport receipt was opened for evidence.')
    log('Limit: no dynamic expansion or child tracing. After this snapshot only prepare handoff, gate it and read local proof hashes and scan. No permission to deploy or initiate any measurement.')
    pin()
print('v4 29H local scan snapshot')

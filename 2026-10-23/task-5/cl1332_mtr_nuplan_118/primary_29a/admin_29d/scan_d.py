"""v4 C, 29D P06. Read only this NM Codex session, never any task files."""
import hashlib,json,mmap,re,sys
from pathlib import Path
W=Path(__file__).resolve().parent
src=Path('C:/Users/12254/.codex/sessions/2026/12/02/rollout-2026-12-02T23-07-11-01a2374b-9adf-7122-8e4f-82852e1ca366.jsonl')
manual=[
 [
  "\u524d\u63d0 0/1/2 C4400",
  "cl_mainline_coord_resume_20261226/takeover/PRIMARY_FOLLOW_ON_29D.md"
 ],
 [
  "\u524d\u63d0 0/1/2 C4401",
  "cl_mainline_coord_resume_20261226/takeover/CLAIMS_PRIMARY_FOLLOW_ON_29D.txt"
 ],
 [
  "\u524d\u63d0 0 C1800",
  "cl635_skills_release_active/DISPATCH_CHECK_DISCIPLINE_v4.md"
 ],
 [
  "\u524d\u63d0 0 C4100",
  "cl_mainline_coord_resume_20261226/takeover/DISPATCH_PRIMARY_29A_r2.md"
 ],
 [
  "\u524d\u63d0 0 C4101",
  "cl_mainline_coord_resume_20261226/takeover/CLAIMS_DISPATCH_PRIMARY_29A_r2.txt"
 ],
 [
  "\u524d\u63d0 0/1/2 C4402",
  "cl1332_mtr_nuplan_118/primary_29a/HANDOFF_P06_29A_r2.md"
 ],
 [
  "\u524d\u63d0 0/1/2 C4403",
  "cl1332_mtr_nuplan_118/primary_29a/CLAIMS_HANDOFF_P06_29A_r2.txt"
 ],
 [
  "\u524d\u63d0 0/1/2 C3036",
  "cl_mainline_coord_resume_20261226/takeover/REVIEW_NUPLAN_0607_GATE_R2_AND_241_20261226.md"
 ],
 [
  "\u524d\u63d0 0/1/2 C3037",
  "cl_mainline_coord_resume_20261226/takeover/CLAIMS_REVIEW_NUPLAN_0607_GATE_R2_AND_241_20261226.txt"
 ],
 [
  "\u524d\u63d0 0 C27",
  "cl_mainline_operations_20261222/REVIEW_RELEASE_07.tsv"
 ],
 [
  "\u5de5\u5177 0 Core",
  "C:/Users/12254/.codex/skills/research-core/SKILL.md"
 ],
 [
  "\u5de5\u5177 0 Analysis",
  "C:/Users/12254/.codex/skills/research-analysis/SKILL.md"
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
  "\u524d\u63d0 1/2/3 C3201",
  "cl1332_mtr_nuplan_118/exec/dev0607_gate26_pc01/start_evidence_pc01/witness.py"
 ],
 [
  "\u524d\u63d0 1/2/3 C3206",
  "cl1332_mtr_nuplan_118/exec/dev0607_gate26_pc01/start_evidence_pc01/01_s06_f3.in"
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
  "\u524d\u63d0 1/2/3 C4120",
  "cl1332_mtr_nuplan_118/primary_29a/entry29.py"
 ],
 [
  "\u524d\u63d0 0 C4124",
  "cl1332_mtr_nuplan_118/primary_29a/records/accept29.txt"
 ],
 [
  "\u524d\u63d0 0/1/2 C4125",
  "cl1332_mtr_nuplan_118/primary_29a/DELTA_P06_29A.txt"
 ],
 [
  "\u524d\u63d0 0/1/2 C3328",
  "cl1332_mtr_nuplan_118/exec/dev0607_gate26_pc01/prestart_admin_1228/DELTA_ADMIN_28.txt"
 ],
 [
  "\u80cc\u666f \u5148\u524d\u4ea4\u63a5\u65e2\u6709\u4f1a\u8bdd\u6765\u6e90 C4110",
  "cl1332_mtr_nuplan_118/exec/dev0607_gate26_pc01/prestart_admin_1228/HANDOFF_ADMIN28.md"
 ],
 [
  "\u80cc\u666f \u5148\u524d\u4ea4\u63a5\u65e2\u6709\u4f1a\u8bdd\u6765\u6e90 C4111",
  "cl1332_mtr_nuplan_118/exec/dev0607_gate26_pc01/prestart_admin_1228/CLAIMS_HANDOFF_ADMIN28.txt"
 ],
 [
  "\u80cc\u666f \u5148\u524d\u4ea4\u63a5\u65e2\u6709\u4f1a\u8bdd\u6765\u6e90 C4114",
  "cl1332_mtr_nuplan_118/primary_29a/records/locate29_r2.txt"
 ],
 [
  "\u5de5\u5177 0 C4404",
  "cl1332_mtr_nuplan_118/primary_29a/admin_29d/step0_d.py"
 ],
 [
  "\u524d\u63d0 0 C4405",
  "cl1332_mtr_nuplan_118/primary_29a/admin_29d/records/step0_d.txt"
 ],
 [
  "\u524d\u63d0 1/2/3 C4406",
  "cl1332_mtr_nuplan_118/primary_29a/admin_29d/ADMIN06_29D.in.json"
 ],
 [
  "\u524d\u63d0 1/2/3 C4407",
  "cl1332_mtr_nuplan_118/primary_29a/admin_29d/receive06.py"
 ],
 [
  "\u524d\u63d0 3 C4408",
  "cl1332_mtr_nuplan_118/primary_29a/admin_29d/accept_d.py"
 ],
 [
  "\u524d\u63d0 3 C4409",
  "cl1332_mtr_nuplan_118/primary_29a/admin_29d/PLAN_P06_29D.md"
 ],
 [
  "\u524d\u63d0 3 C4410",
  "cl1332_mtr_nuplan_118/primary_29a/admin_29d/CLAIMS_PLAN_P06_29D.txt"
 ],
 [
  "\u524d\u63d0 3 C4411",
  "cl1332_mtr_nuplan_118/primary_29a/admin_29d/records/accept_d.txt"
 ],
 [
  "\u524d\u63d0 1/2/3 C4412",
  "cl1332_mtr_nuplan_118/primary_29a/admin_29d/DELTA_AND_INPUTS_P06_29D.txt"
 ],
 [
  "\u5de5\u5177 \u6587\u8bc1",
  "cl958_reviewer_tools_v6/r3/gate_all.py"
 ],
 [
  "\u5de5\u5177 \u5df2\u5b58\u626b\u63cf\u7248\u5f0f\uff0c\u590d\u7528\u672c\u4f1a\u8bdd\u7f13\u5b58",
  "cl1332_mtr_nuplan_118/primary_29a/scan29.py"
 ],
 [
  "\u5de5\u5177 3/4 \u626b\u63cf\u6216\u540e\u7eed\u6587\u8bc1",
  "cl1332_mtr_nuplan_118/primary_29a/admin_29d/scan_d.py"
 ],
 [
  "\u5de5\u5177 3/4 \u626b\u63cf\u6216\u540e\u7eed\u6587\u8bc1",
  "cl1332_mtr_nuplan_118/primary_29a/admin_29d/records/scan_d.txt"
 ],
 [
  "\u5de5\u5177 3/4 \u626b\u63cf\u6216\u540e\u7eed\u6587\u8bc1",
  "cl1332_mtr_nuplan_118/primary_29a/admin_29d/HANDOFF_P06_29D.md"
 ],
 [
  "\u5de5\u5177 3/4 \u626b\u63cf\u6216\u540e\u7eed\u6587\u8bc1",
  "cl1332_mtr_nuplan_118/primary_29a/admin_29d/CLAIMS_HANDOFF_P06_29D.txt"
 ]
]
risk=re.compile(r'''(?i)(?:^|[\s"';&|])((?:Remove-Item|Move-Item|Clear-Content|Set-Content|Stop-Process|rm|rmdir|mv|del|kill|sudo|ssh|scp|curl|Invoke-WebRequest|git\s+(?:push|restore|reset|clean))\b)|\.(unlink|rmdir|remove|rename|kill|send_signal|rmtree)\s*\(|\*\*\* (Delete|Update) File:''')
def sha(x):return hashlib.sha256(x).hexdigest()
with (W/'records/scan_d.txt').open('x',encoding='utf-8') as fo,src.open('rb') as f,mmap.mmap(f.fileno(),0,access=mmap.ACCESS_READ) as m:
    def log(*x):print(*x,file=fo,flush=True)
    def pin():
        me=sha(Path(__file__).read_bytes())
        log('self observed',me,'expected',sys.argv[1])
        if me!=sys.argv[1]:raise SystemExit('scanner')
    pin()
    start=m.find(b'PRIMARY_FOLLOW_ON_29D')
    log('source',src,'from PRIMARY_FOLLOW_ON_29D',start,'to snapshot length',len(m))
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
    log('No server or SSH action in this task. No claim on unobserved process state or a scientific outcome.')
    log('Local invocations: step0_d.py, accept_d.py and scan_d.py via python -IB -X utf8 SCRIPT SELF_SHA. For acceptance add filled plan SHA and companion SHA. No previous test invoked.')
    log('PowerShell Get-Content specific dispatch and companion, Get-FileHash for new local items, New-Item isolated records folder. New files via apply_patch and exclusive outputs. Bound gate_all.py checks named files by design.')
    log('Templates, modules and previous evidence only. Cached scan templates scan_f.py and scan29.py, direct administrative citations and scripts from this session are editing tools or background. No directory traversal, SSH, real log, real environment measurement or reservation.')
    log('This snapshot omits dynamic expansion, child internals and work after it. Subsequent document, gate and hash checks are manually accounted for. No inference of missing remote files.')
    pin()
print('v4 29D local scan snapshot')

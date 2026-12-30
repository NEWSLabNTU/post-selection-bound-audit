"""v4 C, 29K P06. This session only."""
import hashlib,json,mmap,re,sys
from pathlib import Path
W=Path(__file__).resolve().parent
src=Path('C:/Users/12254/.codex/sessions/2026/12/02/rollout-2026-12-02T23-07-11-01a2374b-9adf-7122-8e4f-82852e1ca366.jsonl')
manual=[
 [
  "\u524d\u63d0 0 C6400",
  "cl_mainline_coord_resume_20261226/takeover/P06_P09_ORIGIN_29K.md"
 ],
 [
  "\u524d\u63d0 0 C6401",
  "cl_mainline_coord_resume_20261226/takeover/CLAIMS_P06_P09_ORIGIN_29K.txt"
 ],
 [
  "\u524d\u63d0 0 C4038",
  "cl_mainline_coord_resume_20261226/takeover/records/owner_primary29h.json"
 ],
 [
  "\u524d\u63d0 0 C6402",
  "cl1332_mtr_nuplan_118/primary_29a/env_29h/29i/29j/HANDOFF_P06_29J.md"
 ],
 [
  "\u524d\u63d0 0 C6403",
  "cl1332_mtr_nuplan_118/primary_29a/env_29h/29i/29j/CLAIMS_HANDOFF_P06_29J.txt"
 ],
 [
  "\u524d\u63d0 0 C6000",
  "cl_mainline_coord_resume_20261226/takeover/P06_VOLUME_ORDER_29J.md"
 ],
 [
  "\u524d\u63d0 0 C6001",
  "cl_mainline_coord_resume_20261226/takeover/CLAIMS_P06_VOLUME_ORDER_29J.txt"
 ],
 [
  "\u524d\u63d0 0 C13",
  "cl_mainline_coord_resume_20261226/takeover/OWNER_1308_20261226.txt"
 ],
 [
  "\u524d\u63d0 0 C27",
  "cl_mainline_operations_20261222/REVIEW_RELEASE_07.tsv"
 ],
 [
  "\u524d\u63d0 0 C1800",
  "cl635_skills_release_active/DISPATCH_CHECK_DISCIPLINE_v4.md"
 ],
 [
  "\u80cc\u666f\u3000\u8303\u56f4\u5185\u65e7\u6587\u8bc1 C4550",
  "cl_mainline_second_use_20261226/NOTE_TO_COORDINATOR_SUPP04_AND_SPEED_20261229.md"
 ],
 [
  "\u524d\u63d0 0 C4617",
  "cl1332_mtr_nuplan_118/primary_29a/env_29h/29i/outer_29i/HANDOFF_P06_OUTER_29I.md"
 ],
 [
  "\u80cc\u666f\u3000\u8303\u56f4\u5185\u65e7\u6587\u8bc1 C4642",
  "cl_mainline_coord_resume_20261226/takeover/records/owner_29k.json"
 ],
 [
  "\u524d\u63d0 0 C4960",
  "cl1332_mtr_nuplan_118/primary_29a/env_29h/29i/29j/P06_FIRST_29J.md"
 ],
 [
  "\u524d\u63d0 0 C4961",
  "cl1332_mtr_nuplan_118/primary_29a/env_29h/29i/29j/CLAIMS_P06_FIRST_29J.txt"
 ],
 [
  "\u80cc\u666f\u3000\u8303\u56f4\u5185\u65e7\u6587\u8bc1 C4981",
  "cl_mainline_coord_resume_20261226/takeover/records/P06_P09_S04_review_29K.txt"
 ],
 [
  "\u80cc\u666f\u3000\u8303\u56f4\u5185\u65e7\u6587\u8bc1 C5029",
  "cl_mainline_coord_resume_20261226/takeover/records/P12_accept_efficiency_29K.txt"
 ],
 [
  "\u524d\u63d0 1/2 C4063",
  "cl_mainline_coord_resume_20261226/takeover/P06_REFERENCE_29H.json"
 ],
 [
  "\u524d\u63d0 1/2 C4416",
  "cl1328_wf_origin/nuplan_service241_import_pc01/short01/request_r2.sh"
 ],
 [
  "\u80cc\u666f\u3000\u8303\u56f4\u5185\u65e7\u6587\u8bc1 C4438",
  "cl_mainline_coord_resume_20261226/takeover/records/bind_admin29i.txt"
 ],
 [
  "\u524d\u63d0 1/2 C5059",
  "cl1332_mtr_nuplan_118/primary_29a/env_29h/29i/records/receive_i.txt"
 ],
 [
  "\u524d\u63d0 1/2 C5302",
  "cl_mainline_coord_resume_20261226/takeover/records/software_primary29i.txt"
 ],
 [
  "\u524d\u63d0 1/2 C3895",
  "cl131_post_seed2_tools/phase_b/ssh_log.py"
 ],
 [
  "\u80cc\u666f\u3000\u8303\u56f4\u5185\u65e7\u6587\u8bc1 C5705",
  "cl1332_mtr_nuplan_118/primary_29a/env_29h/29i/outer_29i/P06_OUTER_29I.sh"
 ],
 [
  "\u524d\u63d0 1/2 C5809",
  "cl1332_mtr_nuplan_118/primary_29a/env_29h/29i/outer_29i/records/check_outer.txt"
 ],
 [
  "\u524d\u63d0 0 C4618",
  "cl1332_mtr_nuplan_118/primary_29a/env_29h/29i/outer_29i/CLAIMS_HANDOFF_P06_OUTER_29I.txt"
 ],
 [
  "\u524d\u63d0 0 C6167",
  "cl1332_mtr_nuplan_118/primary_29a/env_29h/29i/29j_r3/records/accept_29j.txt"
 ],
 [
  "\u524d\u63d0 1/2 C6018",
  "cl1332_mtr_nuplan_118/primary_29a/env_29h/29i/29j/sources29j.py"
 ],
 [
  "\u524d\u63d0 1/2 C6020",
  "cl1332_mtr_nuplan_118/primary_29a/env_29h/29i/29j/load29j.py"
 ],
 [
  "\u524d\u63d0 1/2 C3201",
  "cl1332_mtr_nuplan_118/exec/dev0607_gate26_pc01/start_evidence_pc01/witness.py"
 ],
 [
  "\u524d\u63d0 1/2 C3206",
  "cl1332_mtr_nuplan_118/exec/dev0607_gate26_pc01/start_evidence_pc01/01_s06_f3.in"
 ],
 [
  "\u524d\u63d0 1/2 C4607",
  "cl1332_mtr_nuplan_118/primary_29a/collect_29f/runtime06.py"
 ],
 [
  "\u524d\u63d0 1/2 C3323",
  "cl1332_mtr_nuplan_118/exec/dev0607_gate26_pc01/prestart_admin_1228/PREFLIGHT_241.in.json"
 ],
 [
  "\u524d\u63d0 1/2 C5046",
  "cl1332_mtr_nuplan_118/exec/dev0607_gate26_pc01/prestart_admin_1228/admin_link.py"
 ],
 [
  "\u524d\u63d0 1/2 C4231",
  "cl1332_mtr_nuplan_118/primary_29a/admin_29d/receive06.py"
 ],
 [
  "\u80cc\u666f\u3000\u8303\u56f4\u5185\u65e7\u6587\u8bc1 C4493",
  "cl1332_mtr_nuplan_118/exec/dev0607_gate26_pc01/prepare.py"
 ],
 [
  "\u5de5\u5177\u30000/1 C6404",
  "cl1332_mtr_nuplan_118/primary_29a/env_29h/29i/29k/step0_29k.py"
 ],
 [
  "\u524d\u63d0 0 C6405",
  "cl1332_mtr_nuplan_118/primary_29a/env_29h/29i/29k/records/step0_29k.txt"
 ],
 [
  "\u524d\u63d0 0 C6406",
  "cl1332_mtr_nuplan_118/primary_29a/env_29h/29i/29k/records/ORIGIN_29K.txt"
 ],
 [
  "\u5de5\u5177\u30000/1 C6407",
  "cl1332_mtr_nuplan_118/primary_29a/env_29h/29i/29k/basis29k.py"
 ],
 [
  "\u524d\u63d0 0 C6408",
  "cl1332_mtr_nuplan_118/primary_29a/env_29h/29i/29k/records/basis29k.txt"
 ],
 [
  "\u524d\u63d0 1/2 C6409",
  "cl1332_mtr_nuplan_118/primary_29a/env_29h/29i/29k/P06_BASE_29K.sh"
 ],
 [
  "\u524d\u63d0 1/2 C6410",
  "cl1332_mtr_nuplan_118/primary_29a/env_29h/29i/29k/P06_LOAD_29K.sh.in"
 ],
 [
  "\u524d\u63d0 1/2 C6411",
  "cl1332_mtr_nuplan_118/primary_29a/env_29h/29i/29k/bind29k.py"
 ],
 [
  "\u5de5\u5177\u30000/1 C6412",
  "cl1332_mtr_nuplan_118/primary_29a/env_29h/29i/29k/accept29k.py"
 ],
 [
  "\u524d\u63d0 1 C6413",
  "cl1332_mtr_nuplan_118/primary_29a/env_29h/29i/29k/PLAN_29K.md"
 ],
 [
  "\u524d\u63d0 1 C6414",
  "cl1332_mtr_nuplan_118/primary_29a/env_29h/29i/29k/CLAIMS_PLAN_29K.txt"
 ],
 [
  "\u524d\u63d0 1 C6415",
  "cl1332_mtr_nuplan_118/primary_29a/env_29h/29i/29k/records/accept29k.txt"
 ],
 [
  "\u5de5\u5177\u3000\u6587\u8bc1",
  "cl958_reviewer_tools_v6/r3/gate_all.py"
 ],
 [
  "\u5de5\u5177\u3000\u6280\u80fd",
  "C:/Users/12254/.codex/skills/research-core/SKILL.md"
 ],
 [
  "\u5de5\u5177\u3000\u6280\u80fd",
  "C:/Users/12254/.codex/skills/research-analysis/SKILL.md"
 ],
 [
  "\u5de5\u5177\u3000\u672c\u4eba\u4f1a\u8bdd",
  "C:/Users/12254/.codex/sessions/2026/12/02/rollout-2026-12-02T23-07-11-01a2374b-9adf-7122-8e4f-82852e1ca366.jsonl"
 ],
 [
  "\u5de5\u5177\u3000\u626b\u63cf",
  "cl1332_mtr_nuplan_118/primary_29a/env_29h/29i/29k/scan_29k.py"
 ],
 [
  "\u524d\u63d0 3 \u626b\u63cf\u8f93\u51fa",
  "cl1332_mtr_nuplan_118/primary_29a/env_29h/29i/29k/records/scan_29k.txt"
 ],
 [
  "\u5de5\u5177\u3000\u9884\u5217\u4ea4\u4ed8",
  "cl1332_mtr_nuplan_118/primary_29a/env_29h/29i/29k/HANDOFF_P06_29K.md"
 ],
 [
  "\u5de5\u5177\u3000\u9884\u5217\u56de\u6267",
  "cl1332_mtr_nuplan_118/primary_29a/env_29h/29i/29k/CLAIMS_HANDOFF_P06_29K.txt"
 ]
]
risk=re.compile(r'''(?i)(?:^|[\s"';&|])((?:Remove-Item|Move-Item|Clear-Content|Set-Content|Stop-Process|rm|rmdir|mv|del|kill|sudo|ssh|scp|curl|Invoke-WebRequest|git\s+(?:push|restore|reset|clean))\b)|\.(unlink|rmdir|remove|rename|kill|send_signal|rmtree)\s*\(|\*\*\* (Delete|Update) File:''')
def sha(x):return hashlib.sha256(x).hexdigest()
with (W/'records/scan_29k.txt').open('x',encoding='utf-8') as fo,src.open('rb') as f,mmap.mmap(f.fileno(),0,access=mmap.ACCESS_READ) as m:
    def log(*x):print(*x,file=fo,flush=True)
    def pin():
        me=sha(Path(__file__).read_bytes())
        log('self observed',me,'expected',sys.argv[1])
        if me!=sys.argv[1]:raise SystemExit('scanner')
    pin()
    start=m.find(b'P06_P09_ORIGIN_29K.md')
    log('source',src,'from P06_P09_ORIGIN_29K.md',start,'to snapshot length',len(m))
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
        if hits:
            flags.append(pos)
            for z in risk.finditer(body):log('literal',pos,repr(body[max(0,z.start()-24):z.end()+29]))
        log('call',pos,a.get('timestamp'),e.get('name'),e.get('call_id'),sha(body.encode()),'lex',hits,'ops',re.findall(r"(?:eval\(load\(['\"]([a-z0-9_]+)['\"]\)\)|tools\.([a-z_]+))",body)[:12])
    log('call count',len(calls),'lexical flags by byte offset',flags)
    log('First basename mention in active response items including source literals, not OS open tracing. Manual role map supplements generated references and dynamically composed paths.')
    for j,(role,path) in enumerate(manual):log(role,path,'mention',seen[j] if seen[j] else 'manual')
    log('Manual: 29K only. PC sources, Test-Path and Get-Item on this session, Get-Content, Get-FileHash, apply_patch additions, pinned document tools and Python -IB -X utf8 with self hashes.')
    log('Scripts: step0_29k, basis29k, accept29k with plan and receipt hashes, scan_29k. Only definitions and in-memory substitutes, no Linux backend or original channel executed.')
    log('Manual: helper-generated file names and program dependencies covered by bindings. Later readback, drafting, document gate and final hashes supplement this snapshot. No real readings or remote ranges to attach.')
    pin()
print('29K current task local scan.')

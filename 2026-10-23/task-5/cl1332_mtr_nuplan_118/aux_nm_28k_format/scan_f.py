"""v4 C, 28K format supplement. Read only this NM Codex session, never any task files."""
import hashlib,json,mmap,re,sys
from pathlib import Path
W=Path(__file__).resolve().parent
src=Path('C:/Users/12254/.codex/sessions/2026/12/02/rollout-2026-12-02T23-07-11-01a2374b-9adf-7122-8e4f-82852e1ca366.jsonl')
manual=[
 [
  "\u524d\u63d0 0 C4000",
  "cl_mainline_coord_resume_20261226/takeover/DISPATCH_N10_FORMAT_28K.md"
 ],
 [
  "\u524d\u63d0 0 C4001",
  "cl_mainline_coord_resume_20261226/takeover/CLAIMS_DISPATCH_N10_FORMAT_28K.txt"
 ],
 [
  "\u524d\u63d0 0 C3770",
  "cl_mainline_coord_resume_20261226/takeover/DISPATCH_ONE_PASS_AND_SEPARATE_RECEIPTS_28K.md"
 ],
 [
  "\u524d\u63d0 0 C3771",
  "cl_mainline_coord_resume_20261226/takeover/CLAIMS_DISPATCH_ONE_PASS_AND_SEPARATE_RECEIPTS_28K.txt"
 ],
 [
  "\u524d\u63d0 0 C4002",
  "cl_mainline_coord_resume_20261226/takeover/records/nmk_interface_28k.json"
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
  "\u524d\u63d0 1,2 C3742",
  "cl1332_mtr_nuplan_118/exec/scoring_prelaunch/r3/bundle_s06/candidate_01/access_io.py"
 ],
 [
  "\u524d\u63d0 1,2 C3743",
  "cl1332_mtr_nuplan_118/exec/scoring_prelaunch/r3/bundle_s06/candidate_01/scoring_entries.py"
 ],
 [
  "\u524d\u63d0 1,2 C3744",
  "cl1332_mtr_nuplan_118/exec/scoring_prelaunch/r3/bundle_s06/candidate_01/registered_scores.py"
 ],
 [
  "\u524d\u63d0 1,2 C3745",
  "cl1332_mtr_nuplan_118/exec/scoring_prelaunch/r3/bundle_s06/candidate_01/preconditions.py"
 ],
 [
  "\u524d\u63d0 1,2 C3746",
  "cl1332_mtr_nuplan_118/exec/scoring_prelaunch/r3/bundle_s06/candidate_01/mtr_binding.py"
 ],
 [
  "\u524d\u63d0 1,2 C3747",
  "cl1332_mtr_nuplan_118/exec/scoring_prelaunch/r3/bundle_s06/candidate_01/wfledger/scoring.py"
 ],
 [
  "\u524d\u63d0 1,2 C3755",
  "cl1332_mtr_nuplan_118/aux_28i/nm10_i.py"
 ],
 [
  "\u524d\u63d0 1,2 C3756",
  "cl1332_mtr_nuplan_118/aux_nm_28j_parent/nm10_parent.py"
 ],
 [
  "\u524d\u63d0 1,2 C3763",
  "cl829_mtr_formal_training_entry/exec/mtr_noise_20261212/pkg/noise_rows.py"
 ],
 [
  "\u524d\u63d0 1,2 C3764",
  "cl829_mtr_formal_training_entry/exec/mtr_noise_20261212/pkg/ledger_4090_r3.py"
 ],
 [
  "\u524d\u63d0 1,2 C3765",
  "cl1332_mtr_nuplan_118/exec/scoring_prelaunch/r3/bundle_s06/candidate_01/wfledger/ledger.py"
 ],
 [
  "\u524d\u63d0 1,2 C3766",
  "cl1332_mtr_nuplan_118/exec/dev0607_gate26_pc01/prepare.py"
 ],
 [
  "\u524d\u63d0 1,2 C3768",
  "cl1332_mtr_nuplan_118/exec/scoring_prelaunch/r3/bundle_s06/candidate_01/wfledger/history.py"
 ],
 [
  "\u524d\u63d0 1,2 C3780",
  "cl1332_mtr_nuplan_118/aux_nm_28k/noise06_window.py"
 ],
 [
  "\u5de5\u5177 C4010",
  "cl1332_mtr_nuplan_118/aux_nm_28k_format/step0_format.py"
 ],
 [
  "\u524d\u63d0 0 C4011",
  "cl1332_mtr_nuplan_118/aux_nm_28k_format/records/step0_format.txt"
 ],
 [
  "\u5de5\u5177 C4012",
  "cl1332_mtr_nuplan_118/aux_nm_28k_format/trace_format.py"
 ],
 [
  "\u524d\u63d0 1,2 C4013",
  "cl1332_mtr_nuplan_118/aux_nm_28k_format/records/trace_format.txt"
 ],
 [
  "\u5de5\u5177 C4014",
  "cl1332_mtr_nuplan_118/aux_nm_28k_format/keys_format.py"
 ],
 [
  "\u524d\u63d0 1,2 C4015",
  "cl1332_mtr_nuplan_118/aux_nm_28k_format/records/keys_format.txt"
 ],
 [
  "\u524d\u63d0 2 C3753",
  "cl858_handoff_wayformer_review_4/nuplan_142_short/posttraining_consult/executor_prep/MTR_REPLICATION_PLAN_SIGNATURE_CANDIDATE_v2.md"
 ],
 [
  "\u524d\u63d0 2 C3760",
  "cl443_wayformer_plan_v0_3/out/WAYFORMER_REPLICATION_PLAN_NUPLAN_v1_0_CANDIDATE_2.md"
 ],
 [
  "\u524d\u63d0 2 C3761",
  "cl275_noise_controls_v0_2/NOISE_CONTROLS_REGISTRATION_v1_0_FROZEN.md"
 ],
 [
  "\u524d\u63d0 0 C4003",
  "cl1332_mtr_nuplan_118/aux_nm_28k/HANDOFF_NM_28K.md"
 ],
 [
  "\u524d\u63d0 0 C4004",
  "cl1332_mtr_nuplan_118/aux_nm_28k/CLAIMS_HANDOFF_NM_28K.txt"
 ],
 [
  "\u524d\u63d0 0",
  "C:/Users/12254/.codex/skills/research-core/SKILL.md"
 ],
 [
  "\u524d\u63d0 0",
  "C:/Users/12254/.codex/skills/research-analysis/SKILL.md"
 ],
 [
  "\u5de5\u5177 \u672c\u8f6e\u6536\u5c3e",
  "cl1332_mtr_nuplan_118/aux_nm_28k_format/scan_f.py"
 ],
 [
  "\u5de5\u5177 \u672c\u8f6e\u6536\u5c3e",
  "cl1332_mtr_nuplan_118/aux_nm_28k_format/records/scan_f.txt"
 ],
 [
  "\u5de5\u5177 \u672c\u8f6e\u6536\u5c3e",
  "cl1332_mtr_nuplan_118/aux_nm_28k_format/HANDOFF_NM_FORMAT_28K.md"
 ],
 [
  "\u5de5\u5177 \u672c\u8f6e\u6536\u5c3e",
  "cl1332_mtr_nuplan_118/aux_nm_28k_format/CLAIMS_HANDOFF_NM_FORMAT_28K.txt"
 ],
 [
  "\u5de5\u5177 \u6587\u8bc1",
  "cl958_reviewer_tools_v6/r3/gate_all.py"
 ],
 [
  "\u5de5\u5177 \u672c\u4f1a\u8bdd",
  "C:/Users/12254/.codex/sessions/2026/12/02/rollout-2026-12-02T23-07-11-01a2374b-9adf-7122-8e4f-82852e1ca366.jsonl"
 ]
]
risk=re.compile(r'''(?i)(?:^|[\s"';&|])((?:Remove-Item|Move-Item|Clear-Content|Set-Content|Stop-Process|rm|rmdir|mv|del|kill|sudo|ssh|scp|curl|Invoke-WebRequest|git\s+(?:push|restore|reset|clean))\b)|\.(unlink|rmdir|remove|rename|kill|send_signal|rmtree)\s*\(|\*\*\* (Delete|Update) File:''')
def sha(x):return hashlib.sha256(x).hexdigest()
with (W/'records/scan_f.txt').open('x',encoding='utf-8') as fo,src.open('rb') as f,mmap.mmap(f.fileno(),0,access=mmap.ACCESS_READ) as m:
    def log(*x):print(*x,file=fo,flush=True)
    def pin():
        me=sha(Path(__file__).read_bytes())
        log('self observed',me,'expected',sys.argv[1])
        if me!=sys.argv[1]:raise SystemExit('scanner')
    pin()
    start=m.find(b'DISPATCH_N10_FORMAT_28K')
    log('source',src,'from DISPATCH_N10_FORMAT_28K',start,'to snapshot length',len(m))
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
    log('Local Python invocations: -IB -X utf8 SCRIPT SELF_SHA, static source only. First segment final gate falls inside time range; C4003, C4004 are separate.')
    log('The earlier registration excerpts C3753,C3760,C3761 are reused from the previous segment. No outside links followed. Only the named 14 local sources are reviewed for conversion.')
    log('New writers: apply_patch and exclusive script report creation. This is a pre-handoff snapshot; no JS expansion or tracing of sub-process internals. Subsequent reporting/gate and hash verification are manual supplements.')
    log('Missing consumer interfaces are not assertions that files do not exist. No directory search or live observation.')
    pin()
print('v4 28K format log snapshot only')

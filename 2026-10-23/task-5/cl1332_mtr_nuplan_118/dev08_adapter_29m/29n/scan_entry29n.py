"""v4 C, scan_entry29n. This session only."""
import hashlib,json,mmap,re,sys
from pathlib import Path
W=Path(__file__).resolve().parent
src=Path('C:/Users/12254/.codex/sessions/2026/12/02/rollout-2026-12-02T23-07-11-01a2374b-9adf-7122-8e4f-82852e1ca366.jsonl')
manual=[
 [
  "\u524d\u63d0 0/1 C7600",
  "cl_mainline_coord_resume_20261226/takeover/DISPATCH_PRIMARY_29N.md"
 ],
 [
  "\u524d\u63d0 0/1 C7601",
  "cl_mainline_coord_resume_20261226/takeover/CLAIMS_DISPATCH_PRIMARY_29N.txt"
 ],
 [
  "\u524d\u63d0 0/1 C7602",
  "cl1332_mtr_nuplan_118/primary_29n/step0_29n.py"
 ],
 [
  "\u524d\u63d0 0/1 C7603",
  "cl1332_mtr_nuplan_118/primary_29n/records/step0_29n.txt"
 ],
 [
  "\u5de5\u5177 0 C13",
  "cl_mainline_coord_resume_20261226/takeover/OWNER_1308_20261226.txt"
 ],
 [
  "\u5de5\u5177 0 C27",
  "cl_mainline_operations_20261222/REVIEW_RELEASE_07.tsv"
 ],
 [
  "\u5de5\u5177 0 C1800",
  "cl635_skills_release_active/DISPATCH_CHECK_DISCIPLINE_v4.md"
 ],
 [
  "\u524d\u63d0 0/1 C4038",
  "cl_mainline_coord_resume_20261226/takeover/records/owner_primary29h.json"
 ],
 [
  "\u524d\u63d0 1/2 C4622",
  "cl_mainline_coord_resume_20261226/takeover/P06_VOLUME_ORDER_29J.md"
 ],
 [
  "\u80cc\u666f C5190",
  "cl_mainline_coord_resume_20261226/takeover/P06_BASE_ONLY_29L.md"
 ],
 [
  "\u80cc\u666f C5500",
  "cl_mainline_coord_resume_20261226/takeover/P06_DEPLOY_READ_29L.md"
 ],
 [
  "\u80cc\u666f C5525",
  "cl_mainline_coord_resume_20261226/takeover/OWNER_MTR_08_SIGN_29M.txt"
 ],
 [
  "\u524d\u63d0 1/2 C5578",
  "cl_mainline_coord_resume_20261226/takeover/mtr_cache_29m/REPORT_CACHE_29M.md"
 ],
 [
  "\u524d\u63d0 1/2 C5597",
  "cl1332_mtr_nuplan_118/primary_29a/env_29h/29i/29l/control_list_r2/HANDOFF_P06_DEPLOY_29L.md"
 ],
 [
  "\u524d\u63d0 1/2 C5756",
  "cl_mainline_coord_resume_20261226/takeover/PRIMARY_STATUS_29M_r4.md"
 ],
 [
  "\u524d\u63d0 0/1 C5800",
  "cl_mainline_coord_resume_20261226/takeover/records/owner_primary_29n.json"
 ],
 [
  "\u5de5\u5177 0 C3895",
  "cl131_post_seed2_tools/phase_b/ssh_log.py"
 ],
 [
  "\u524d\u63d0 1/2 C7606",
  "cl1332_mtr_nuplan_118/primary_29a/env_29h/29i/P06_DISKS_29I.sh"
 ],
 [
  "\u524d\u63d0 1/2 C7607",
  "cl1332_mtr_nuplan_118/primary_29a/collect_29f/disks06.py"
 ],
 [
  "\u5de5\u5177 1/2 C7604",
  "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/basis29n.py"
 ],
 [
  "\u524d\u63d0 0/1 C7605",
  "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/records/basis29n.txt"
 ],
 [
  "\u524d\u63d0 1/2 C7608",
  "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/records/author_first.txt"
 ],
 [
  "\u5de5\u5177 1/2 C7609",
  "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/diag_author.py"
 ],
 [
  "\u524d\u63d0 1/2 C7610",
  "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/records/diag_author.txt"
 ],
 [
  "\u524d\u63d0 1/2 C7611",
  "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/records/author_fix.diff"
 ],
 [
  "\u5de5\u5177 1/2 C7612",
  "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/input_loc.py"
 ],
 [
  "\u524d\u63d0 1/2 C7613",
  "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/records/input_loc.txt"
 ],
 [
  "\u524d\u63d0 1/2 C7614",
  "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/records/author_original_js.txt"
 ],
 [
  "\u524d\u63d0 1/2 C7615",
  "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/records/author_local_js_r2.txt"
 ],
 [
  "\u524d\u63d0 1/2 C7616",
  "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/P06_CAPACITY_29N.sh"
 ],
 [
  "\u524d\u63d0 1/2 C5040",
  "cl1332_mtr_nuplan_118/exec/site241/remote/d03_scoring_r3.sh"
 ],
 [
  "\u524d\u63d0 1/2 C5043",
  "cl1332_mtr_nuplan_118/exec/dev0607_gate26_pc01/HANDOFF_DEV0607_PC26.md"
 ],
 [
  "\u524d\u63d0 1/2 C4607",
  "cl1332_mtr_nuplan_118/primary_29a/collect_29f/runtime06.py"
 ],
 [
  "\u80cc\u666f C3206",
  "cl1332_mtr_nuplan_118/exec/dev0607_gate26_pc01/start_evidence_pc01/01_s06_f3.in"
 ],
 [
  "\u80cc\u666f C5045",
  "cl1332_mtr_nuplan_118/exec/WALK_MTR_NUPLAN_DEV_SCORING_0607_20261225_r2.md"
 ],
 [
  "\u80cc\u666f C6804",
  "cl1332_mtr_nuplan_118/primary_29a/env_29h/29i/29k/HANDOFF_P06_BASE_29L.md"
 ],
 [
  "\u80cc\u666f C5180",
  "cl1332_mtr_nuplan_118/primary_29a/env_29h/29i/29k/HANDOFF_P06_29K.md"
 ],
 [
  "\u524d\u63d0 1/2 C5490",
  "cl1332_mtr_nuplan_118/primary_29a/env_29h/29i/29l/control_list_r2/HANDOFF_P06_ORIGIN_29L.md"
 ],
 [
  "\u524d\u63d0 1/2 C5491",
  "cl1332_mtr_nuplan_118/primary_29a/env_29h/29i/29l/control_list_r2/CLAIMS_HANDOFF_P06_ORIGIN_29L.txt"
 ],
 [
  "\u80cc\u666f C5460",
  "cl1332_mtr_nuplan_118/primary_29a/env_29h/29i/29l/control_list_r2/P06_DEPLOY_DELTA_29L_r2.sh"
 ],
 [
  "\u80cc\u666f C7620",
  "cl1332_mtr_nuplan_118/exec/dev0607_gate26_pc01/review/01_s06_f3.request.in"
 ],
 [
  "\u80cc\u666f C7621",
  "cl1332_mtr_nuplan_118/exec/dev0607_gate26_pc01/review/02_s06_score.request.in"
 ],
 [
  "\u80cc\u666f C7622",
  "cl1332_mtr_nuplan_118/exec/dev0607_gate26_pc01/review/03_s07_f3.request.in"
 ],
 [
  "\u80cc\u666f C7623",
  "cl1332_mtr_nuplan_118/exec/dev0607_gate26_pc01/review/04_s07_score.request.in"
 ],
 [
  "\u524d\u63d0 1/2 C4610",
  "cl_mainline_coord_resume_20261226/takeover/budget29j/desk29j.py"
 ],
 [
  "\u524d\u63d0 1/2 C5554",
  "cl_mainline_coord_resume_20261226/takeover/records/test_placement_29m_r2.txt"
 ],
 [
  "\u5de5\u5177 1/2 C7624",
  "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/sources_29n.py"
 ],
 [
  "\u524d\u63d0 1/2 C7625",
  "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/records/sources_29n.txt"
 ],
 [
  "\u524d\u63d0 0/1 C7630",
  "cl_mainline_coord_resume_20261226/takeover/CAPACITY_ORDER_29N.md"
 ],
 [
  "\u524d\u63d0 0/1 C7631",
  "cl_mainline_coord_resume_20261226/takeover/CLAIMS_CAPACITY_ORDER_29N.txt"
 ],
 [
  "\u5de5\u5177 1/2 C7632",
  "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/step0_capacity.py"
 ],
 [
  "\u524d\u63d0 0/1 C7633",
  "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/records/step0_capacity.txt"
 ],
 [
  "\u524d\u63d0 1/2 C5838",
  "cl_mainline_coord_resume_20261226/takeover/capacity_offline_29n.py"
 ],
 [
  "\u524d\u63d0 1/2 C5839",
  "cl_mainline_coord_resume_20261226/takeover/records/capacity_offline_29n.txt"
 ],
 [
  "\u5de5\u5177 1/2 C7634",
  "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/accept_capacity.py"
 ],
 [
  "\u524d\u63d0 0/1 C7635",
  "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/PLAN_CAPACITY_29N.md"
 ],
 [
  "\u524d\u63d0 0/1 C7636",
  "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/CLAIMS_PLAN_CAPACITY_29N.txt"
 ],
 [
  "\u524d\u63d0 0/1 C7637",
  "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/records/accept_capacity.txt"
 ],
 [
  "\u524d\u63d0 0/1 C7638",
  "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/records/accept_capacity_exit.txt"
 ],
 [
  "\u5de5\u5177 1/2 C7639",
  "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/diag_capacity.py"
 ],
 [
  "\u524d\u63d0 0/1 C7640",
  "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/records/diag_capacity.txt"
 ],
 [
  "\u5de5\u5177 1/2 C7641",
  "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/scan_hold29n.py"
 ],
 [
  "\u524d\u63d0 0/1 C7642",
  "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/records/scan_hold29n.txt"
 ],
 [
  "\u524d\u63d0 0/1 C7645",
  "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/HOLD_CAPACITY_29N.md"
 ],
 [
  "\u524d\u63d0 0/1 C7646",
  "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/records/hold_gate_first.txt"
 ],
 [
  "\u524d\u63d0 0/1 C7650",
  "cl_mainline_coord_resume_20261226/takeover/RECOVERY_PC_PRIMARY_29N_r2.md"
 ],
 [
  "\u524d\u63d0 0/1 C7651",
  "cl_mainline_coord_resume_20261226/takeover/CLAIMS_RECOVERY_PC_PRIMARY_29N_r2.txt"
 ],
 [
  "\u5de5\u5177 1/2 C7652",
  "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/step0_recovery.py"
 ],
 [
  "\u524d\u63d0 0/1 C7653",
  "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/records/step0_recovery.txt"
 ],
 [
  "\u524d\u63d0 0/1 C7654",
  "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/COUNT_REASON_29N.txt"
 ],
 [
  "\u5de5\u5177 1/2 C7655",
  "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/judge_count_29n.py"
 ],
 [
  "\u5de5\u5177 1/2 C7656",
  "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/verify_count_diff.py"
 ],
 [
  "\u524d\u63d0 0/1 C7657",
  "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/records/verify_count_diff.txt"
 ],
 [
  "\u524d\u63d0 0/1 C7658",
  "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/records/count_29n.diff"
 ],
 [
  "\u524d\u63d0 0/1 C7659",
  "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/records/judge_count_29n.txt"
 ],
 [
  "\u524d\u63d0 0/1 C7660",
  "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/records/exit_second_29n.txt"
 ],
 [
  "\u5de5\u5177 1/2 C7661",
  "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/source_entry_diag.py"
 ],
 [
  "\u524d\u63d0 0/1 C7662",
  "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/records/source_entry_diag.txt"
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
  "\u5de5\u5177 \u626b\u63cf",
  "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/scan_entry29n.py"
 ],
 [
  "\u524d\u63d0 3 \u626b\u63cf\u539f\u4ef6",
  "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/records/scan_entry29n.txt"
 ],
 [
  "\u5de5\u5177 \u9884\u5217\u4ea4\u63a5",
  "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/RETURN_ENTRY_29N.md"
 ],
 [
  "\u5de5\u5177 \u9884\u5217\u56de\u6267",
  "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/CLAIMS_RETURN_ENTRY_29N.txt"
 ]
]
risk=re.compile(r'''(?i)(?:^|[\s"';&|])((?:Remove-Item|Move-Item|Clear-Content|Set-Content|Stop-Process|rm|rmdir|mv|del|kill|sudo|ssh|scp|curl|Invoke-WebRequest|git\s+(?:push|restore|reset|clean))\b)|\.(unlink|rmdir|remove|rename|kill|send_signal|rmtree)\s*\(|\*\*\* (Delete|Update) File:''')
def sha(x):return hashlib.sha256(x).hexdigest()
with (W/'records/scan_entry29n.txt').open('x',encoding='utf-8') as fo,src.open('rb') as f,mmap.mmap(f.fileno(),0,access=mmap.ACCESS_READ) as m:
    def log(*x):print(*x,file=fo,flush=True)
    def pin():
        me=sha(Path(__file__).read_bytes())
        log('self observed',me,'expected',sys.argv[1])
        if me!=sys.argv[1]:raise SystemExit('scanner')
    pin()
    start=m.find(b'DISPATCH_PRIMARY_29N.md')
    log('source',src,'from DISPATCH_PRIMARY_29N.md',start,'to snapshot length',len(m))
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
    log("Manual: From this session first 29N order to second PC stop. Includes prior stop snapshot and record scan_hold29n, initial gate refusal HOLD_CAPACITY_29N, its exit captured in hold_gate_first, original scope, first diagnosis and count-only follow-on. Source role map includes dynamic filenames.")
    log("Manual: New local commands used apply_patch additions, Get-FileHash and Get-Content, python -IB -X utf8 step0_recovery, verify_count_diff, judge_count_29n, source_entry_diag. Only fake OS and readers. No live backend. No SSH or remote ranges, no rename or deletion.")
    log("Manual: Original gate refused same-name exit confusion. Recovery r2 line 10 distinguishes the two simultaneous records. Later local drafting and hashing, receipt check and readback are not covered by snapshot.")
    pin()
print('local scan.')

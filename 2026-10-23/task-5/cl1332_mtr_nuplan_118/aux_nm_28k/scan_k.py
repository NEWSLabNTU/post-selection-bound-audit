"""v4 C, 28K handoff including step zero correction. Read only this NM Codex session, never any task files."""
import hashlib,json,mmap,re,sys
from pathlib import Path
W=Path(__file__).resolve().parent
src=Path('C:/Users/12254/.codex/sessions/2026/12/02/rollout-2026-12-02T23-07-11-01a2374b-9adf-7122-8e4f-82852e1ca366.jsonl')
manual=[
 [
  "\u524d\u63d0 0 C3700",
  "cl_mainline_coord_resume_20261226/takeover/DISPATCH_TO_EXECUTION_28K.md"
 ],
 [
  "\u524d\u63d0 0 C3701",
  "cl_mainline_coord_resume_20261226/takeover/CLAIMS_DISPATCH_TO_EXECUTION_28K.txt"
 ],
 [
  "\u524d\u63d0 1,3 C3710",
  "cl1332_mtr_nuplan_118/aux_nm_28j/HANDOFF_NM_28J.md"
 ],
 [
  "\u524d\u63d0 1,3 C3711",
  "cl1332_mtr_nuplan_118/aux_nm_28j/CLAIMS_HANDOFF_NM_28J.txt"
 ],
 [
  "\u524d\u63d0 1,2 C3712",
  "cl1332_mtr_nuplan_118/aux_nm_28j_parent/HANDOFF_NM10_PARENT_28J.md"
 ],
 [
  "\u524d\u63d0 1,2 C3713",
  "cl1332_mtr_nuplan_118/aux_nm_28j_parent/CLAIMS_HANDOFF_NM10_PARENT_28J.txt"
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
  "\u524d\u63d0 0 C3600",
  "cl_mainline_coord_resume_20261226/takeover/records/owner_and_status_28k.json"
 ],
 [
  "\u80cc\u666f C3530",
  "cl_mainline_coord_resume_20261226/takeover/AUX_40_DEPENDENCIES_28J.html"
 ],
 [
  "\u80cc\u666f C3532",
  "cl_mainline_coord_resume_20261226/takeover/records/check_receipts_28j.txt"
 ],
 [
  "\u524d\u63d0 1,3 C3720",
  "cl_mainline_coord_resume_20261226/takeover/AUX_BOARD_20261228_r11.html"
 ],
 [
  "\u80cc\u666f C3721",
  "cl_mainline_coord_resume_20261226/takeover/ORDER_AUX_NUPLAN_DEV_INDEX_20261228.md"
 ],
 [
  "\u80cc\u666f C3722",
  "cl_mainline_coord_resume_20261226/takeover/CLAIMS_ORDER_AUX_NUPLAN_DEV_INDEX_20261228.txt"
 ],
 [
  "\u524d\u63d0 1,2 C3723",
  "cl_mainline_coord_resume_20261226/takeover/RECEIPT_NUPLAN_DEV_PC_AND_START_EVIDENCE_20261226_r2.md"
 ],
 [
  "\u524d\u63d0 1,2 C3724",
  "cl_mainline_coord_resume_20261226/takeover/CLAIMS_RECEIPT_NUPLAN_DEV_PC_AND_START_EVIDENCE_20261226_r2.txt"
 ],
 [
  "\u80cc\u666f C3725",
  "cl_mainline_mtr_nuplan_dev_20261226/GATE_WALK_EVIDENCE_R2_MTR_NUPLAN_DEV_20261226.md"
 ],
 [
  "\u80cc\u666f C3726",
  "cl_mainline_mtr_nuplan_dev_20261226/CLAIMS_GATE_WALK_EVIDENCE_R2_MTR_NUPLAN_DEV_20261226.txt"
 ],
 [
  "\u524d\u63d0 3 C3727",
  "cl1332_mtr_nuplan_118/DISPATCH_MTR_NUPLAN_118_20261222.md"
 ],
 [
  "\u524d\u63d0 3 C3728",
  "cl1332_mtr_nuplan_118/exec/CLAIMS_REPORT_MTR_NUPLAN07_LEDGERS_118_20261224_r2.txt"
 ],
 [
  "\u524d\u63d0 3 C3729",
  "cl1346_mtr_nuplan08_release_20261225/RELEASE_MTR_NUPLAN08_PRODUCTION_20261225.md"
 ],
 [
  "\u524d\u63d0 3 C3730",
  "cl1332_mtr_nuplan_118/exec/CLAIMS_REPORT_MTR_NUPLAN08_LEDGERS_118_20261226_r2.txt"
 ],
 [
  "\u524d\u63d0 1,2 C3731",
  "cl829_mtr_formal_training_entry/exec/eval_4090_production_20261212/DELIVERY_CL1017_27_31_S06_PACKAGES_AND_CHAINS_20261212_r2.md"
 ],
 [
  "\u524d\u63d0 3 C3732",
  "cl_mainline_coord_resume_20261226/takeover/RECEIPT_AUX_28J_r2.md"
 ],
 [
  "\u80cc\u666f C3733",
  "cl_mainline_coord_resume_20261226/takeover/records/source_links_28j.json"
 ],
 [
  "\u524d\u63d0 1,2 C3734",
  "cl_mainline_coord_resume_20261226/takeover/PREP_DEV0607_LAST_MILE_PC_20261228.md"
 ],
 [
  "\u524d\u63d0 1,2 C3735",
  "cl_mainline_coord_resume_20261226/takeover/CLAIMS_PREP_DEV0607_LAST_MILE_PC_20261228.txt"
 ],
 [
  "\u80cc\u666f C3736",
  "cl1332_mtr_nuplan_118/exec/REPORT_MTR_NUPLAN_DEV_PREP_20261225.md"
 ],
 [
  "\u80cc\u666f C3737",
  "cl829_mtr_formal_training_entry/exec/mtr_scoring_20261212/ACCEPTANCE_PLAN_SCORING.md"
 ],
 [
  "\u524d\u63d0 1,2 C3740",
  "cl1332_mtr_nuplan_118/exec/WALK_MTR_NUPLAN_DEV_SCORING_0607_20261225_r2.md"
 ],
 [
  "\u80cc\u666f C3741",
  "cl1332_mtr_nuplan_118/exec/EVIDENCE_MTR_NUPLAN_DEV_SCORING_0607_20261225_r2.md"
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
  "\u80cc\u666f C3745",
  "cl1332_mtr_nuplan_118/exec/scoring_prelaunch/r3/bundle_s06/candidate_01/preconditions.py"
 ],
 [
  "\u80cc\u666f C3746",
  "cl1332_mtr_nuplan_118/exec/scoring_prelaunch/r3/bundle_s06/candidate_01/mtr_binding.py"
 ],
 [
  "\u524d\u63d0 1,2 C3747",
  "cl1332_mtr_nuplan_118/exec/scoring_prelaunch/r3/bundle_s06/candidate_01/wfledger/scoring.py"
 ],
 [
  "\u524d\u63d0 1,2 C3748",
  "cl1332_mtr_nuplan_118/exec/dev0607_gate26_pc01/HANDOFF_DEV0607_PC26.md"
 ],
 [
  "\u524d\u63d0 1,2 C3749",
  "cl1332_mtr_nuplan_118/exec/dev0607_gate26_pc01/CLAIMS_HANDOFF_DEV0607_PC26.txt"
 ],
 [
  "\u524d\u63d0 1,2 C3750",
  "cl1332_mtr_nuplan_118/exec/APPLY_MTR_NUPLAN_DEV_SCORING_0607_20261225.md"
 ],
 [
  "\u524d\u63d0 1,2 C3751",
  "cl1332_mtr_nuplan_118/exec/CLAIMS_APPLY_MTR_NUPLAN_DEV_SCORING_0607_20261225.txt"
 ],
 [
  "\u524d\u63d0 1,2 C3753",
  "cl858_handoff_wayformer_review_4/nuplan_142_short/posttraining_consult/executor_prep/MTR_REPLICATION_PLAN_SIGNATURE_CANDIDATE_v2.md"
 ],
 [
  "\u524d\u63d0 1,2 C3754",
  "cl1332_mtr_nuplan_118/aux_nm_28j/records/route_j.txt"
 ],
 [
  "\u524d\u63d0 2,4 C3755",
  "cl1332_mtr_nuplan_118/aux_28i/nm10_i.py"
 ],
 [
  "\u524d\u63d0 2,4 C3756",
  "cl1332_mtr_nuplan_118/aux_nm_28j_parent/nm10_parent.py"
 ],
 [
  "\u80cc\u666f C3757",
  "cl783_mtr_design_r10/DESIGN_MTR_THIRD_MODEL_20261130_r10_r7.md"
 ],
 [
  "\u80cc\u666f C3758",
  "cl783_mtr_design_r10/SIGNATURE_2026-11-30_0228_MTR_DESIGN_R10_r7.md"
 ],
 [
  "\u524d\u63d0 1,2 C3759",
  "cl858_handoff_wayformer_review_4/nuplan_142_short/posttraining_consult/signatures_v2/SIGNATURE_A_NUPLAN.md"
 ],
 [
  "\u524d\u63d0 1,2 C3760",
  "cl443_wayformer_plan_v0_3/out/WAYFORMER_REPLICATION_PLAN_NUPLAN_v1_0_CANDIDATE_2.md"
 ],
 [
  "\u524d\u63d0 1,2 C3761",
  "cl275_noise_controls_v0_2/NOISE_CONTROLS_REGISTRATION_v1_0_FROZEN.md"
 ],
 [
  "\u524d\u63d0 1,2 C3762",
  "cl337_noise_addendum03/NOISE_CONTROLS_REGISTRATION_ADDENDUM_03_FROZEN.md"
 ],
 [
  "\u524d\u63d0 2,4 C3763",
  "cl829_mtr_formal_training_entry/exec/mtr_noise_20261212/pkg/noise_rows.py"
 ],
 [
  "\u524d\u63d0 2,4 C3764",
  "cl829_mtr_formal_training_entry/exec/mtr_noise_20261212/pkg/ledger_4090_r3.py"
 ],
 [
  "\u524d\u63d0 2,4 C3765",
  "cl1332_mtr_nuplan_118/exec/scoring_prelaunch/r3/bundle_s06/candidate_01/wfledger/ledger.py"
 ],
 [
  "\u80cc\u666f C3766",
  "cl1332_mtr_nuplan_118/exec/dev0607_gate26_pc01/prepare.py"
 ],
 [
  "\u80cc\u666f C3767",
  "cl_mainline_coord_resume_20261226/takeover/FOUR_DECISIONS_28I_r3.md"
 ],
 [
  "\u524d\u63d0 2,4 C3768",
  "cl1332_mtr_nuplan_118/exec/scoring_prelaunch/r3/bundle_s06/candidate_01/wfledger/history.py"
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
  "\u80cc\u666f C3604",
  "cl_mainline_coord_resume_20261226/takeover/records/issue_28k.json"
 ],
 [
  "\u80cc\u666f C3620",
  "cl_mainline_coord_resume_20261226/takeover/records/aux_nm28.json"
 ],
 [
  "\u80cc\u666f C3680",
  "cl_mainline_coord_resume_20261226/takeover/records/checkpoint_28k.json"
 ],
 [
  "\u80cc\u666f C3681",
  "cl_mainline_coord_resume_20261226/takeover/records/later_dispatch_28k.json"
 ],
 [
  "\u5de5\u5177 C3800",
  "cl1332_mtr_nuplan_118/aux_nm_28k/step0_k.py"
 ],
 [
  "\u524d\u63d0 0 C3801",
  "cl1332_mtr_nuplan_118/aux_nm_28k/records/step0_k.txt"
 ],
 [
  "\u5de5\u5177 C3802",
  "cl1332_mtr_nuplan_118/aux_nm_28k/format_k.py"
 ],
 [
  "\u524d\u63d0 0 C3803",
  "cl1332_mtr_nuplan_118/aux_nm_28k/records/format_k.txt"
 ],
 [
  "\u5de5\u5177 C3804",
  "cl1332_mtr_nuplan_118/aux_nm_28k/step0_k_r2.py"
 ],
 [
  "\u524d\u63d0 0 C3805",
  "cl1332_mtr_nuplan_118/aux_nm_28k/records/step0_k_r2.txt"
 ],
 [
  "\u5de5\u5177 C3806",
  "cl1332_mtr_nuplan_118/aux_nm_28k/owner_k.py"
 ],
 [
  "\u524d\u63d0 0 C3807",
  "cl1332_mtr_nuplan_118/aux_nm_28k/records/owner_k.txt"
 ],
 [
  "\u5de5\u5177 C3808",
  "cl1332_mtr_nuplan_118/aux_nm_28k/authority_k.py"
 ],
 [
  "\u524d\u63d0 1,3 C3809",
  "cl1332_mtr_nuplan_118/aux_nm_28k/records/authority_k.txt"
 ],
 [
  "\u5de5\u5177 C3810",
  "cl1332_mtr_nuplan_118/aux_nm_28k/scoring_origin_k.py"
 ],
 [
  "\u524d\u63d0 1,2 C3811",
  "cl1332_mtr_nuplan_118/aux_nm_28k/records/scoring_origin_k.txt"
 ],
 [
  "\u5de5\u5177 C3812",
  "cl1332_mtr_nuplan_118/aux_nm_28k/program_k.py"
 ],
 [
  "\u524d\u63d0 1,2 C3813",
  "cl1332_mtr_nuplan_118/aux_nm_28k/records/program_k.txt"
 ],
 [
  "\u5de5\u5177 C3814",
  "cl1332_mtr_nuplan_118/aux_nm_28k/roles_k.py"
 ],
 [
  "\u524d\u63d0 1,2 C3815",
  "cl1332_mtr_nuplan_118/aux_nm_28k/records/roles_k.txt"
 ],
 [
  "\u5de5\u5177 C3816",
  "cl1332_mtr_nuplan_118/aux_nm_28k/allocation_k.py"
 ],
 [
  "\u524d\u63d0 1,2 C3817",
  "cl1332_mtr_nuplan_118/aux_nm_28k/records/allocation_k.txt"
 ],
 [
  "\u5de5\u5177 C3818",
  "cl1332_mtr_nuplan_118/aux_nm_28k/count_k.py"
 ],
 [
  "\u524d\u63d0 1,2 C3819",
  "cl1332_mtr_nuplan_118/aux_nm_28k/records/count_k.txt"
 ],
 [
  "\u5de5\u5177 C3820",
  "cl1332_mtr_nuplan_118/aux_nm_28k/kernel_k.py"
 ],
 [
  "\u524d\u63d0 2,4 C3821",
  "cl1332_mtr_nuplan_118/aux_nm_28k/records/kernel_k.txt"
 ],
 [
  "\u5de5\u5177 C3822",
  "cl1332_mtr_nuplan_118/aux_nm_28k/action_k.py"
 ],
 [
  "\u524d\u63d0 2,4 C3823",
  "cl1332_mtr_nuplan_118/aux_nm_28k/records/action_k.txt"
 ],
 [
  "\u5de5\u5177 C3824",
  "cl1332_mtr_nuplan_118/aux_nm_28k/supp_k.py"
 ],
 [
  "\u524d\u63d0 0 C3825",
  "cl1332_mtr_nuplan_118/aux_nm_28k/records/supp_k.txt"
 ],
 [
  "\u5de5\u5177 C3826",
  "cl1332_mtr_nuplan_118/aux_nm_28k/scope_supp_k.py"
 ],
 [
  "\u524d\u63d0 0 C3827",
  "cl1332_mtr_nuplan_118/aux_nm_28k/records/scope_supp_k.txt"
 ],
 [
  "\u524d\u63d0 0 C3828",
  "cl1332_mtr_nuplan_118/aux_nm_28k/step0_k_r2.diff"
 ],
 [
  "\u524d\u63d0 2,4 C3780",
  "cl1332_mtr_nuplan_118/aux_nm_28k/noise06_window.py"
 ],
 [
  "\u524d\u63d0 2,4 C3781",
  "cl1332_mtr_nuplan_118/aux_nm_28k/accept_k.py"
 ],
 [
  "\u524d\u63d0 2,4 C3782",
  "cl1332_mtr_nuplan_118/aux_nm_28k/PLAN_NM06_28K.md"
 ],
 [
  "\u524d\u63d0 2,4 C3783",
  "cl1332_mtr_nuplan_118/aux_nm_28k/CLAIMS_PLAN_NM06_28K.txt"
 ],
 [
  "\u524d\u63d0 2,4 C3784",
  "cl1332_mtr_nuplan_118/aux_nm_28k/records/accept_k.txt"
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
  "\u80cc\u666f \u5355\u540d\u67e5\u8be2\u65e0\u6b64\u4ef6\uff0c\u672a\u6253\u5f00 C3815:45",
  "cl1332_mtr_nuplan_118/exec/scoring_prelaunch/r3/bundle_s06/candidate_01/cl131/common.py"
 ],
 [
  "\u5de5\u5177 \u672c\u8f6e\u6536\u5c3e",
  "cl1332_mtr_nuplan_118/aux_nm_28k/scan_k.py"
 ],
 [
  "\u5de5\u5177 \u672c\u8f6e\u6536\u5c3e",
  "cl1332_mtr_nuplan_118/aux_nm_28k/records/scan_k.txt"
 ],
 [
  "\u5de5\u5177 \u672c\u8f6e\u6536\u5c3e",
  "cl1332_mtr_nuplan_118/aux_nm_28k/HANDOFF_NM_28K.md"
 ],
 [
  "\u5de5\u5177 \u672c\u8f6e\u6536\u5c3e",
  "cl1332_mtr_nuplan_118/aux_nm_28k/CLAIMS_HANDOFF_NM_28K.txt"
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
with (W/'records/scan_k.txt').open('x',encoding='utf-8') as fo,src.open('rb') as f,mmap.mmap(f.fileno(),0,access=mmap.ACCESS_READ) as m:
    def log(*x):print(*x,file=fo,flush=True)
    def pin():
        me=sha(Path(__file__).read_bytes())
        log('self observed',me,'expected',sys.argv[1])
        if me!=sys.argv[1]:raise SystemExit('scanner')
    pin()
    start=m.find(b'DISPATCH_TO_EXECUTION_28K')
    log('source',src,'from DISPATCH_TO_EXECUTION_28K',start,'to snapshot length',len(m))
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
    log('Local Python invocations: -IB -X utf8 SCRIPT SELF_SHA (accept_k.py adds filled plan SHA and its receipt SHA).')
    log('Writers: apply_patch on new W files. Gate: python -B gate_all.py PLAN_NM06_28K.md --t5 ROOT --expect-sha 7eec13fa69f24ea0a86812f618e91dac6cbb230f229a9206c3dcbc411ffaec3c.')
    log('Scope: pre-handoff snapshot. Does not expand JS runtime or inspect subprocess internals. Path roles above supplement wrappers. Only file viewers and gate closure follow.')
    log('Preflight filename fault described by C3801, C3803 and C3828. Exact location probe C3815:45 only, not a directory search or proof of a deployed file.')
    pin()
print('v4 28K log snapshot only')

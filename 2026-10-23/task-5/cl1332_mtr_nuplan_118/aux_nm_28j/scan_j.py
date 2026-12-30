"""v4 C, 28J handoff including first stop. Read only this NM Codex session, never any task files."""
import hashlib,json,mmap,re,sys
from pathlib import Path
W=Path(__file__).resolve().parent
src=Path('C:/Users/12254/.codex/sessions/2026/12/02/rollout-2026-12-02T23-07-11-01a2374b-9adf-7122-8e4f-82852e1ca366.jsonl')
manual=[
 [
  "\u524d\u63d0 0 C3300",
  "cl_mainline_coord_resume_20261226/takeover/DISPATCH_PARALLEL_28J.md"
 ],
 [
  "\u524d\u63d0 0 C3301",
  "cl_mainline_coord_resume_20261226/takeover/CLAIMS_DISPATCH_PARALLEL_28J.txt"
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
  "\u524d\u63d0 0 C3302",
  "cl_mainline_coord_resume_20261226/takeover/records/owner_and_pre_28j.json"
 ],
 [
  "\u524d\u63d0 0 C3303",
  "cl_mainline_coord_resume_20261226/takeover/RECEIPT_AUX_28I.md"
 ],
 [
  "\u524d\u63d0 0 C3304",
  "cl_mainline_coord_resume_20261226/takeover/CLAIMS_RECEIPT_AUX_28I.txt"
 ],
 [
  "\u80cc\u666f 0 C3305",
  "cl_mainline_coord_resume_20261226/takeover/FOUR_DECISIONS_28I_r3.md"
 ],
 [
  "\u80cc\u666f 0 C3306",
  "cl_mainline_coord_resume_20261226/takeover/CLAIMS_FOUR_DECISIONS_28I_r3.txt"
 ],
 [
  "\u524d\u63d0 0,1,2,3 C3307",
  "cl1332_mtr_nuplan_118/aux_28i/HANDOFF_NM_28I.md"
 ],
 [
  "\u524d\u63d0 0 C3308",
  "cl1332_mtr_nuplan_118/aux_28i/CLAIMS_HANDOFF_NM_28I.txt"
 ],
 [
  "\u524d\u63d0 0 C3401",
  "cl1332_mtr_nuplan_118/aux_nm_28j/records/step0_j.txt"
 ],
 [
  "\u524d\u63d0 3 C3410",
  "cl829_mtr_formal_training_entry/exec/mtr_noise_20261212/ACCEPTANCE_PLAN_NOISE.md"
 ],
 [
  "\u524d\u63d0 3 C3411",
  "cl829_mtr_formal_training_entry/exec/mtr_noise_20261212/pkg/ledger_4090_r3.py"
 ],
 [
  "\u524d\u63d0 3 C3412",
  "cl829_mtr_formal_training_entry/exec/mtr_noise_20261212/pkg/noise_rows.py"
 ],
 [
  "\u524d\u63d0 3 C3413",
  "cl829_mtr_formal_training_entry/exec/eval_4090_production_20261212/chain_r2/tools/chain118.py"
 ],
 [
  "\u524d\u63d0 3 C3414",
  "cl829_mtr_formal_training_entry/exec/eval_4090_production_20261212/chain_r2/tools/readback_ledger.py"
 ],
 [
  "\u524d\u63d0 3 C3415",
  "cl829_mtr_formal_training_entry/exec/eval_4090_production_20261212/chain_r2/tools/judge_noise_prod.py"
 ],
 [
  "\u524d\u63d0 3 C3416",
  "cl829_mtr_formal_training_entry/exec/eval_4090_production_20261212/chain_r2/tools/compare_ledgers.py"
 ],
 [
  "\u524d\u63d0 3 C3417",
  "cl1332_mtr_nuplan_118/aux_28i/nm10_i.py"
 ],
 [
  "\u524d\u63d0 3 C3418",
  "cl1332_mtr_nuplan_118/aux_nm_28j/records/route_j.txt"
 ],
 [
  "\u524d\u63d0 3 C3419",
  "cl1332_mtr_nuplan_118/aux_nm_28j/records/parents_j.txt"
 ],
 [
  "\u524d\u63d0 4 C3420",
  "cl1332_mtr_nuplan_118/aux_nm_28j/nm10_j.py"
 ],
 [
  "\u524d\u63d0 4 C3421",
  "cl1332_mtr_nuplan_118/aux_nm_28j/accept_j.py"
 ],
 [
  "\u524d\u63d0 4 C3450",
  "cl1332_mtr_nuplan_118/aux_nm_28j/PLAN_NM10_28J.md"
 ],
 [
  "\u524d\u63d0 4 C3451",
  "cl1332_mtr_nuplan_118/aux_nm_28j/CLAIMS_PLAN_NM10_28J.txt"
 ],
 [
  "\u524d\u63d0 4 C3452",
  "cl1332_mtr_nuplan_118/aux_nm_28j/records/accept_j.txt"
 ],
 [
  "\u524d\u63d0 5 C3453",
  "cl1332_mtr_nuplan_118/aux_nm_28j/bindings_j_r2.diff"
 ],
 [
  "\u524d\u63d0 1,2 C3454",
  "cl1332_mtr_nuplan_118/exec/CLAIMS_REPORT_MTR_NUPLAN07_LEDGERS_118_20261224_r2.txt"
 ],
 [
  "\u524d\u63d0 1,2 C3455",
  "cl1332_mtr_nuplan_118/exec/CLAIMS_REPORT_MTR_NUPLAN08_LEDGERS_118_20261226_r2.txt"
 ],
 [
  "\u524d\u63d0 1,2 C3456",
  "cl1332_mtr_nuplan_118/DISPATCH_MTR_NUPLAN_118_20261222.md"
 ],
 [
  "\u524d\u63d0 1,2 C3457",
  "cl1332_mtr_nuplan_118/exec/s07_r1/start/START_PROD_S07.sh"
 ],
 [
  "\u524d\u63d0 1,2 C3458",
  "cl829_mtr_formal_training_entry/exec/cl1330_nuplan_pc_20261222/resource07/ledger_4090_s07_pc.py"
 ],
 [
  "\u524d\u63d0 1,2 C3459",
  "cl1346_mtr_nuplan08_release_20261225/RELEASE_MTR_NUPLAN08_PRODUCTION_20261225.md"
 ],
 [
  "\u524d\u63d0 1,2 C3460",
  "cl1332_mtr_nuplan_118/exec/PAGE_MTR_NUPLAN08_PRODUCTION_INPUTS_20261225.md"
 ],
 [
  "\u524d\u63d0 1,2 C3461",
  "cl1332_mtr_nuplan_118/exec/s08_release/chain_prod_s08.sh"
 ],
 [
  "\u524d\u63d0 1,2 C3462",
  "cl1332_mtr_nuplan_118/exec/s08_seed/tools/ledger_4090_s08_pc.py"
 ],
 [
  "\u524d\u63d0 1,2 C3463",
  "cl1332_mtr_nuplan_118/exec/s08_seed/jobs/prod_formal_s08.json"
 ],
 [
  "\u524d\u63d0 1,2 C3464",
  "cl1332_mtr_nuplan_118/exec/s08_seed/jobs/prod_certificate_s08.json"
 ],
 [
  "\u524d\u63d0 2 C3465",
  "cl829_mtr_formal_training_entry/exec/mtr_dev_input_20261212/DELIVERY_CL1017_20_DEV_INPUT_20261212.md"
 ],
 [
  "\u524d\u63d0 2 C3466",
  "cl829_mtr_formal_training_entry/exec/mtr_dev_input_20261212/tools/check_all.py"
 ],
 [
  "\u524d\u63d0 2,3 C3467",
  "cl829_mtr_formal_training_entry/exec/eval_4090_production_20261212/DELIVERY_CL1017_27_31_S06_PACKAGES_AND_CHAINS_20261212_r2.md"
 ],
 [
  "\u524d\u63d0 2,3 C3468",
  "cl829_mtr_formal_training_entry/exec/eval_4090_production_20261212/chain_r2/QUEUE_S06.json"
 ],
 [
  "\u524d\u63d0 2,3 C3469",
  "cl829_mtr_formal_training_entry/exec/eval_4090_production_20261212/chain_r2/jobs/prod_noise_n2_zero_s06_gpu1.json"
 ],
 [
  "\u524d\u63d0 2,3 C3470",
  "cl829_mtr_formal_training_entry/exec/eval_4090_production_20261212/chain_r2/jobs/prod_noise_n1_zero_s06_gpu1.json"
 ],
 [
  "\u524d\u63d0 2,3 C3471",
  "cl829_mtr_formal_training_entry/exec/eval_4090_production_20261212/chain_r2/jobs/prod_noise_n2_01m_s06_gpu1.json"
 ],
 [
  "\u524d\u63d0 2,3 C3472",
  "cl829_mtr_formal_training_entry/exec/eval_4090_production_20261212/chain_r2/jobs/prod_noise_n1_01m_s06_gpu1.json"
 ],
 [
  "\u524d\u63d0 2,3 C3473",
  "cl829_mtr_formal_training_entry/exec/eval_4090_production_20261212/chain_r2/jobs/prod_noise_n1b_01m_s06_gpu1.json"
 ],
 [
  "\u524d\u63d0 2,3 C3474",
  "cl829_mtr_formal_training_entry/exec/eval_4090_production_20261212/chain_r2/jobs/prod_noise_n2_001m_s06_gpu1.json"
 ],
 [
  "\u524d\u63d0 2 C3475",
  "cl1332_mtr_nuplan_118/range_a04_28d/HANDOFF_NM_A04_28D.md"
 ],
 [
  "\u524d\u63d0 2 C3476",
  "cl1332_mtr_nuplan_118/range_a04_28h/HANDOFF_NM_A04_28H.md"
 ],
 [
  "\u524d\u63d0 3 C3477",
  "cl829_mtr_formal_training_entry/exec/mtr_noise_20261212/pkg/judge_noise.py"
 ],
 [
  "\u524d\u63d0 3 C3478",
  "cl829_mtr_formal_training_entry/exec/mtr_noise_20261212/tools/make_noise_jobs.py"
 ],
 [
  "\u5de5\u5177 C3480",
  "cl1332_mtr_nuplan_118/aux_nm_28j/step0_j.py"
 ],
 [
  "\u5de5\u5177 C3482",
  "cl1332_mtr_nuplan_118/aux_nm_28j/edges_j.py"
 ],
 [
  "\u524d\u63d0 1,2 C3483",
  "cl1332_mtr_nuplan_118/aux_nm_28j/records/edges_j.txt"
 ],
 [
  "\u5de5\u5177 C3484",
  "cl1332_mtr_nuplan_118/aux_nm_28j/trace_j.py"
 ],
 [
  "\u524d\u63d0 1,2 C3485",
  "cl1332_mtr_nuplan_118/aux_nm_28j/records/trace_j.txt"
 ],
 [
  "\u5de5\u5177 C3486",
  "cl1332_mtr_nuplan_118/aux_nm_28j/producer_j.py"
 ],
 [
  "\u524d\u63d0 3 C3487",
  "cl1332_mtr_nuplan_118/aux_nm_28j/records/producer_j.txt"
 ],
 [
  "\u5de5\u5177 C3488",
  "cl1332_mtr_nuplan_118/aux_nm_28j/interface_j.py"
 ],
 [
  "\u524d\u63d0 3 C3489",
  "cl1332_mtr_nuplan_118/aux_nm_28j/records/interface_j.txt"
 ],
 [
  "\u5de5\u5177 C3490",
  "cl1332_mtr_nuplan_118/aux_nm_28j/route_j.py"
 ],
 [
  "\u5de5\u5177 C3492",
  "cl1332_mtr_nuplan_118/aux_nm_28j/parents_j.py"
 ],
 [
  "\u5de5\u5177 C3494",
  "cl1332_mtr_nuplan_118/aux_nm_28j/bindings_j.py"
 ],
 [
  "\u524d\u63d0 5 C3495",
  "cl1332_mtr_nuplan_118/aux_nm_28j/records/bindings_j.txt"
 ],
 [
  "\u5de5\u5177 C3496",
  "cl1332_mtr_nuplan_118/aux_nm_28j/inspect_format_j.py"
 ],
 [
  "\u524d\u63d0 5 C3497",
  "cl1332_mtr_nuplan_118/aux_nm_28j/records/inspect_format_j.txt"
 ],
 [
  "\u5de5\u5177 C3498",
  "cl1332_mtr_nuplan_118/aux_nm_28j/bindings_j_r2.py"
 ],
 [
  "\u524d\u63d0 2,5 C3499",
  "cl1332_mtr_nuplan_118/aux_nm_28j/records/bindings_j_r2.txt"
 ],
 [
  "\u5de5\u5177 C3500",
  "cl1332_mtr_nuplan_118/aux_nm_28j/entry08_j.py"
 ],
 [
  "\u524d\u63d0 1 C3501",
  "cl1332_mtr_nuplan_118/aux_nm_28j/records/entry08_j.txt"
 ],
 [
  "\u5de5\u5177 C3502",
  "cl1332_mtr_nuplan_118/aux_nm_28j/diagnose_p5_j.py"
 ],
 [
  "\u524d\u63d0 4 C3503",
  "cl1332_mtr_nuplan_118/aux_nm_28j/records/diagnose_p5_j.txt"
 ],
 [
  "\u524d\u63d0 2,3 C3510",
  "cl829_mtr_formal_training_entry/exec/eval_4090_production_20261212/chain_r2/jobs/prod_noise_n2_zero_s06_gpu0.json"
 ],
 [
  "\u524d\u63d0 2,3 C3511",
  "cl829_mtr_formal_training_entry/exec/eval_4090_production_20261212/chain_r2/jobs/prod_noise_n1_zero_s06_gpu0.json"
 ],
 [
  "\u524d\u63d0 2,3 C3512",
  "cl829_mtr_formal_training_entry/exec/eval_4090_production_20261212/chain_r2/jobs/prod_noise_n2_01m_s06_gpu0.json"
 ],
 [
  "\u524d\u63d0 2,3 C3513",
  "cl829_mtr_formal_training_entry/exec/eval_4090_production_20261212/chain_r2/jobs/prod_noise_n1_01m_s06_gpu0.json"
 ],
 [
  "\u524d\u63d0 2,3 C3514",
  "cl829_mtr_formal_training_entry/exec/eval_4090_production_20261212/chain_r2/jobs/prod_noise_n1b_01m_s06_gpu0.json"
 ],
 [
  "\u524d\u63d0 2,3 C3515",
  "cl829_mtr_formal_training_entry/exec/eval_4090_production_20261212/chain_r2/jobs/prod_noise_n2_001m_s06_gpu0.json"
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
  "\u80cc\u666f",
  "cl1332_mtr_nuplan_118/exec/score_gates/gate_evidence_mtr.py"
 ],
 [
  "\u80cc\u666f",
  "cl829_mtr_formal_training_entry/exec/mtr_noise_20261212/tools/make_deploy_118.py"
 ],
 [
  "\u80cc\u666f",
  "cl829_mtr_formal_training_entry/exec/mtr_noise_20261212/tools/build_r3.py"
 ],
 [
  "\u5de5\u5177 \u672c\u8f6e\u6536\u5c3e",
  "cl1332_mtr_nuplan_118/aux_nm_28j/scan_j.py"
 ],
 [
  "\u5de5\u5177 \u672c\u8f6e\u6536\u5c3e",
  "cl1332_mtr_nuplan_118/aux_nm_28j/records/scan_j.txt"
 ],
 [
  "\u5de5\u5177 \u672c\u8f6e\u6536\u5c3e",
  "cl1332_mtr_nuplan_118/aux_nm_28j/HANDOFF_NM_28J.md"
 ],
 [
  "\u5de5\u5177 \u672c\u8f6e\u6536\u5c3e",
  "cl1332_mtr_nuplan_118/aux_nm_28j/CLAIMS_HANDOFF_NM_28J.txt"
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
with (W/'records/scan_j.txt').open('x',encoding='utf-8') as fo,src.open('rb') as f,mmap.mmap(f.fileno(),0,access=mmap.ACCESS_READ) as m:
    def log(*x):print(*x,file=fo,flush=True)
    def pin():
        me=sha(Path(__file__).read_bytes())
        log('self observed',me,'expected',sys.argv[1])
        if me!=sys.argv[1]:raise SystemExit('scanner')
    pin()
    start=m.find(b'DISPATCH_PARALLEL_28J')
    log('source',src,'from DISPATCH_PARALLEL_28J',start,'to snapshot length',len(m))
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
    log('Local Python invocations: -IB -X utf8 SCRIPT SELF_SHA (accept_j.py adds filled plan SHA and its receipt SHA).')
    log('Writers: apply_patch on new W files. Gate: python -B gate_all.py PLAN_NM10_28J.md --t5 ROOT --expect-sha 74785893dde1f4865c3eb47f12217485bb7c9430abead6b79465c7c8fc5d33eb.')
    log('Scope: pre-handoff snapshot. Does not expand JS runtime or inspect subprocess internals. Path roles above supplement wrappers. Only file viewers and gate closure follow.')
    log('Expected unknowns are unproven handoff and release links, not missing files. Only exact PC basename checks in entry08_j.py and direct historical source directories in edges_j.py. No station query.')
    pin()
print('v4 28J log snapshot only')

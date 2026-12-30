"""v4 C, 28J second snapshot from the prior cutoff. Read only this NM Codex session, never any task files."""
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
  "\u524d\u63d0 2 \u53e3\u5f84 C3307",
  "cl1332_mtr_nuplan_118/aux_28i/HANDOFF_NM_28I.md"
 ],
 [
  "\u524d\u63d0 0 C3401",
  "cl1332_mtr_nuplan_118/aux_nm_28j/records/step0_j.txt"
 ],
 [
  "\u524d\u63d0 2 \u53e3\u5f84 C3410",
  "cl829_mtr_formal_training_entry/exec/mtr_noise_20261212/ACCEPTANCE_PLAN_NOISE.md"
 ],
 [
  "\u524d\u63d0 2 \u53e3\u5f84 C3411",
  "cl829_mtr_formal_training_entry/exec/mtr_noise_20261212/pkg/ledger_4090_r3.py"
 ],
 [
  "\u524d\u63d0 2 \u53e3\u5f84 C3412",
  "cl829_mtr_formal_training_entry/exec/mtr_noise_20261212/pkg/noise_rows.py"
 ],
 [
  "\u524d\u63d0 2 \u53e3\u5f84 C3413",
  "cl829_mtr_formal_training_entry/exec/eval_4090_production_20261212/chain_r2/tools/chain118.py"
 ],
 [
  "\u524d\u63d0 2 \u53e3\u5f84 C3414",
  "cl829_mtr_formal_training_entry/exec/eval_4090_production_20261212/chain_r2/tools/readback_ledger.py"
 ],
 [
  "\u524d\u63d0 2 \u53e3\u5f84 C3415",
  "cl829_mtr_formal_training_entry/exec/eval_4090_production_20261212/chain_r2/tools/judge_noise_prod.py"
 ],
 [
  "\u524d\u63d0 2 \u53e3\u5f84 C3416",
  "cl829_mtr_formal_training_entry/exec/eval_4090_production_20261212/chain_r2/tools/compare_ledgers.py"
 ],
 [
  "\u524d\u63d0 2 \u53e3\u5f84 C3417",
  "cl1332_mtr_nuplan_118/aux_28i/nm10_i.py"
 ],
 [
  "\u524d\u63d0 2 \u53e3\u5f84 C3418",
  "cl1332_mtr_nuplan_118/aux_nm_28j/records/route_j.txt"
 ],
 [
  "\u524d\u63d0 2 \u53e3\u5f84 C3419",
  "cl1332_mtr_nuplan_118/aux_nm_28j/records/parents_j.txt"
 ],
 [
  "\u524d\u63d0 1,2 C3420",
  "cl1332_mtr_nuplan_118/aux_nm_28j/nm10_j.py"
 ],
 [
  "\u524d\u63d0 1,2 C3421",
  "cl1332_mtr_nuplan_118/aux_nm_28j/accept_j.py"
 ],
 [
  "\u524d\u63d0 0 C3600",
  "cl_mainline_coord_resume_20261226/takeover/DISPATCH_N10_READBACK_CLASS_28J.md"
 ],
 [
  "\u524d\u63d0 0 C3601",
  "cl_mainline_coord_resume_20261226/takeover/CLAIMS_DISPATCH_N10_READBACK_CLASS_28J.txt"
 ],
 [
  "\u524d\u63d0 1,2 C3452",
  "cl1332_mtr_nuplan_118/aux_nm_28j/records/accept_j.txt"
 ],
 [
  "\u524d\u63d0 1,2 C3450",
  "cl1332_mtr_nuplan_118/aux_nm_28j/PLAN_NM10_28J.md"
 ],
 [
  "\u524d\u63d0 1,2 C3451",
  "cl1332_mtr_nuplan_118/aux_nm_28j/CLAIMS_PLAN_NM10_28J.txt"
 ],
 [
  "\u524d\u63d0 1,2 C3503",
  "cl1332_mtr_nuplan_118/aux_nm_28j/records/diagnose_p5_j.txt"
 ],
 [
  "\u5de5\u5177 C3602",
  "cl1332_mtr_nuplan_118/aux_nm_28j_parent/step0_parent.py"
 ],
 [
  "\u524d\u63d0 0 C3603",
  "cl1332_mtr_nuplan_118/aux_nm_28j_parent/records/step0_parent.txt"
 ],
 [
  "\u524d\u63d0 1,2 C3604",
  "cl1332_mtr_nuplan_118/aux_nm_28j_parent/parent_change.txt"
 ],
 [
  "\u524d\u63d0 1,2 C3605",
  "cl1332_mtr_nuplan_118/aux_nm_28j_parent/nm10_parent.py"
 ],
 [
  "\u524d\u63d0 1,2 C3606",
  "cl1332_mtr_nuplan_118/aux_nm_28j_parent/accept_parent.py"
 ],
 [
  "\u5de5\u5177 C3607",
  "cl1332_mtr_nuplan_118/aux_nm_28j_parent/diff_parent.py"
 ],
 [
  "\u524d\u63d0 1,2 C3608",
  "cl1332_mtr_nuplan_118/aux_nm_28j_parent/records/diff_parent.txt"
 ],
 [
  "\u524d\u63d0 1,2 C3609",
  "cl1332_mtr_nuplan_118/aux_nm_28j_parent/records/parent.diff"
 ],
 [
  "\u524d\u63d0 3 C3610",
  "cl1332_mtr_nuplan_118/aux_nm_28j/HANDOFF_NM_28J.md"
 ],
 [
  "\u524d\u63d0 3 C3611",
  "cl1332_mtr_nuplan_118/aux_nm_28j/CLAIMS_HANDOFF_NM_28J.txt"
 ],
 [
  "\u524d\u63d0 3 C3612",
  "cl1332_mtr_nuplan_118/aux_nm_28j/records/scan_j.txt"
 ],
 [
  "\u5de5\u5177 C3613",
  "cl1332_mtr_nuplan_118/aux_nm_28j/diagnose_p5_j.py"
 ],
 [
  "\u524d\u63d0 2 C3614",
  "cl1332_mtr_nuplan_118/aux_nm_28j_parent/PLAN_NM10_PARENT_28J.md"
 ],
 [
  "\u524d\u63d0 2 C3615",
  "cl1332_mtr_nuplan_118/aux_nm_28j_parent/CLAIMS_PLAN_NM10_PARENT_28J.txt"
 ],
 [
  "\u524d\u63d0 2 C3616",
  "cl1332_mtr_nuplan_118/aux_nm_28j_parent/records/accept_parent.txt"
 ],
 [
  "\u5de5\u5177 \u6536\u5c3e",
  "cl1332_mtr_nuplan_118/aux_nm_28j_parent/scan_parent.py"
 ],
 [
  "\u5de5\u5177 \u6536\u5c3e",
  "cl1332_mtr_nuplan_118/aux_nm_28j_parent/records/scan_parent.txt"
 ],
 [
  "\u5de5\u5177 \u6536\u5c3e",
  "cl1332_mtr_nuplan_118/aux_nm_28j_parent/HANDOFF_NM10_PARENT_28J.md"
 ],
 [
  "\u5de5\u5177 \u6536\u5c3e",
  "cl1332_mtr_nuplan_118/aux_nm_28j_parent/CLAIMS_HANDOFF_NM10_PARENT_28J.txt"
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
with (W/'records/scan_parent.txt').open('x',encoding='utf-8') as fo,src.open('rb') as f,mmap.mmap(f.fileno(),0,access=mmap.ACCESS_READ) as m:
    def log(*x):print(*x,file=fo,flush=True)
    def pin():
        me=sha(Path(__file__).read_bytes())
        log('self observed',me,'expected',sys.argv[1])
        if me!=sys.argv[1]:raise SystemExit('scanner')
    pin()
    start=150575184
    log('source',src,'from end byte of initial 28J scan, includes old handoff closing',start,'to snapshot length',len(m))
    log('Only response_item tool inputs, byte offsets, timestamps, call ids, SHA256 of input, lexical flags; no prior task or external sources.')
    if not 0<start<len(m):raise SystemExit('anchor')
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
    log('Subsequent task source: dispatch DISPATCH_N10_READBACK_CLASS_28J. Also covers the earlier report closure. Refer to prior scan for that handoff source inventory.')
    log('Local commands python -IB -X utf8 SCRIPT SELF_SHA. accept_parent.py adds filled plan and companion hashes. APPLIED ONCE. gate_all.py uses -B --t5 ROOT and --expect-sha.')
    log('Plan draft SHA 03ed976cbd944f5974d853d76960ee94d4f85776e2dd2acfc2eb3a3825419eca, original status handoff draft SHA d3c5ba6085498e2978acfed710a6ebea1963a90a0261bad1279a482f7d14598a.')
    log('Existing reviewer gate reads the bound PC sources as designed. No changes to previous deliveries, no observed station, no new receipts from a host. Snapshot excludes its own readback, this handoff and gate close.')
    pin()
print('28J supplementary scan')

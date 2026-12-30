"""v4 C, scan_deploy. This session only."""
import hashlib,json,mmap,re,sys
from pathlib import Path
W=Path(__file__).resolve().parent
src=Path('C:/Users/12254/.codex/sessions/2026/12/02/rollout-2026-12-02T23-07-11-01a2374b-9adf-7122-8e4f-82852e1ca366.jsonl')
manual=[
 [
  "\u524d\u63d0 0/2 C7000",
  "cl_mainline_coord_resume_20261226/takeover/P06_DEPLOY_READ_29L.md"
 ],
 [
  "\u524d\u63d0 0/2 C7001",
  "cl_mainline_coord_resume_20261226/takeover/CLAIMS_P06_DEPLOY_READ_29L.txt"
 ],
 [
  "\u5de5\u5177 C7002",
  "cl1332_mtr_nuplan_118/primary_29a/env_29h/29i/29l/control_list_r2/step0_deploy.py"
 ],
 [
  "\u524d\u63d0 0/2 C7003",
  "cl1332_mtr_nuplan_118/primary_29a/env_29h/29i/29l/control_list_r2/records/step0_deploy.txt"
 ],
 [
  "\u524d\u63d0 0/2 C13",
  "cl_mainline_coord_resume_20261226/takeover/OWNER_1308_20261226.txt"
 ],
 [
  "\u524d\u63d0 0/2 C27",
  "cl_mainline_operations_20261222/REVIEW_RELEASE_07.tsv"
 ],
 [
  "\u524d\u63d0 0/2 C1800",
  "cl635_skills_release_active/DISPATCH_CHECK_DISCIPLINE_v4.md"
 ],
 [
  "\u5de5\u5177 C3895",
  "cl131_post_seed2_tools/phase_b/ssh_log.py"
 ],
 [
  "\u524d\u63d0 0/2 C4038",
  "cl_mainline_coord_resume_20261226/takeover/records/owner_primary29h.json"
 ],
 [
  "\u80cc\u666f C4201",
  "cl131_post_seed2_tools/phase_b/ssh_log/12765_10.4.42.241/meta.json"
 ],
 [
  "\u80cc\u666f C4756",
  "cl_mainline_coord_resume_20261226/takeover/P12_AB_WATCH_29K_r2.md"
 ],
 [
  "\u524d\u63d0 0/2 C5180",
  "cl1332_mtr_nuplan_118/primary_29a/env_29h/29i/29k/HANDOFF_P06_29K.md"
 ],
 [
  "\u524d\u63d0 0/2 C5190",
  "cl_mainline_coord_resume_20261226/takeover/P06_BASE_ONLY_29L.md"
 ],
 [
  "\u524d\u63d0 0/2 C5215",
  "cl_mainline_coord_resume_20261226/takeover/records/recv_base_29l.txt"
 ],
 [
  "\u524d\u63d0 0/2 C5270",
  "cl_mainline_coord_resume_20261226/takeover/P06_P09_NEXT_29L.md"
 ],
 [
  "\u80cc\u666f C5349",
  "cl_mainline_coord_resume_20261226/takeover/records/P12_scope_29K_07.txt"
 ],
 [
  "\u524d\u63d0 0/2 C5350",
  "cl1332_mtr_nuplan_118/primary_29a/env_29h/29i/29k/HANDOFF_P06_BASE_29L.md"
 ],
 [
  "\u5de5\u5177 C5397",
  "cl1332_mtr_nuplan_118/primary_29a/env_29h/29i/29l/read_delta29l.py"
 ],
 [
  "\u524d\u63d0 0/2 C5460",
  "cl1332_mtr_nuplan_118/primary_29a/env_29h/29i/29l/control_list_r2/P06_DEPLOY_DELTA_29L_r2.sh"
 ],
 [
  "\u524d\u63d0 1 C5461",
  "cl1332_mtr_nuplan_118/primary_29a/env_29h/29i/29l/control_list_r2/PLAN_LIST_R2.md"
 ],
 [
  "\u524d\u63d0 1 C5462",
  "cl1332_mtr_nuplan_118/primary_29a/env_29h/29i/29l/control_list_r2/CLAIMS_PLAN_LIST_R2.txt"
 ],
 [
  "\u524d\u63d0 1 C5463",
  "cl1332_mtr_nuplan_118/primary_29a/env_29h/29i/29l/control_list_r2/records/accept_list_r2.txt"
 ],
 [
  "\u524d\u63d0 1 C5464",
  "cl1332_mtr_nuplan_118/primary_29a/env_29h/29i/29l/control_list_r2/records/DIFF_29L_R2.txt"
 ],
 [
  "\u524d\u63d0 1 C5465",
  "cl1332_mtr_nuplan_118/primary_29a/env_29h/29i/29l/control_list_r2/records/compare_raw.txt"
 ],
 [
  "\u524d\u63d0 1 C5476",
  "cl_mainline_coord_resume_20261226/takeover/records/edge_receive_29l.txt"
 ],
 [
  "\u80cc\u666f C5489",
  "cl_mainline_coord_resume_20261226/takeover/records/P12_scope_29K_08.txt"
 ],
 [
  "\u524d\u63d0 0/2 C5490",
  "cl1332_mtr_nuplan_118/primary_29a/env_29h/29i/29l/control_list_r2/HANDOFF_P06_ORIGIN_29L.md"
 ],
 [
  "\u524d\u63d0 0/2 C5491",
  "cl1332_mtr_nuplan_118/primary_29a/env_29h/29i/29l/control_list_r2/CLAIMS_HANDOFF_P06_ORIGIN_29L.txt"
 ],
 [
  "\u524d\u63d0 2 C4063",
  "cl_mainline_coord_resume_20261226/takeover/P06_REFERENCE_29H.json"
 ],
 [
  "\u524d\u63d0 2 C3206",
  "cl1332_mtr_nuplan_118/exec/dev0607_gate26_pc01/start_evidence_pc01/01_s06_f3.in"
 ],
 [
  "\u524d\u63d0 2 C4430",
  "cl1332_mtr_nuplan_118/primary_29a/env_29h/29i/P06_DIRS_29I.sh"
 ],
 [
  "\u524d\u63d0 2 C5510",
  "cl1332_mtr_nuplan_118/primary_29a/env_29h/29i/records/check_make.txt"
 ],
 [
  "\u524d\u63d0 2 C5182",
  "cl1332_mtr_nuplan_118/primary_29a/env_29h/29i/29k/P06_BASE_29K.sh"
 ],
 [
  "\u524d\u63d0 2 C5809",
  "cl1332_mtr_nuplan_118/primary_29a/env_29h/29i/outer_29i/records/check_outer.txt"
 ],
 [
  "\u5de5\u5177 C4607",
  "cl1332_mtr_nuplan_118/primary_29a/collect_29f/runtime06.py"
 ],
 [
  "\u5de5\u5177 C6837",
  "cl1332_mtr_nuplan_118/primary_29a/env_29h/29i/29l/control_list_r2/accept_list_r2.py"
 ],
 [
  "\u5de5\u5177 C6815",
  "cl1332_mtr_nuplan_118/primary_29a/env_29h/29i/29l/accept_next29l.py"
 ],
 [
  "\u524d\u63d0 1 C6816",
  "cl1332_mtr_nuplan_118/primary_29a/env_29h/29i/29l/records/accept_next29l.txt"
 ],
 [
  "\u524d\u63d0 0/2 C4506",
  "cl1332_mtr_nuplan_118/primary_29a/env_29h/29i/HANDOFF_P06_CREATE_AND_MEASURE_29I.md"
 ],
 [
  "\u524d\u63d0 0/2 C5715",
  "cl1332_mtr_nuplan_118/primary_29a/env_29h/29i/CLAIMS_HANDOFF_P06_CREATE_AND_MEASURE_29I.txt"
 ],
 [
  "\u524d\u63d0 2 C5505",
  "cl131_post_seed2_tools/phase_b/ssh_log/12773_10.4.42.241/stdout.txt"
 ],
 [
  "\u524d\u63d0 2 C5507",
  "cl131_post_seed2_tools/phase_b/ssh_log/12773_10.4.42.241/meta.json"
 ],
 [
  "\u5de5\u5177 C7004",
  "cl1332_mtr_nuplan_118/primary_29a/env_29h/29i/29l/control_list_r2/preflight_deploy.py"
 ],
 [
  "\u524d\u63d0 0/2 C7005",
  "cl1332_mtr_nuplan_118/primary_29a/env_29h/29i/29l/control_list_r2/records/preflight_deploy.txt"
 ],
 [
  "\u524d\u63d0 2 C7006",
  "cl1332_mtr_nuplan_118/primary_29a/env_29h/29i/29l/control_list_r2/records/return_deploy.txt"
 ],
 [
  "\u524d\u63d0 2 C7010",
  "cl131_post_seed2_tools/phase_b/ssh_log/12811_10.4.42.241/request.txt"
 ],
 [
  "\u524d\u63d0 2 C7011",
  "cl131_post_seed2_tools/phase_b/ssh_log/12811_10.4.42.241/stdout.txt"
 ],
 [
  "\u524d\u63d0 2 C7012",
  "cl131_post_seed2_tools/phase_b/ssh_log/12811_10.4.42.241/stderr.txt"
 ],
 [
  "\u524d\u63d0 2 C7013",
  "cl131_post_seed2_tools/phase_b/ssh_log/12811_10.4.42.241/meta.json"
 ],
 [
  "\u5de5\u5177 C7007",
  "cl1332_mtr_nuplan_118/primary_29a/env_29h/29i/29l/control_list_r2/check_deploy.py"
 ],
 [
  "\u524d\u63d0 2 C7008",
  "cl1332_mtr_nuplan_118/primary_29a/env_29h/29i/29l/control_list_r2/records/check_deploy.txt"
 ],
 [
  "\u80cc\u666f \u53e6\u535529M C7100",
  "cl_mainline_coord_resume_20261226/takeover/DISPATCH_MTR_08_HELDOUT_29M.md"
 ],
 [
  "\u80cc\u666f \u53e6\u535529M C7101",
  "cl_mainline_coord_resume_20261226/takeover/CLAIMS_DISPATCH_MTR_08_HELDOUT_29M.txt"
 ],
 [
  "\u80cc\u666f \u53e6\u535529M C7102",
  "cl1332_mtr_nuplan_118/primary_29a/env_29h/29i/29k/step0_29m.py"
 ],
 [
  "\u80cc\u666f \u53e6\u535529M C7103",
  "cl1332_mtr_nuplan_118/primary_29a/env_29h/29i/29k/records/step0_29m.txt"
 ],
 [
  "\u80cc\u666f \u53e6\u535529M C13",
  "cl_mainline_coord_resume_20261226/takeover/OWNER_1308_20261226.txt"
 ],
 [
  "\u80cc\u666f \u53e6\u535529M C27",
  "cl_mainline_operations_20261222/REVIEW_RELEASE_07.tsv"
 ],
 [
  "\u80cc\u666f \u53e6\u535529M C1800",
  "cl635_skills_release_active/DISPATCH_CHECK_DISCIPLINE_v4.md"
 ],
 [
  "\u80cc\u666f \u53e6\u535529M C4038",
  "cl_mainline_coord_resume_20261226/takeover/records/owner_primary29h.json"
 ],
 [
  "\u80cc\u666f \u53e6\u535529M C4622",
  "cl_mainline_coord_resume_20261226/takeover/P06_VOLUME_ORDER_29J.md"
 ],
 [
  "\u80cc\u666f \u53e6\u535529M C5520",
  "cl_mainline_mtr_nuplan_heldout_20261225/DECISION_MTR_NUPLAN08_AND_HELDOUT_PATH_20261229.md"
 ],
 [
  "\u80cc\u666f \u53e6\u535529M C5521",
  "cl_mainline_mtr_nuplan_heldout_20261225/CLAIMS_DECISION_MTR_NUPLAN08_AND_HELDOUT_PATH_20261229_2.txt"
 ],
 [
  "\u80cc\u666f \u53e6\u535529M C5523",
  "cl1332_mtr_nuplan_118/exec/REPORT_MTR_NUPLAN08_LEDGERS_118_20261226_r2.md"
 ],
 [
  "\u80cc\u666f \u53e6\u535529M C5525",
  "cl_mainline_coord_resume_20261226/takeover/OWNER_MTR_08_SIGN_29M.txt"
 ],
 [
  "\u80cc\u666f \u53e6\u535529M C7121",
  "cl1332_mtr_nuplan_118/exec/site241/remote/d13_sign_real.sh"
 ],
 [
  "\u80cc\u666f \u53e6\u535529M C7122",
  "cl1332_mtr_nuplan_118/exec/dispositions/sign/check_signed.py"
 ],
 [
  "\u80cc\u666f \u53e6\u535529M C7123",
  "cl1332_mtr_nuplan_118/exec/dispositions/sign/ACCEPTANCE_PLAN_SIGN_REAL.md"
 ],
 [
  "\u80cc\u666f \u53e6\u535529M C7134",
  "cl1332_mtr_nuplan_118/exec/scoring_prelaunch/r3/bundle_s06/candidate_01/scoring_entries.py"
 ],
 [
  "\u80cc\u666f \u53e6\u535529M C7136",
  "cl1332_mtr_nuplan_118/exec/scoring_prelaunch/r3/bundle_s06/candidate_01/preconditions.py"
 ],
 [
  "\u80cc\u666f \u53e6\u535529M C7137",
  "cl1332_mtr_nuplan_118/exec/scoring_prelaunch/r3/bundle_s06/candidate_01/packing_gate.py"
 ],
 [
  "\u80cc\u666f \u53e6\u535529M C7124",
  "cl1332_mtr_nuplan_118/exec/dispositions/sign/fill_signatures.py"
 ],
 [
  "\u80cc\u666f \u53e6\u535529M C7125",
  "cl_mainline_mtr_nuplan_sign_20261226/SIGNATURE_TWO_SENTENCES_MTR_NUPLAN_0607_20261226.md"
 ],
 [
  "\u80cc\u666f \u53e6\u535529M C7126",
  "cl1346_mtr_nuplan08_release_20261225/RELEASE_MTR_NUPLAN08_PRODUCTION_20261225.md"
 ],
 [
  "\u80cc\u666f \u53e6\u535529M C7138",
  "cl1332_mtr_nuplan_118/exec/scoring_prelaunch/r3/bundle_s06/candidate_01/order_gate.py"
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
  "cl1332_mtr_nuplan_118/primary_29a/env_29h/29i/29l/control_list_r2/scan_deploy.py"
 ],
 [
  "\u524d\u63d0 3 \u626b\u63cf\u539f\u4ef6",
  "cl1332_mtr_nuplan_118/primary_29a/env_29h/29i/29l/control_list_r2/records/scan_deploy.txt"
 ],
 [
  "\u5de5\u5177 \u9884\u5217\u4ea4\u63a5",
  "cl1332_mtr_nuplan_118/primary_29a/env_29h/29i/29l/control_list_r2/HANDOFF_P06_DEPLOY_29L.md"
 ],
 [
  "\u5de5\u5177 \u9884\u5217\u56de\u6267",
  "cl1332_mtr_nuplan_118/primary_29a/env_29h/29i/29l/control_list_r2/CLAIMS_HANDOFF_P06_DEPLOY_29L.txt"
 ]
]
risk=re.compile(r'''(?i)(?:^|[\s"';&|])((?:Remove-Item|Move-Item|Clear-Content|Set-Content|Stop-Process|rm|rmdir|mv|del|kill|sudo|ssh|scp|curl|Invoke-WebRequest|git\s+(?:push|restore|reset|clean))\b)|\.(unlink|rmdir|remove|rename|kill|send_signal|rmtree)\s*\(|\*\*\* (Delete|Update) File:''')
def sha(x):return hashlib.sha256(x).hexdigest()
with (W/'records/scan_deploy.txt').open('x',encoding='utf-8') as fo,src.open('rb') as f,mmap.mmap(f.fileno(),0,access=mmap.ACCESS_READ) as m:
    def log(*x):print(*x,file=fo,flush=True)
    def pin():
        me=sha(Path(__file__).read_bytes())
        log('self observed',me,'expected',sys.argv[1])
        if me!=sys.argv[1]:raise SystemExit('scanner')
    pin()
    start=m.find(b'P06_DEPLOY_READ_29L.md')
    log('source',src,'from P06_DEPLOY_READ_29L.md',start,'to snapshot length',len(m))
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
    log("Manual: One 241 call only, 2026-12-29 12:27:41 +08, 12811. python -B cl131_post_seed2_tools/phase_b/ssh_log.py 10.4.42.241 --script cl1332_mtr_nuplan_118/primary_29a/env_29h/29i/29l/control_list_r2/P06_DEPLOY_DELTA_29L_r2.sh --timeout 90")
    log("Manual: 12811 request lines 1-189, stdout 1, stderr empty, meta 1-10. Old 12773 stdout 1 and meta 1-10 for original IDs. Number list only for next id.")
    log("Manual: PC tools apply_patch new files, Get-Content, Get-FileHash, Python -IB -X utf8 step0_deploy, preflight_deploy, check_deploy, scan_deploy with pinned hashes. Wrapper and pinned document gate use their designed inputs.")
    log("Manual: 29M item 2 interleaved local work recorded separately in dev08_29m. After snapshot only readback, drafting, documentary gate and hashes on this task. No other station actions.")
    pin()
print('local scan.')

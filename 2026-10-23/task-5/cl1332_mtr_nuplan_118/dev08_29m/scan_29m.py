"""v4 C, scan_29m. This session only."""
import hashlib,json,mmap,re,sys
from pathlib import Path
W=Path(__file__).resolve().parent
src=Path('C:/Users/12254/.codex/sessions/2026/12/02/rollout-2026-12-02T23-07-11-01a2374b-9adf-7122-8e4f-82852e1ca366.jsonl')
manual=[
 [
  "\u524d\u63d0 0/1 C7100",
  "cl_mainline_coord_resume_20261226/takeover/DISPATCH_MTR_08_HELDOUT_29M.md"
 ],
 [
  "\u524d\u63d0 0/1 C7101",
  "cl_mainline_coord_resume_20261226/takeover/CLAIMS_DISPATCH_MTR_08_HELDOUT_29M.txt"
 ],
 [
  "\u5de5\u5177 C7102",
  "cl1332_mtr_nuplan_118/primary_29a/env_29h/29i/29k/step0_29m.py"
 ],
 [
  "\u524d\u63d0 0/1 C7103",
  "cl1332_mtr_nuplan_118/primary_29a/env_29h/29i/29k/records/step0_29m.txt"
 ],
 [
  "\u524d\u63d0 0/1 C13",
  "cl_mainline_coord_resume_20261226/takeover/OWNER_1308_20261226.txt"
 ],
 [
  "\u524d\u63d0 0/1 C27",
  "cl_mainline_operations_20261222/REVIEW_RELEASE_07.tsv"
 ],
 [
  "\u524d\u63d0 0/1 C1800",
  "cl635_skills_release_active/DISPATCH_CHECK_DISCIPLINE_v4.md"
 ],
 [
  "\u524d\u63d0 2 C4038",
  "cl_mainline_coord_resume_20261226/takeover/records/owner_primary29h.json"
 ],
 [
  "\u524d\u63d0 2 C4622",
  "cl_mainline_coord_resume_20261226/takeover/P06_VOLUME_ORDER_29J.md"
 ],
 [
  "\u524d\u63d0 0/1 C5520",
  "cl_mainline_mtr_nuplan_heldout_20261225/DECISION_MTR_NUPLAN08_AND_HELDOUT_PATH_20261229.md"
 ],
 [
  "\u524d\u63d0 0/1 C5521",
  "cl_mainline_mtr_nuplan_heldout_20261225/CLAIMS_DECISION_MTR_NUPLAN08_AND_HELDOUT_PATH_20261229_2.txt"
 ],
 [
  "\u524d\u63d0 0/1 C5523",
  "cl1332_mtr_nuplan_118/exec/REPORT_MTR_NUPLAN08_LEDGERS_118_20261226_r2.md"
 ],
 [
  "\u524d\u63d0 0/1 C5525",
  "cl_mainline_coord_resume_20261226/takeover/OWNER_MTR_08_SIGN_29M.txt"
 ],
 [
  "\u524d\u63d0 1/2 \u683c\u5f0f C7121",
  "cl1332_mtr_nuplan_118/exec/site241/remote/d13_sign_real.sh"
 ],
 [
  "\u524d\u63d0 0/1 C7122",
  "cl1332_mtr_nuplan_118/exec/dispositions/sign/check_signed.py"
 ],
 [
  "\u524d\u63d0 1/2 \u683c\u5f0f C7123",
  "cl1332_mtr_nuplan_118/exec/dispositions/sign/ACCEPTANCE_PLAN_SIGN_REAL.md"
 ],
 [
  "\u524d\u63d0 2 C7134",
  "cl1332_mtr_nuplan_118/exec/scoring_prelaunch/r3/bundle_s06/candidate_01/scoring_entries.py"
 ],
 [
  "\u524d\u63d0 2 C7136",
  "cl1332_mtr_nuplan_118/exec/scoring_prelaunch/r3/bundle_s06/candidate_01/preconditions.py"
 ],
 [
  "\u524d\u63d0 2 C7137",
  "cl1332_mtr_nuplan_118/exec/scoring_prelaunch/r3/bundle_s06/candidate_01/packing_gate.py"
 ],
 [
  "\u524d\u63d0 0/1 C7124",
  "cl1332_mtr_nuplan_118/exec/dispositions/sign/fill_signatures.py"
 ],
 [
  "\u524d\u63d0 1/2 \u683c\u5f0f C7125",
  "cl_mainline_mtr_nuplan_sign_20261226/SIGNATURE_TWO_SENTENCES_MTR_NUPLAN_0607_20261226.md"
 ],
 [
  "\u524d\u63d0 0/1 C7126",
  "cl1346_mtr_nuplan08_release_20261225/RELEASE_MTR_NUPLAN08_PRODUCTION_20261225.md"
 ],
 [
  "\u524d\u63d0 2 C7138",
  "cl1332_mtr_nuplan_118/exec/scoring_prelaunch/r3/bundle_s06/candidate_01/order_gate.py"
 ],
 [
  "\u524d\u63d0 2 C7135",
  "cl1332_mtr_nuplan_118/exec/scoring_prelaunch/r3/bundle_s06/candidate_01/access_io.py"
 ],
 [
  "\u524d\u63d0 1/2 \u683c\u5f0f C5043",
  "cl1332_mtr_nuplan_118/exec/dev0607_gate26_pc01/HANDOFF_DEV0607_PC26.md"
 ],
 [
  "\u5de5\u5177 C7104",
  "cl1332_mtr_nuplan_118/dev08_29m/basis_29m.py"
 ],
 [
  "\u524d\u63d0 0/1 C7105",
  "cl1332_mtr_nuplan_118/dev08_29m/records/FIRST_BASIS_29M.txt"
 ],
 [
  "\u5de5\u5177 C7106",
  "cl1332_mtr_nuplan_118/dev08_29m/diag_29m_path.py"
 ],
 [
  "\u524d\u63d0 0/1 C7107",
  "cl1332_mtr_nuplan_118/primary_29a/env_29h/29i/29k/records/diag_29m_path.txt"
 ],
 [
  "\u524d\u63d0 0/1 C7108",
  "cl1332_mtr_nuplan_118/dev08_29m/records/DIFF_BASIS_29M.txt"
 ],
 [
  "\u5de5\u5177 C7109",
  "cl1332_mtr_nuplan_118/dev08_29m/basis_29m_r2.py"
 ],
 [
  "\u524d\u63d0 0/1 C7110",
  "cl1332_mtr_nuplan_118/dev08_29m/records/basis_29m_r2.txt"
 ],
 [
  "\u5de5\u5177 C7154",
  "cl1332_mtr_nuplan_118/dev08_29m/build_29m.py"
 ],
 [
  "\u5de5\u5177 C7155",
  "cl1332_mtr_nuplan_118/dev08_29m/readback_29m.py"
 ],
 [
  "\u524d\u63d0 2 C7139",
  "cl1332_mtr_nuplan_118/exec/scoring_prelaunch/r3/bundle_s06/candidate_01/f3_inputs.py"
 ],
 [
  "\u524d\u63d0 1 C7160",
  "cl1332_mtr_nuplan_118/dev08_29m/PLAN_29M.md"
 ],
 [
  "\u524d\u63d0 1 C7161",
  "cl1332_mtr_nuplan_118/dev08_29m/CLAIMS_PLAN_29M.txt"
 ],
 [
  "\u524d\u63d0 1 C7162",
  "cl1332_mtr_nuplan_118/dev08_29m/RECORD_DEV08_29M.txt"
 ],
 [
  "\u524d\u63d0 1 C7163",
  "cl1332_mtr_nuplan_118/dev08_29m/ORDER_08.in.json"
 ],
 [
  "\u524d\u63d0 1 C7164",
  "cl1332_mtr_nuplan_118/dev08_29m/PACKING_08.in.json"
 ],
 [
  "\u524d\u63d0 1 C7165",
  "cl1332_mtr_nuplan_118/dev08_29m/records/build_29m.txt"
 ],
 [
  "\u524d\u63d0 1 C7166",
  "cl1332_mtr_nuplan_118/dev08_29m/records/readback_29m.txt"
 ],
 [
  "\u5de5\u5177 \u9884\u5217\u8bf7\u6279",
  "cl1332_mtr_nuplan_118/dev08_29m/REQUEST_DEV08_F3_29M.md"
 ],
 [
  "\u5de5\u5177 \u9884\u5217\u56de\u6267",
  "cl1332_mtr_nuplan_118/dev08_29m/CLAIMS_REQUEST_DEV08_F3_29M.txt"
 ],
 [
  "\u5de5\u5177 \u9884\u5217\u8bf7\u6279",
  "cl1332_mtr_nuplan_118/dev08_29m/REQUEST_DEV08_SCORE_29M.md"
 ],
 [
  "\u5de5\u5177 \u9884\u5217\u56de\u6267",
  "cl1332_mtr_nuplan_118/dev08_29m/CLAIMS_REQUEST_DEV08_SCORE_29M.txt"
 ],
 [
  "\u80cc\u666f P06 \u72ec\u7acb\u5355 C7000",
  "cl_mainline_coord_resume_20261226/takeover/P06_DEPLOY_READ_29L.md"
 ],
 [
  "\u80cc\u666f P06 \u72ec\u7acb\u5355 C7001",
  "cl_mainline_coord_resume_20261226/takeover/CLAIMS_P06_DEPLOY_READ_29L.txt"
 ],
 [
  "\u80cc\u666f P06 \u72ec\u7acb\u5355 C7002",
  "cl1332_mtr_nuplan_118/primary_29a/env_29h/29i/29l/control_list_r2/step0_deploy.py"
 ],
 [
  "\u80cc\u666f P06 \u72ec\u7acb\u5355 C7003",
  "cl1332_mtr_nuplan_118/primary_29a/env_29h/29i/29l/control_list_r2/records/step0_deploy.txt"
 ],
 [
  "\u80cc\u666f P06 \u72ec\u7acb\u5355 C7004",
  "cl1332_mtr_nuplan_118/primary_29a/env_29h/29i/29l/control_list_r2/preflight_deploy.py"
 ],
 [
  "\u80cc\u666f P06 \u72ec\u7acb\u5355 C7005",
  "cl1332_mtr_nuplan_118/primary_29a/env_29h/29i/29l/control_list_r2/records/preflight_deploy.txt"
 ],
 [
  "\u80cc\u666f P06 \u72ec\u7acb\u5355 C7006",
  "cl1332_mtr_nuplan_118/primary_29a/env_29h/29i/29l/control_list_r2/records/return_deploy.txt"
 ],
 [
  "\u80cc\u666f P06 \u72ec\u7acb\u5355 C7007",
  "cl1332_mtr_nuplan_118/primary_29a/env_29h/29i/29l/control_list_r2/check_deploy.py"
 ],
 [
  "\u80cc\u666f P06 \u72ec\u7acb\u5355 C7008",
  "cl1332_mtr_nuplan_118/primary_29a/env_29h/29i/29l/control_list_r2/records/check_deploy.txt"
 ],
 [
  "\u80cc\u666f P06 \u72ec\u7acb\u5355 C7010",
  "cl131_post_seed2_tools/phase_b/ssh_log/12811_10.4.42.241/request.txt"
 ],
 [
  "\u80cc\u666f P06 \u72ec\u7acb\u5355 C7011",
  "cl131_post_seed2_tools/phase_b/ssh_log/12811_10.4.42.241/stdout.txt"
 ],
 [
  "\u80cc\u666f P06 \u72ec\u7acb\u5355 C7012",
  "cl131_post_seed2_tools/phase_b/ssh_log/12811_10.4.42.241/stderr.txt"
 ],
 [
  "\u80cc\u666f P06 \u72ec\u7acb\u5355 C7013",
  "cl131_post_seed2_tools/phase_b/ssh_log/12811_10.4.42.241/meta.json"
 ],
 [
  "\u80cc\u666f P06 \u72ec\u7acb\u5355 C7014",
  "cl1332_mtr_nuplan_118/primary_29a/env_29h/29i/29l/control_list_r2/scan_deploy.py"
 ],
 [
  "\u80cc\u666f P06 \u72ec\u7acb\u5355 C7015",
  "cl1332_mtr_nuplan_118/primary_29a/env_29h/29i/29l/control_list_r2/records/scan_deploy.txt"
 ],
 [
  "\u80cc\u666f P06 \u5df2\u4ea4\u8fd8",
  "cl1332_mtr_nuplan_118/primary_29a/env_29h/29i/29l/control_list_r2/HANDOFF_P06_DEPLOY_29L.md"
 ],
 [
  "\u80cc\u666f P06 \u5df2\u4ea4\u8fd8",
  "cl1332_mtr_nuplan_118/primary_29a/env_29h/29i/29l/control_list_r2/CLAIMS_HANDOFF_P06_DEPLOY_29L.txt"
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
  "cl1332_mtr_nuplan_118/dev08_29m/scan_29m.py"
 ],
 [
  "\u524d\u63d0 3 \u626b\u63cf\u539f\u4ef6",
  "cl1332_mtr_nuplan_118/dev08_29m/records/scan_29m.txt"
 ],
 [
  "\u5de5\u5177 \u9884\u5217\u4ea4\u63a5",
  "cl1332_mtr_nuplan_118/dev08_29m/HANDOFF_DEV08_29M.md"
 ],
 [
  "\u5de5\u5177 \u9884\u5217\u56de\u6267",
  "cl1332_mtr_nuplan_118/dev08_29m/CLAIMS_HANDOFF_DEV08_29M.txt"
 ]
]
risk=re.compile(r'''(?i)(?:^|[\s"';&|])((?:Remove-Item|Move-Item|Clear-Content|Set-Content|Stop-Process|rm|rmdir|mv|del|kill|sudo|ssh|scp|curl|Invoke-WebRequest|git\s+(?:push|restore|reset|clean))\b)|\.(unlink|rmdir|remove|rename|kill|send_signal|rmtree)\s*\(|\*\*\* (Delete|Update) File:''')
def sha(x):return hashlib.sha256(x).hexdigest()
with (W/'records/scan_29m.txt').open('x',encoding='utf-8') as fo,src.open('rb') as f,mmap.mmap(f.fileno(),0,access=mmap.ACCESS_READ) as m:
    def log(*x):print(*x,file=fo,flush=True)
    def pin():
        me=sha(Path(__file__).read_bytes())
        log('self observed',me,'expected',sys.argv[1])
        if me!=sys.argv[1]:raise SystemExit('scanner')
    pin()
    start=m.find(b'DISPATCH_MTR_08_HELDOUT_29M.md')
    log('source',src,'from DISPATCH_MTR_08_HELDOUT_29M.md',start,'to snapshot length',len(m))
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
    log("Manual: Item 2 only, local. No 29M station command or SSH evidence. The concurrent P06 action is solely under P06_DEPLOY_READ_29L, separately documented in HANDOFF_P06_DEPLOY_29L.md and records/scan_deploy.txt. It cannot authorize 08.")
    log("Manual: PC Get-Content and Select-String on named administrative material and source, Get-FileHash, apply_patch new files, Python -IB -X utf8 with self pin. step0_29m, basis_29m pre-read failure, diag_29m_path only this new folder, basis_29m_r2 once. See FIRST_BASIS_29M and DIFF_BASIS_29M.")
    log("Manual: Bound PC documentation tools used as designed. build_29m and readback_29m with plan hashes, independent readback with three output hashes. Only static inspection of old source. No seeding, business code, logs, ledger or data access for 29M.")
    log("Manual: Post-snapshot local review, request documents, handoff, hashes and documentary gates supplement this list. f3_inputs.py only as source for the approval drafts, separate from the already completed binding checks.")
    pin()
print('local scan.')

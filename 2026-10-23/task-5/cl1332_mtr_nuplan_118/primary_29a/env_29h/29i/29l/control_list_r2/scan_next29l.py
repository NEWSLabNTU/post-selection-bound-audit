"""v4 C, NEXT 29L P06. This session only."""
import hashlib,json,mmap,re,sys
from pathlib import Path
W=Path(__file__).resolve().parent
src=Path('C:/Users/12254/.codex/sessions/2026/12/02/rollout-2026-12-02T23-07-11-01a2374b-9adf-7122-8e4f-82852e1ca366.jsonl')
manual=[
 [
  "\u524d\u63d0 0 C6800",
  "cl_mainline_coord_resume_20261226/takeover/P06_P09_NEXT_29L.md"
 ],
 [
  "\u524d\u63d0 0 C6801",
  "cl_mainline_coord_resume_20261226/takeover/CLAIMS_P06_P09_NEXT_29L.txt"
 ],
 [
  "\u524d\u63d0 0 C6802",
  "cl1332_mtr_nuplan_118/primary_29a/env_29h/29i/29k/step0_next29l.py"
 ],
 [
  "\u524d\u63d0 0 C6803",
  "cl1332_mtr_nuplan_118/primary_29a/env_29h/29i/29k/records/step0_next29l.txt"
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
  "\u524d\u63d0 0 C4038",
  "cl_mainline_coord_resume_20261226/takeover/records/owner_primary29h.json"
 ],
 [
  "\u524d\u63d0 1 C4063",
  "cl_mainline_coord_resume_20261226/takeover/P06_REFERENCE_29H.json"
 ],
 [
  "\u524d\u63d0 1/2/3 C4622",
  "cl_mainline_coord_resume_20261226/takeover/P06_VOLUME_ORDER_29J.md"
 ],
 [
  "\u524d\u63d0 0 C5042",
  "cl_mainline_coord_resume_20261226/takeover/P06_P09_ORIGIN_29K.md"
 ],
 [
  "\u524d\u63d0 1/2/3 C5180",
  "cl1332_mtr_nuplan_118/primary_29a/env_29h/29i/29k/HANDOFF_P06_29K.md"
 ],
 [
  "\u524d\u63d0 1 C5181",
  "cl1332_mtr_nuplan_118/primary_29a/env_29h/29i/29k/CLAIMS_HANDOFF_P06_29K.txt"
 ],
 [
  "\u524d\u63d0 1 C5182",
  "cl1332_mtr_nuplan_118/primary_29a/env_29h/29i/29k/P06_BASE_29K.sh"
 ],
 [
  "\u524d\u63d0 0 C5190",
  "cl_mainline_coord_resume_20261226/takeover/P06_BASE_ONLY_29L.md"
 ],
 [
  "\u524d\u63d0 1 C5210",
  "cl131_post_seed2_tools/phase_b/ssh_log/12803_10.4.42.241/meta.json"
 ],
 [
  "\u524d\u63d0 1 C5211",
  "cl131_post_seed2_tools/phase_b/ssh_log/12803_10.4.42.241/stdout.txt"
 ],
 [
  "\u524d\u63d0 1 C5212",
  "cl131_post_seed2_tools/phase_b/ssh_log/12803_10.4.42.241/stderr.txt"
 ],
 [
  "\u524d\u63d0 1 C5213",
  "cl131_post_seed2_tools/phase_b/ssh_log/12803_10.4.42.241/request.txt"
 ],
 [
  "\u524d\u63d0 1 C5214",
  "cl_mainline_coord_resume_20261226/takeover/recv_base_29l.py"
 ],
 [
  "\u524d\u63d0 1 C5215",
  "cl_mainline_coord_resume_20261226/takeover/records/recv_base_29l.txt"
 ],
 [
  "\u524d\u63d0 1 C6804",
  "cl1332_mtr_nuplan_118/primary_29a/env_29h/29i/29k/HANDOFF_P06_BASE_29L.md"
 ],
 [
  "\u524d\u63d0 1 C6805",
  "cl1332_mtr_nuplan_118/primary_29a/env_29h/29i/29k/CLAIMS_HANDOFF_P06_BASE_29L.txt"
 ],
 [
  "\u524d\u63d0 1/2/3 C3895",
  "cl131_post_seed2_tools/phase_b/ssh_log.py"
 ],
 [
  "\u524d\u63d0 1/2/3 C3206",
  "cl1332_mtr_nuplan_118/exec/dev0607_gate26_pc01/start_evidence_pc01/01_s06_f3.in"
 ],
 [
  "\u524d\u63d0 1/2/3 C4607",
  "cl1332_mtr_nuplan_118/primary_29a/collect_29f/runtime06.py"
 ],
 [
  "\u524d\u63d0 1 C4617",
  "cl1332_mtr_nuplan_118/primary_29a/env_29h/29i/outer_29i/HANDOFF_P06_OUTER_29I.md"
 ],
 [
  "\u524d\u63d0 1 C4618",
  "cl1332_mtr_nuplan_118/primary_29a/env_29h/29i/outer_29i/CLAIMS_HANDOFF_P06_OUTER_29I.txt"
 ],
 [
  "\u524d\u63d0 1 C5809",
  "cl1332_mtr_nuplan_118/primary_29a/env_29h/29i/outer_29i/records/check_outer.txt"
 ],
 [
  "\u524d\u63d0 1 C5040",
  "cl1332_mtr_nuplan_118/exec/site241/remote/d03_scoring_r3.sh"
 ],
 [
  "\u524d\u63d0 1/2/3 C5043",
  "cl1332_mtr_nuplan_118/exec/dev0607_gate26_pc01/HANDOFF_DEV0607_PC26.md"
 ],
 [
  "\u524d\u63d0 1 C5045",
  "cl1332_mtr_nuplan_118/exec/WALK_MTR_NUPLAN_DEV_SCORING_0607_20261225_r2.md"
 ],
 [
  "\u524d\u63d0 1 C5060",
  "cl1332_mtr_nuplan_118/primary_29a/env_29h/29i/P06_PATHS_MANIFEST_29I.sh"
 ],
 [
  "\u524d\u63d0 1 C5313",
  "cl1332_mtr_nuplan_118/primary_29a/env_29h/29i/records/receive_c.txt"
 ],
 [
  "\u524d\u63d0 1 C4460",
  "cl1332_mtr_nuplan_118/primary_29a/env_29h/29i/HANDOFF_P06_COMPONENTS_29I.md"
 ],
 [
  "\u524d\u63d0 1 C4461",
  "cl1332_mtr_nuplan_118/primary_29a/env_29h/29i/CLAIMS_HANDOFF_P06_COMPONENTS_29I.txt"
 ],
 [
  "\u524d\u63d0 1 C4506",
  "cl1332_mtr_nuplan_118/primary_29a/env_29h/29i/HANDOFF_P06_CREATE_AND_MEASURE_29I.md"
 ],
 [
  "\u524d\u63d0 1 C5715",
  "cl1332_mtr_nuplan_118/primary_29a/env_29h/29i/CLAIMS_HANDOFF_P06_CREATE_AND_MEASURE_29I.txt"
 ],
 [
  "\u524d\u63d0 1 C5510",
  "cl1332_mtr_nuplan_118/primary_29a/env_29h/29i/records/check_make.txt"
 ],
 [
  "\u524d\u63d0 1 C5517",
  "cl1332_mtr_nuplan_118/primary_29a/env_29h/29i/records/check_measure.txt"
 ],
 [
  "\u524d\u63d0 1 C4430",
  "cl1332_mtr_nuplan_118/primary_29a/env_29h/29i/P06_DIRS_29I.sh"
 ],
 [
  "\u524d\u63d0 2/3 C6813",
  "cl1332_mtr_nuplan_118/primary_29a/env_29h/29i/29l/P06_DEPLOY_DELTA_29L.sh"
 ],
 [
  "\u524d\u63d0 2/3 C6814",
  "cl1332_mtr_nuplan_118/primary_29a/env_29h/29i/29l/read_delta29l.py"
 ],
 [
  "\u524d\u63d0 2/3 C6815",
  "cl1332_mtr_nuplan_118/primary_29a/env_29h/29i/29l/accept_next29l.py"
 ],
 [
  "\u524d\u63d0 1/3 C6816",
  "cl1332_mtr_nuplan_118/primary_29a/env_29h/29i/29l/records/accept_next29l.txt"
 ],
 [
  "\u524d\u63d0 2/3 C6820",
  "cl1332_mtr_nuplan_118/primary_29a/env_29h/29i/29l/PLAN_ORIGIN_29L.md"
 ],
 [
  "\u524d\u63d0 2/3 C6817",
  "cl1332_mtr_nuplan_118/primary_29a/env_29h/29i/29l/diag_frame29l.py"
 ],
 [
  "\u524d\u63d0 2/3 C6818",
  "cl1332_mtr_nuplan_118/primary_29a/env_29h/29i/29l/records/diag_frame29l.txt"
 ],
 [
  "\u524d\u63d0 2/3 C6821",
  "cl1332_mtr_nuplan_118/primary_29a/env_29h/29i/29l/CLAIMS_PLAN_ORIGIN_29L.txt"
 ],
 [
  "\u5de5\u5177 4 C6806",
  "cl1332_mtr_nuplan_118/primary_29a/env_29h/29i/29l/records/ORIGIN_NEXT_29L.txt"
 ],
 [
  "\u5de5\u5177 4 C6807",
  "cl1332_mtr_nuplan_118/primary_29a/env_29h/29i/29l/raw_helper29l.py"
 ],
 [
  "\u5de5\u5177 4 C6808",
  "cl1332_mtr_nuplan_118/primary_29a/env_29h/29i/29l/records/raw_helper29l.txt"
 ],
 [
  "\u5de5\u5177 4 C6809",
  "cl1332_mtr_nuplan_118/primary_29a/env_29h/29i/29l/records/DIFF_HELPER_29L.txt"
 ],
 [
  "\u5de5\u5177 4 C6810",
  "cl1332_mtr_nuplan_118/primary_29a/env_29h/29i/29l/helper29l_initial.js"
 ],
 [
  "\u5de5\u5177 4 C6811",
  "cl1332_mtr_nuplan_118/primary_29a/env_29h/29i/29l/helper29l_r2.js"
 ],
 [
  "\u5de5\u5177 4 C6812",
  "cl1332_mtr_nuplan_118/primary_29a/env_29h/29i/29l/records/helper29l_r2.txt"
 ],
 [
  "\u5de5\u5177 4 C6823",
  "cl1332_mtr_nuplan_118/primary_29a/env_29h/29i/29l/raw_cache29l.py"
 ],
 [
  "\u5de5\u5177 4 C6824",
  "cl1332_mtr_nuplan_118/primary_29a/env_29h/29i/29l/records/raw_cache29l.txt"
 ],
 [
  "\u5de5\u5177 4 C6825",
  "cl1332_mtr_nuplan_118/primary_29a/env_29h/29i/29l/records/CACHE_FIRST_29L.txt"
 ],
 [
  "\u5de5\u5177 4 C6826",
  "cl1332_mtr_nuplan_118/primary_29a/env_29h/29i/29l/records/DIFF_CACHE_29L.txt"
 ],
 [
  "\u5de5\u5177 4 C6827",
  "cl1332_mtr_nuplan_118/primary_29a/env_29h/29i/29l/cache_initial.js"
 ],
 [
  "\u5de5\u5177 4 C6828",
  "cl1332_mtr_nuplan_118/primary_29a/env_29h/29i/29l/cache_r2.js"
 ],
 [
  "\u5de5\u5177 4 C6829",
  "cl1332_mtr_nuplan_118/primary_29a/env_29h/29i/29l/records/cache_r2.txt"
 ],
 [
  "\u524d\u63d0 2/3 C6830",
  "cl1332_mtr_nuplan_118/primary_29a/env_29h/29i/29l/control_list_r2/records/ORDER_29L_R2.txt"
 ],
 [
  "\u524d\u63d0 2/3 C6831",
  "cl1332_mtr_nuplan_118/primary_29a/env_29h/29i/29l/control_list_r2/raw_objects.py"
 ],
 [
  "\u524d\u63d0 2/3 C6832",
  "cl1332_mtr_nuplan_118/primary_29a/env_29h/29i/29l/control_list_r2/records/raw_objects.txt"
 ],
 [
  "\u524d\u63d0 2/3 C6833",
  "cl1332_mtr_nuplan_118/primary_29a/env_29h/29i/29l/control_list_r2/compare_raw.py"
 ],
 [
  "\u524d\u63d0 2/3 C6834",
  "cl1332_mtr_nuplan_118/primary_29a/env_29h/29i/29l/control_list_r2/records/compare_raw.txt"
 ],
 [
  "\u524d\u63d0 2/3 C6835",
  "cl1332_mtr_nuplan_118/primary_29a/env_29h/29i/29l/control_list_r2/records/DIFF_29L_R2.txt"
 ],
 [
  "\u524d\u63d0 2/3 C6836",
  "cl1332_mtr_nuplan_118/primary_29a/env_29h/29i/29l/control_list_r2/P06_DEPLOY_DELTA_29L_r2.sh"
 ],
 [
  "\u524d\u63d0 2/3 C6837",
  "cl1332_mtr_nuplan_118/primary_29a/env_29h/29i/29l/control_list_r2/accept_list_r2.py"
 ],
 [
  "\u524d\u63d0 2/3 C6838",
  "cl1332_mtr_nuplan_118/primary_29a/env_29h/29i/29l/control_list_r2/PLAN_LIST_R2.md"
 ],
 [
  "\u524d\u63d0 2/3 C6839",
  "cl1332_mtr_nuplan_118/primary_29a/env_29h/29i/29l/control_list_r2/CLAIMS_PLAN_LIST_R2.txt"
 ],
 [
  "\u524d\u63d0 2/3 C6840",
  "cl1332_mtr_nuplan_118/primary_29a/env_29h/29i/29l/control_list_r2/records/accept_list_r2.txt"
 ],
 [
  "\u80cc\u666f \u5148\u524d\u4ea4\u63a5\u6216\u884c\u653f\u6458\u5f55\u6240\u5f15\uff0c\u672a\u7528\u4f5c\u72ec\u7acb\u8bc1 C3323",
  "cl1332_mtr_nuplan_118/exec/dev0607_gate26_pc01/prestart_admin_1228/PREFLIGHT_241.in.json"
 ],
 [
  "\u80cc\u666f \u5148\u524d\u4ea4\u63a5\u6216\u884c\u653f\u6458\u5f55\u6240\u5f15\uff0c\u672a\u7528\u4f5c\u72ec\u7acb\u8bc1 C5044",
  "cl1332_mtr_nuplan_118/exec/site241/make_deploy_r2.py"
 ],
 [
  "\u80cc\u666f \u5148\u524d\u4ea4\u63a5\u6216\u884c\u653f\u6458\u5f55\u6240\u5f15\uff0c\u672a\u7528\u4f5c\u72ec\u7acb\u8bc1 C6614",
  "cl1332_mtr_nuplan_118/primary_29a/env_29h/29i/29k/records/check_29l.txt"
 ],
 [
  "\u80cc\u666f \u5148\u524d\u4ea4\u63a5\u6216\u884c\u653f\u6458\u5f55\u6240\u5f15\uff0c\u672a\u7528\u4f5c\u72ec\u7acb\u8bc1 C6601",
  "cl_mainline_coord_resume_20261226/takeover/CLAIMS_P06_BASE_ONLY_29L.txt"
 ],
 [
  "\u80cc\u666f \u5148\u524d\u4ea4\u63a5\u6216\u884c\u653f\u6458\u5f55\u6240\u5f15\uff0c\u672a\u7528\u4f5c\u72ec\u7acb\u8bc1 C6401",
  "cl_mainline_coord_resume_20261226/takeover/CLAIMS_P06_P09_ORIGIN_29K.txt"
 ],
 [
  "\u80cc\u666f \u5148\u524d\u4ea4\u63a5\u6216\u884c\u653f\u6458\u5f55\u6240\u5f15\uff0c\u672a\u7528\u4f5c\u72ec\u7acb\u8bc1 C5302",
  "cl_mainline_coord_resume_20261226/takeover/records/software_primary29i.txt"
 ],
 [
  "\u80cc\u666f \u5148\u524d\u4ea4\u63a5\u6216\u884c\u653f\u6458\u5f55\u6240\u5f15\uff0c\u672a\u7528\u4f5c\u72ec\u7acb\u8bc1 C5312",
  "cl1332_mtr_nuplan_118/primary_29a/env_29h/29i/receive_c.py"
 ],
 [
  "\u80cc\u666f \u5148\u524d\u4ea4\u63a5\u6216\u884c\u653f\u6458\u5f55\u6240\u5f15\uff0c\u672a\u7528\u4f5c\u72ec\u7acb\u8bc1 C4294",
  "cl_mainline_coord_resume_20261226/takeover/dep29i/records/dep.txt"
 ],
 [
  "\u80cc\u666f \u5148\u524d\u4ea4\u63a5\u6216\u884c\u653f\u6458\u5f55\u6240\u5f15\uff0c\u672a\u7528\u4f5c\u72ec\u7acb\u8bc1 C4477",
  "cl_mainline_coord_resume_20261226/takeover/records/accept_late29i.txt"
 ],
 [
  "\u80cc\u666f \u5148\u524d\u4ea4\u63a5\u6216\u884c\u653f\u6458\u5f55\u6240\u5f15\uff0c\u672a\u7528\u4f5c\u72ec\u7acb\u8bc1 C4438",
  "cl_mainline_coord_resume_20261226/takeover/records/bind_admin29i.txt"
 ],
 [
  "\u80cc\u666f \u5148\u524d\u4ea4\u63a5\u6216\u884c\u653f\u6458\u5f55\u6240\u5f15\uff0c\u672a\u7528\u4f5c\u72ec\u7acb\u8bc1 C4416",
  "cl1328_wf_origin/nuplan_service241_import_pc01/short01/request_r2.sh"
 ],
 [
  "\u5de5\u5177 \u65e7\u626b\u63cf\u6a21\u677f\uff08\u7f13\u5b58\uff09",
  "cl1332_mtr_nuplan_118/primary_29a/env_29h/29i/29k/scan_29k.py"
 ],
 [
  "\u5de5\u5177 07",
  "C:/Users/12254/.codex/skills/research-core/SKILL.md"
 ],
 [
  "\u5de5\u5177 07",
  "C:/Users/12254/.codex/skills/research-analysis/SKILL.md"
 ],
 [
  "\u5de5\u5177 \u672c\u4f1a\u8bdd",
  "C:/Users/12254/.codex/sessions/2026/12/02/rollout-2026-12-02T23-07-11-01a2374b-9adf-7122-8e4f-82852e1ca366.jsonl"
 ],
 [
  "\u5de5\u5177 \u6587\u8bc1\u53ca\u539f\u7ed1\u5b9a\u5185\u90e8\u8bfb\u53d6",
  "cl958_reviewer_tools_v6/r3/gate_all.py"
 ],
 [
  "\u5de5\u5177",
  "cl1332_mtr_nuplan_118/primary_29a/env_29h/29i/29l/control_list_r2/scan_next29l.py"
 ],
 [
  "\u524d\u63d0 4",
  "cl1332_mtr_nuplan_118/primary_29a/env_29h/29i/29l/control_list_r2/records/scan_next29l.txt"
 ],
 [
  "\u5de5\u5177 \u9884\u5217",
  "cl1332_mtr_nuplan_118/primary_29a/env_29h/29i/29l/control_list_r2/HANDOFF_P06_ORIGIN_29L.md"
 ],
 [
  "\u5de5\u5177 \u9884\u5217",
  "cl1332_mtr_nuplan_118/primary_29a/env_29h/29i/29l/control_list_r2/CLAIMS_HANDOFF_P06_ORIGIN_29L.txt"
 ]
]
risk=re.compile(r'''(?i)(?:^|[\s"';&|])((?:Remove-Item|Move-Item|Clear-Content|Set-Content|Stop-Process|rm|rmdir|mv|del|kill|sudo|ssh|scp|curl|Invoke-WebRequest|git\s+(?:push|restore|reset|clean))\b)|\.(unlink|rmdir|remove|rename|kill|send_signal|rmtree)\s*\(|\*\*\* (Delete|Update) File:''')
def sha(x):return hashlib.sha256(x).hexdigest()
with (W/'records/scan_next29l.txt').open('x',encoding='utf-8') as fo,src.open('rb') as f,mmap.mmap(f.fileno(),0,access=mmap.ACCESS_READ) as m:
    def log(*x):print(*x,file=fo,flush=True)
    def pin():
        me=sha(Path(__file__).read_bytes())
        log('self observed',me,'expected',sys.argv[1])
        if me!=sys.argv[1]:raise SystemExit('scanner')
    pin()
    start=m.find(b'P06_P09_NEXT_29L.md')
    log('source',src,'from P06_P09_NEXT_29L.md',start,'to snapshot length',len(m))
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
    log('Manual: 29L NEXT first item only. Step zero 29k/step0_next29l.py and records. No new server command. Prior #12803 at 12:01:06 to 12:01:07 +08:00, request text 1-183, stdout 1, stderr empty and original meta in full for pins. Other observations cited from PC receipts.')
    log('Manual: lexical expressions include code literals. No process or operational action. No label, scoring or shared experiment log input. Get-Content on named administrative files, Get-FileHash and apply_patch additions, Python -IB -X utf8 with prepublished hashes. Gate v6 invoked on local plans and authorized inputs only.')
    log('Manual: the prior local JS parser and display errors, diagnostic scripts, one corrected display each and original outputs are listed in sections 3 and 4. The local display error was preserved from the live return too. Session snapshots may omit messages after compaction or recent actions.')
    log('Manual: accept_next29l.py partial, diag_frame29l.py, raw_objects.py, compare_raw.py, accept_list_r2.py using exact original L327-481, this scan. Never invoked the shell, ssh_log.py or the target OS backend. No old operation repeated.')
    log('Manual: later readback, local handoff, gate on that document and its final hashes do not fall inside the snapshot. No new remote ranges.')
    pin()
print('29L current task local scan.')

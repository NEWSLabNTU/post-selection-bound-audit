"""v4 C, 29I P06. Own session plus exact component receipt line ranges only."""
import hashlib,json,mmap,re,sys
from pathlib import Path
W=Path(__file__).resolve().parent
src=Path('C:/Users/12254/.codex/sessions/2026/12/02/rollout-2026-12-02T23-07-11-01a2374b-9adf-7122-8e4f-82852e1ca366.jsonl')
manual=[
 [
  "\u524d\u63d0 0 C5300",
  "cl_mainline_coord_resume_20261226/takeover/P06_COMPONENTS_29I.md"
 ],
 [
  "\u524d\u63d0 0 C5301",
  "cl_mainline_coord_resume_20261226/takeover/CLAIMS_P06_COMPONENTS_29I.txt"
 ],
 [
  "\u524d\u63d0 2 C5302",
  "cl_mainline_coord_resume_20261226/takeover/records/software_primary29i.txt"
 ],
 [
  "\u524d\u63d0 1 C5060",
  "cl1332_mtr_nuplan_118/primary_29a/env_29h/29i/P06_PATHS_MANIFEST_29I.sh"
 ],
 [
  "\u524d\u63d0 0 C1800",
  "cl635_skills_release_active/DISPATCH_CHECK_DISCIPLINE_v4.md"
 ],
 [
  "\u524d\u63d0 0 C4802",
  "cl_mainline_coord_resume_20261226/takeover/records/owner_primary29h.json"
 ],
 [
  "\u524d\u63d0 0 C5002",
  "cl_mainline_coord_resume_20261226/takeover/records/owner_resume_29i.json"
 ],
 [
  "\u524d\u63d0 0 C5000",
  "cl_mainline_coord_resume_20261226/takeover/RESUME_PRIMARY_29I_r2.md"
 ],
 [
  "\u524d\u63d0 0 C5001",
  "cl_mainline_coord_resume_20261226/takeover/CLAIMS_RESUME_PRIMARY_29I_r2.txt"
 ],
 [
  "\u524d\u63d0 0 C27",
  "cl_mainline_operations_20261222/REVIEW_RELEASE_07.tsv"
 ],
 [
  "\u524d\u63d0 0 C5061",
  "cl1332_mtr_nuplan_118/primary_29a/env_29h/29i/verify_paths_i.py"
 ],
 [
  "\u524d\u63d0 0 C5062",
  "cl1332_mtr_nuplan_118/primary_29a/env_29h/29i/PLAN_PATHS_29I.md"
 ],
 [
  "\u524d\u63d0 0 C5063",
  "cl1332_mtr_nuplan_118/primary_29a/env_29h/29i/CLAIMS_PLAN_PATHS_29I.txt"
 ],
 [
  "\u524d\u63d0 0 C5064",
  "cl1332_mtr_nuplan_118/primary_29a/env_29h/29i/records/verify_paths_i.txt"
 ],
 [
  "\u524d\u63d0 0 C3895",
  "cl131_post_seed2_tools/phase_b/ssh_log.py"
 ],
 [
  "\u524d\u63d0 1 C5306",
  "cl131_post_seed2_tools/phase_b/ssh_log/12771_10.4.42.241/request.txt"
 ],
 [
  "\u524d\u63d0 1 C5307",
  "cl131_post_seed2_tools/phase_b/ssh_log/12771_10.4.42.241/stdout.txt"
 ],
 [
  "\u524d\u63d0 1 C5308",
  "cl131_post_seed2_tools/phase_b/ssh_log/12771_10.4.42.241/stderr.txt"
 ],
 [
  "\u524d\u63d0 1 C5309",
  "cl131_post_seed2_tools/phase_b/ssh_log/12771_10.4.42.241/meta.json"
 ],
 [
  "\u524d\u63d0 2 C5320",
  "cl1332_mtr_nuplan_118/exec/scoring_prelaunch/r3/bundle_s06/candidate_01/access_io.py"
 ],
 [
  "\u524d\u63d0 2 C5321",
  "cl1332_mtr_nuplan_118/exec/scoring_prelaunch/r3/bundle_s06/candidate_01/scoring_entries.py"
 ],
 [
  "\u524d\u63d0 2 C5322",
  "cl1332_mtr_nuplan_118/exec/scoring_prelaunch/r3/bundle_s06/candidate_01/registered_scores.py"
 ],
 [
  "\u524d\u63d0 2 C5323",
  "cl1332_mtr_nuplan_118/exec/scoring_prelaunch/r3/bundle_s06/candidate_01/preconditions.py"
 ],
 [
  "\u524d\u63d0 2 C5324",
  "cl1332_mtr_nuplan_118/exec/scoring_prelaunch/r3/bundle_s06/candidate_01/packing_gate.py"
 ],
 [
  "\u524d\u63d0 2 C5325",
  "cl1332_mtr_nuplan_118/exec/scoring_prelaunch/r3/bundle_s06/candidate_01/wfledger/scoring.py"
 ],
 [
  "\u524d\u63d0 2 C5326",
  "cl1332_mtr_nuplan_118/exec/scoring_prelaunch/r3/bundle_s06/candidate_01/f3_inputs.py"
 ],
 [
  "\u524d\u63d0 2 C5327",
  "cl1332_mtr_nuplan_118/exec/scoring_prelaunch/r3/bundle_s06/candidate_01/wfledger/storage.py"
 ],
 [
  "\u524d\u63d0 2 C4063",
  "cl_mainline_coord_resume_20261226/takeover/P06_REFERENCE_29H.json"
 ],
 [
  "\u524d\u63d0 2 C4293",
  "cl_mainline_coord_resume_20261226/takeover/dep29i/dep.py"
 ],
 [
  "\u524d\u63d0 2 C4294",
  "cl_mainline_coord_resume_20261226/takeover/dep29i/records/dep.txt"
 ],
 [
  "\u524d\u63d0 2 C4350",
  "cl_mainline_coord_resume_20261226/takeover/software_primary29i.py"
 ],
 [
  "\u524d\u63d0 2 C4607",
  "cl1332_mtr_nuplan_118/primary_29a/collect_29f/runtime06.py"
 ],
 [
  "\u524d\u63d0 2 C3201",
  "cl1332_mtr_nuplan_118/exec/dev0607_gate26_pc01/start_evidence_pc01/witness.py"
 ],
 [
  "\u524d\u63d0 2 C4406",
  "cl1332_mtr_nuplan_118/primary_29a/admin_29d/ADMIN06_29D.in.json"
 ],
 [
  "\u524d\u63d0 2 C3323",
  "cl1332_mtr_nuplan_118/exec/dev0607_gate26_pc01/prestart_admin_1228/PREFLIGHT_241.in.json"
 ],
 [
  "\u524d\u63d0 3 C4807",
  "cl1332_mtr_nuplan_118/primary_29a/env_29h/P06_ENV_29H.in.json"
 ],
 [
  "\u524d\u63d0 3 C5041",
  "cl1332_mtr_nuplan_118/exec/dev0607_gate26_pc01/prepare.py"
 ],
 [
  "\u524d\u63d0 3 C5042",
  "cl1332_mtr_nuplan_118/exec/dev0607_gate26_pc01/desk.py"
 ],
 [
  "\u524d\u63d0 3 C5043",
  "cl1332_mtr_nuplan_118/exec/dev0607_gate26_pc01/HANDOFF_DEV0607_PC26.md"
 ],
 [
  "\u80cc\u666f\u3000\u666e\u901a\u65e7\u5de5\u7a0b C5045",
  "cl1332_mtr_nuplan_118/exec/WALK_MTR_NUPLAN_DEV_SCORING_0607_20261225_r2.md"
 ],
 [
  "\u524d\u63d0 2 C5046",
  "cl1332_mtr_nuplan_118/exec/dev0607_gate26_pc01/prestart_admin_1228/admin_link.py"
 ],
 [
  "\u524d\u63d0 0 C5059",
  "cl1332_mtr_nuplan_118/primary_29a/env_29h/29i/records/receive_i.txt"
 ],
 [
  "\u524d\u63d0 0 C5303",
  "cl1332_mtr_nuplan_118/primary_29a/env_29h/29i/step0_c.py"
 ],
 [
  "\u524d\u63d0 0 C5304",
  "cl1332_mtr_nuplan_118/primary_29a/env_29h/29i/records/step0_c.txt"
 ],
 [
  "\u524d\u63d0 1 C5305",
  "cl1332_mtr_nuplan_118/primary_29a/env_29h/29i/records/return_paths_i.txt"
 ],
 [
  "\u524d\u63d0 0 C5310",
  "cl1332_mtr_nuplan_118/primary_29a/env_29h/29i/HANDOFF_P06_29I.md"
 ],
 [
  "\u524d\u63d0 0 C5311",
  "cl1332_mtr_nuplan_118/primary_29a/env_29h/29i/CLAIMS_HANDOFF_P06_29I.txt"
 ],
 [
  "\u524d\u63d0 1/2/3 C5312",
  "cl1332_mtr_nuplan_118/primary_29a/env_29h/29i/receive_c.py"
 ],
 [
  "\u524d\u63d0 1/2/3 C5313",
  "cl1332_mtr_nuplan_118/primary_29a/env_29h/29i/records/receive_c.txt"
 ],
 [
  "\u524d\u63d0 0 C4201",
  "cl131_post_seed2_tools/phase_b/ssh_log/12765_10.4.42.241/meta.json"
 ],
 [
  "\u524d\u63d0 0 C4275",
  "cl_mainline_coord_resume_20261226/takeover/P06_SOFTWARE_ORDER_29I_r2.md"
 ],
 [
  "\u524d\u63d0 0 C4301",
  "cl_mainline_coord_resume_20261226/takeover/records/receive29i_a.txt"
 ],
 [
  "\u524d\u63d0 0 C4330",
  "cl131_post_seed2_tools/phase_b/ssh_log/12768_10.4.42.241/meta.json"
 ],
 [
  "\u524d\u63d0 0 C4332",
  "cl131_post_seed2_tools/phase_b/ssh_log/12768_10.4.42.241/stdout.txt"
 ],
 [
  "\u524d\u63d0 0 C4349",
  "cl1332_mtr_nuplan_118/exec/site241/remote/d03_scoring_r3.sh"
 ],
 [
  "\u5de5\u5177\u30004 \u672c\u8f6e\u53ca\u524d\u65f6\u6bb5",
  "cl1332_mtr_nuplan_118/primary_29a/env_29h/29i/scan_c.py"
 ],
 [
  "\u5de5\u5177\u30004 \u672c\u8f6e\u53ca\u524d\u65f6\u6bb5",
  "cl1332_mtr_nuplan_118/primary_29a/env_29h/29i/records/scan_c.txt"
 ],
 [
  "\u5de5\u5177\u30004 \u672c\u8f6e\u53ca\u524d\u65f6\u6bb5",
  "cl1332_mtr_nuplan_118/primary_29a/env_29h/29i/HANDOFF_P06_COMPONENTS_29I.md"
 ],
 [
  "\u5de5\u5177\u30004 \u672c\u8f6e\u53ca\u524d\u65f6\u6bb5",
  "cl1332_mtr_nuplan_118/primary_29a/env_29h/29i/CLAIMS_HANDOFF_P06_COMPONENTS_29I.txt"
 ],
 [
  "\u5de5\u5177\u30004 \u672c\u8f6e\u53ca\u524d\u65f6\u6bb5",
  "cl1332_mtr_nuplan_118/primary_29a/env_29h/29i/scan_i.py"
 ],
 [
  "\u5de5\u5177\u30004 \u672c\u8f6e\u53ca\u524d\u65f6\u6bb5",
  "cl1332_mtr_nuplan_118/primary_29a/env_29h/29i/records/scan_i.txt"
 ],
 [
  "\u5de5\u5177\u3000\u6587\u8bc1",
  "cl958_reviewer_tools_v6/r3/gate_all.py"
 ],
 [
  "\u5de5\u5177\u3000\u5305\u88c5\u5668\u8bbe\u8ba1\u8ffd\u52a0\uff0c\u672a\u4f5c\u4e3a\u8bfb\u53d6\u6765\u6e90",
  "cl131_post_seed2_tools/phase_b/ssh_log/index.jsonl"
 ]
]
risk=re.compile(r'''(?i)(?:^|[\s"';&|])((?:Remove-Item|Move-Item|Clear-Content|Set-Content|Stop-Process|rm|rmdir|mv|del|kill|sudo|ssh|scp|curl|Invoke-WebRequest|git\s+(?:push|restore|reset|clean))\b)|\.(unlink|rmdir|remove|rename|kill|send_signal|rmtree)\s*\(|\*\*\* (Delete|Update) File:''')
def sha(x):return hashlib.sha256(x).hexdigest()
with (W/'records/scan_c.txt').open('x',encoding='utf-8') as fo,src.open('rb') as f,mmap.mmap(f.fileno(),0,access=mmap.ACCESS_READ) as m:
    def log(*x):print(*x,file=fo,flush=True)
    def pin():
        me=sha(Path(__file__).read_bytes())
        log('self observed',me,'expected',sys.argv[1])
        if me!=sys.argv[1]:raise SystemExit('scanner')
    pin()
    start=m.find(b'P06_COMPONENTS_29I.md')
    log('source',src,'from P06_COMPONENTS_29I.md',start,'to snapshot length',len(m))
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
    for label,command,directory in [["C5300","python -B cl131_post_seed2_tools\\phase_b\\ssh_log.py 10.4.42.241 --script cl1332_mtr_nuplan_118\\primary_29a\\env_29h\\29i\\P06_PATHS_MANIFEST_29I.sh --timeout 90","cl131_post_seed2_tools/phase_b/ssh_log/12771_10.4.42.241"]]:
        log("T5 PC actual command",label,command)
        where=W.parents[3]/directory
        for name in ("request.txt","stdout.txt","stderr.txt","meta.json"):
            buf=(where/name).read_bytes()
            total=len(buf.splitlines())
            log("receipt", directory+"/"+name,'lines',("1-"+str(total)) if total else "empty",'sha256',sha(buf))
            if name=="meta.json":
                rec=json.loads(buf)
                log('observed',rec['n'],rec['start'],rec['end'],'rc',rec['rc'])
    log('PC local via python -IB -X utf8 SCRIPT SELF_SHA: step0_c, receive_c, scan_c. Gate on prior HANDOFF_P06_29I closes earlier scope only. Prior raw receipts already listed in records/scan_i.txt.')
    log('PowerShell Get-Content and Select-String only for named ordinary programs and records. Get-FileHash and apply_patch for local additions. Bound tools read dependencies directly, log names used solely for call numbering. Live call writes local request.txt with CRLF. Transport uses original LF bytes.')
    log('Assigned order only: one live administrative command, no directory creation or application calls. Manual rows include prior metadata checks as direct pins only. No other host action, log contents or dataset reads.')
    log('No dynamic expansion or child tracing. After this snapshot only use local records to prepare, gate and report the handoff.')
    pin()
print('v4 29I components scan snapshot')

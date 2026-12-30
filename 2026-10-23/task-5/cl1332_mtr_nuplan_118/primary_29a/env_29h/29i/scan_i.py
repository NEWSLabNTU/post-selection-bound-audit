"""v4 C, 29I P06. Own session plus exact two original receipt line ranges only."""
import hashlib,json,mmap,re,sys
from pathlib import Path
W=Path(__file__).resolve().parent
src=Path('C:/Users/12254/.codex/sessions/2026/12/02/rollout-2026-12-02T23-07-11-01a2374b-9adf-7122-8e4f-82852e1ca366.jsonl')
manual=[
 [
  "\u524d\u63d0 0/1/2 C5000",
  "cl_mainline_coord_resume_20261226/takeover/RESUME_PRIMARY_29I_r2.md"
 ],
 [
  "\u524d\u63d0 0/1/2 C5001",
  "cl_mainline_coord_resume_20261226/takeover/CLAIMS_RESUME_PRIMARY_29I_r2.txt"
 ],
 [
  "\u524d\u63d0 0/1/2 C1800",
  "cl635_skills_release_active/DISPATCH_CHECK_DISCIPLINE_v4.md"
 ],
 [
  "\u524d\u63d0 0/1/2 C27",
  "cl_mainline_operations_20261222/REVIEW_RELEASE_07.tsv"
 ],
 [
  "\u524d\u63d0 0/1/2 C4802",
  "cl_mainline_coord_resume_20261226/takeover/records/owner_primary29h.json"
 ],
 [
  "\u524d\u63d0 0/1/2 C5002",
  "cl_mainline_coord_resume_20261226/takeover/records/owner_resume_29i.json"
 ],
 [
  "\u524d\u63d0 0/1/2 C4800",
  "cl_mainline_coord_resume_20261226/takeover/P09_P06_APPOINTMENTS_29H.md"
 ],
 [
  "\u524d\u63d0 0/1/2 C4801",
  "cl_mainline_coord_resume_20261226/takeover/CLAIMS_P09_P06_APPOINTMENTS_29H.txt"
 ],
 [
  "\u524d\u63d0 0/1/2 C5003",
  "cl1332_mtr_nuplan_118/primary_29a/env_29h/HANDOFF_P06_29H.md"
 ],
 [
  "\u524d\u63d0 0/1/2 C5004",
  "cl1332_mtr_nuplan_118/primary_29a/env_29h/CLAIMS_HANDOFF_P06_29H.txt"
 ],
 [
  "\u524d\u63d0 1 C4606",
  "cl1332_mtr_nuplan_118/primary_29a/collect_29f/disks06.py"
 ],
 [
  "\u524d\u63d0 2 C4607",
  "cl1332_mtr_nuplan_118/primary_29a/collect_29f/runtime06.py"
 ],
 [
  "\u524d\u63d0 1 C4406",
  "cl1332_mtr_nuplan_118/primary_29a/admin_29d/ADMIN06_29D.in.json"
 ],
 [
  "\u524d\u63d0 1 C4407",
  "cl1332_mtr_nuplan_118/primary_29a/admin_29d/receive06.py"
 ],
 [
  "\u524d\u63d0 2 C3201",
  "cl1332_mtr_nuplan_118/exec/dev0607_gate26_pc01/start_evidence_pc01/witness.py"
 ],
 [
  "\u524d\u63d0 0/1/2 C3323",
  "cl1332_mtr_nuplan_118/exec/dev0607_gate26_pc01/prestart_admin_1228/PREFLIGHT_241.in.json"
 ],
 [
  "\u524d\u63d0 0/1/2 C3206",
  "cl1332_mtr_nuplan_118/exec/dev0607_gate26_pc01/start_evidence_pc01/01_s06_f3.in"
 ],
 [
  "\u524d\u63d0 1/2 C4807",
  "cl1332_mtr_nuplan_118/primary_29a/env_29h/P06_ENV_29H.in.json"
 ],
 [
  "\u524d\u63d0 1/2 C4810",
  "cl1332_mtr_nuplan_118/primary_29a/env_29h/request_h_r2.py"
 ],
 [
  "\u524d\u63d0 1 C4811",
  "cl1332_mtr_nuplan_118/primary_29a/env_29h/parse_h.py"
 ],
 [
  "\u524d\u63d0 0/1/2 C4815",
  "cl1332_mtr_nuplan_118/primary_29a/env_29h/records/accept_h.txt"
 ],
 [
  "\u524d\u63d0 0/1/2 C4816",
  "cl1332_mtr_nuplan_118/primary_29a/env_29h/DELTA_AND_PORTS_P06_29H.txt"
 ],
 [
  "\u5de5\u5177\u3000\u81ea\u68c0\u6765\u6e90 C4817",
  "cl1332_mtr_nuplan_118/primary_29a/env_29h/scan_h29.py"
 ],
 [
  "\u524d\u63d0 0/1/2 C5005",
  "cl1332_mtr_nuplan_118/primary_29a/env_29h/29i/step0_i.py"
 ],
 [
  "\u524d\u63d0 0/1/2 C5006",
  "cl1332_mtr_nuplan_118/primary_29a/env_29h/29i/records/step0_i.txt"
 ],
 [
  "\u524d\u63d0 4 C5007",
  "cl1332_mtr_nuplan_118/primary_29a/env_29h/29i/records/first_helper.txt"
 ],
 [
  "\u524d\u63d0 4 C5008",
  "cl1332_mtr_nuplan_118/primary_29a/env_29h/29i/records/diagnose_helper.txt"
 ],
 [
  "\u524d\u63d0 4 C5009",
  "cl1332_mtr_nuplan_118/primary_29a/env_29h/29i/HELPER_DELTA.txt"
 ],
 [
  "\u524d\u63d0 1 C5010",
  "cl1332_mtr_nuplan_118/primary_29a/env_29h/29i/build_disks_i.py"
 ],
 [
  "\u524d\u63d0 1 C5011",
  "cl1332_mtr_nuplan_118/primary_29a/env_29h/29i/records/build_disks_i.txt"
 ],
 [
  "\u524d\u63d0 1 C5012",
  "cl1332_mtr_nuplan_118/primary_29a/env_29h/29i/P06_DISKS_29I.sh"
 ],
 [
  "\u524d\u63d0 2 C5013",
  "cl1332_mtr_nuplan_118/primary_29a/env_29h/29i/P06_SOFTWARE_29I.sh"
 ],
 [
  "\u524d\u63d0 0/1/2 C5014",
  "cl1332_mtr_nuplan_118/primary_29a/env_29h/29i/accept_i.py"
 ],
 [
  "\u524d\u63d0 0/1/2 C5015",
  "cl1332_mtr_nuplan_118/primary_29a/env_29h/29i/PLAN_P06_29I.md"
 ],
 [
  "\u524d\u63d0 0/1/2 C5016",
  "cl1332_mtr_nuplan_118/primary_29a/env_29h/29i/CLAIMS_PLAN_P06_29I.txt"
 ],
 [
  "\u524d\u63d0 0/1/2 C5017",
  "cl1332_mtr_nuplan_118/primary_29a/env_29h/29i/records/accept_i.txt"
 ],
 [
  "\u524d\u63d0 1 C5022",
  "cl1332_mtr_nuplan_118/primary_29a/env_29h/29i/step0_d.py"
 ],
 [
  "\u524d\u63d0 1 C5023",
  "cl1332_mtr_nuplan_118/primary_29a/env_29h/29i/records/step0_d.txt"
 ],
 [
  "\u524d\u63d0 1 C5024",
  "cl1332_mtr_nuplan_118/primary_29a/env_29h/29i/before_disk.py"
 ],
 [
  "\u524d\u63d0 1 C5025",
  "cl1332_mtr_nuplan_118/primary_29a/env_29h/29i/records/before_disk.txt"
 ],
 [
  "\u524d\u63d0 1 C5026",
  "cl1332_mtr_nuplan_118/primary_29a/env_29h/29i/records/return_disks_i.txt"
 ],
 [
  "\u524d\u63d0 2 C5033",
  "cl1332_mtr_nuplan_118/primary_29a/env_29h/29i/step0_s.py"
 ],
 [
  "\u524d\u63d0 2 C5034",
  "cl1332_mtr_nuplan_118/primary_29a/env_29h/29i/records/step0_s.txt"
 ],
 [
  "\u524d\u63d0 2 C5035",
  "cl1332_mtr_nuplan_118/primary_29a/env_29h/29i/records/return_software_i.txt"
 ],
 [
  "\u524d\u63d0 1/2 C5058",
  "cl1332_mtr_nuplan_118/primary_29a/env_29h/29i/receive_i.py"
 ],
 [
  "\u524d\u63d0 1/2 C5059",
  "cl1332_mtr_nuplan_118/primary_29a/env_29h/29i/records/receive_i.txt"
 ],
 [
  "\u524d\u63d0 3 C5060",
  "cl1332_mtr_nuplan_118/primary_29a/env_29h/29i/P06_PATHS_MANIFEST_29I.sh"
 ],
 [
  "\u524d\u63d0 3 C5061",
  "cl1332_mtr_nuplan_118/primary_29a/env_29h/29i/verify_paths_i.py"
 ],
 [
  "\u524d\u63d0 3 C5062",
  "cl1332_mtr_nuplan_118/primary_29a/env_29h/29i/PLAN_PATHS_29I.md"
 ],
 [
  "\u524d\u63d0 3 C5063",
  "cl1332_mtr_nuplan_118/primary_29a/env_29h/29i/CLAIMS_PLAN_PATHS_29I.txt"
 ],
 [
  "\u524d\u63d0 3 C5064",
  "cl1332_mtr_nuplan_118/primary_29a/env_29h/29i/records/verify_paths_i.txt"
 ],
 [
  "\u524d\u63d0 1 C5020",
  "cl_mainline_coord_resume_20261226/takeover/P06_DISKS_ORDER_29I_r6.md"
 ],
 [
  "\u524d\u63d0 1 C5021",
  "cl_mainline_coord_resume_20261226/takeover/CLAIMS_P06_DISKS_ORDER_29I_r6.txt"
 ],
 [
  "\u524d\u63d0 2 C5030",
  "cl_mainline_coord_resume_20261226/takeover/P06_SOFTWARE_ORDER_29I_r2.md"
 ],
 [
  "\u524d\u63d0 2 C5031",
  "cl_mainline_coord_resume_20261226/takeover/CLAIMS_P06_SOFTWARE_ORDER_29I_r2.txt"
 ],
 [
  "\u524d\u63d0 3 C5032",
  "cl_mainline_coord_resume_20261226/takeover/dep29i/records/dep.txt"
 ],
 [
  "\u524d\u63d0 1/2 C3895",
  "cl131_post_seed2_tools/phase_b/ssh_log.py"
 ],
 [
  "\u524d\u63d0 3 C5040",
  "cl1332_mtr_nuplan_118/exec/site241/remote/d03_scoring_r3.sh"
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
  "\u524d\u63d0 3 C5044",
  "cl1332_mtr_nuplan_118/exec/site241/make_deploy_r2.py"
 ],
 [
  "\u80cc\u666f\u3000\u524d\u4ef6\u666e\u901a\u7a3f\u4f4d\u7f6e C5045",
  "cl1332_mtr_nuplan_118/exec/WALK_MTR_NUPLAN_DEV_SCORING_0607_20261225_r2.md"
 ],
 [
  "\u524d\u63d0 1/2 C5046",
  "cl1332_mtr_nuplan_118/exec/dev0607_gate26_pc01/prestart_admin_1228/admin_link.py"
 ],
 [
  "\u524d\u63d0 1 C5050",
  "cl131_post_seed2_tools/phase_b/ssh_log/12766_10.4.42.241/request.txt"
 ],
 [
  "\u524d\u63d0 1 C5051",
  "cl131_post_seed2_tools/phase_b/ssh_log/12766_10.4.42.241/stdout.txt"
 ],
 [
  "\u524d\u63d0 1 C5052",
  "cl131_post_seed2_tools/phase_b/ssh_log/12766_10.4.42.241/stderr.txt"
 ],
 [
  "\u524d\u63d0 1 C5053",
  "cl131_post_seed2_tools/phase_b/ssh_log/12766_10.4.42.241/meta.json"
 ],
 [
  "\u524d\u63d0 2 C5054",
  "cl131_post_seed2_tools/phase_b/ssh_log/12768_10.4.42.241/request.txt"
 ],
 [
  "\u524d\u63d0 2 C5055",
  "cl131_post_seed2_tools/phase_b/ssh_log/12768_10.4.42.241/stdout.txt"
 ],
 [
  "\u524d\u63d0 2 C5056",
  "cl131_post_seed2_tools/phase_b/ssh_log/12768_10.4.42.241/stderr.txt"
 ],
 [
  "\u524d\u63d0 2 C5057",
  "cl131_post_seed2_tools/phase_b/ssh_log/12768_10.4.42.241/meta.json"
 ],
 [
  "\u524d\u63d0 0 C4201 \u6d3e\u5355\u7ed1\u5b9a",
  "cl131_post_seed2_tools/phase_b/ssh_log/12765_10.4.42.241/meta.json"
 ],
 [
  "\u524d\u63d0 0 C4232 \u6d3e\u5355\u7ed1\u5b9a",
  "cl_mainline_coord_resume_20261226/takeover/verify_p06_disks29i.py"
 ],
 [
  "\u524d\u63d0 0 C4233 \u6d3e\u5355\u7ed1\u5b9a",
  "cl_mainline_coord_resume_20261226/takeover/records/verify_p06_disks29i.txt"
 ],
 [
  "\u524d\u63d0 0 C4236 \u6d3e\u5355\u7ed1\u5b9a",
  "cl_mainline_coord_resume_20261226/takeover/records/hold_disks_order29i.txt"
 ],
 [
  "\u524d\u63d0 0 C4238 \u6d3e\u5355\u7ed1\u5b9a",
  "cl_mainline_coord_resume_20261226/takeover/records/hold_disks_order29i_r2.txt"
 ],
 [
  "\u524d\u63d0 0 C4242 \u6d3e\u5355\u7ed1\u5b9a",
  "cl_mainline_coord_resume_20261226/takeover/records/disks_order_rejections34.txt"
 ],
 [
  "\u524d\u63d0 0 C4063 \u6d3e\u5355\u7ed1\u5b9a",
  "cl_mainline_coord_resume_20261226/takeover/P06_REFERENCE_29H.json"
 ],
 [
  "\u524d\u63d0 0 C4269 \u6d3e\u5355\u7ed1\u5b9a",
  "cl_mainline_coord_resume_20261226/takeover/records/verify_p06_positions29i.txt"
 ],
 [
  "\u524d\u63d0 0 C4270 \u6d3e\u5355\u7ed1\u5b9a",
  "cl_mainline_coord_resume_20261226/takeover/records/positions_reason29i.txt"
 ],
 [
  "\u524d\u63d0 0 C4271 \u6d3e\u5355\u7ed1\u5b9a",
  "cl_mainline_coord_resume_20261226/takeover/verify_p06_positions29i_r2.py"
 ],
 [
  "\u524d\u63d0 0 C4272 \u6d3e\u5355\u7ed1\u5b9a",
  "cl_mainline_coord_resume_20261226/takeover/records/verify_p06_positions29i_r2.txt"
 ],
 [
  "\u524d\u63d0 0 C4274 \u6d3e\u5355\u7ed1\u5b9a",
  "cl_mainline_coord_resume_20261226/takeover/records/hold_positions29i.txt"
 ],
 [
  "\u5de5\u5177\u3000\u7b2c 07 \u7248",
  "C:/Users/12254/.codex/skills/research-core/SKILL.md"
 ],
 [
  "\u5de5\u5177\u3000\u7b2c 07 \u7248",
  "C:/Users/12254/.codex/skills/research-analysis/SKILL.md"
 ],
 [
  "\u5de5\u5177\u3000\u6587\u8bc1\u6307\u5f15",
  "cl635_skills_release_active/ENVIRONMENT.md"
 ],
 [
  "\u5de5\u5177\u3000\u6587\u8bc1",
  "cl958_reviewer_tools_v6/r3/gate_all.py"
 ],
 [
  "\u5de5\u5177\u3000\u539f SSH \u53e3\u6309\u8bbe\u8ba1\u8ffd\u52a0\uff0c\u975e\u8bfb\u6e90",
  "cl131_post_seed2_tools/phase_b/ssh_log/index.jsonl"
 ],
 [
  "\u5de5\u5177 4\u3000\u626b\u63cf\u53ca\u5feb\u7167\u540e\u4ea4\u4ef6",
  "cl1332_mtr_nuplan_118/primary_29a/env_29h/29i/scan_i.py"
 ],
 [
  "\u5de5\u5177 4\u3000\u626b\u63cf\u53ca\u5feb\u7167\u540e\u4ea4\u4ef6",
  "cl1332_mtr_nuplan_118/primary_29a/env_29h/29i/records/scan_i.txt"
 ],
 [
  "\u5de5\u5177 4\u3000\u626b\u63cf\u53ca\u5feb\u7167\u540e\u4ea4\u4ef6",
  "cl1332_mtr_nuplan_118/primary_29a/env_29h/29i/HANDOFF_P06_29I.md"
 ],
 [
  "\u5de5\u5177 4\u3000\u626b\u63cf\u53ca\u5feb\u7167\u540e\u4ea4\u4ef6",
  "cl1332_mtr_nuplan_118/primary_29a/env_29h/29i/CLAIMS_HANDOFF_P06_29I.txt"
 ]
]
risk=re.compile(r'''(?i)(?:^|[\s"';&|])((?:Remove-Item|Move-Item|Clear-Content|Set-Content|Stop-Process|rm|rmdir|mv|del|kill|sudo|ssh|scp|curl|Invoke-WebRequest|git\s+(?:push|restore|reset|clean))\b)|\.(unlink|rmdir|remove|rename|kill|send_signal|rmtree)\s*\(|\*\*\* (Delete|Update) File:''')
def sha(x):return hashlib.sha256(x).hexdigest()
with (W/'records/scan_i.txt').open('x',encoding='utf-8') as fo,src.open('rb') as f,mmap.mmap(f.fileno(),0,access=mmap.ACCESS_READ) as m:
    def log(*x):print(*x,file=fo,flush=True)
    def pin():
        me=sha(Path(__file__).read_bytes())
        log('self observed',me,'expected',sys.argv[1])
        if me!=sys.argv[1]:raise SystemExit('scanner')
    pin()
    start=m.find(b'RESUME_PRIMARY_29I_r2')
    log('source',src,'from RESUME_PRIMARY_29I_r2',start,'to snapshot length',len(m))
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
    for label,command,directory in [["C5020","python -B cl131_post_seed2_tools\\phase_b\\ssh_log.py 10.4.42.241 --script cl1332_mtr_nuplan_118\\primary_29a\\env_29h\\29i\\P06_DISKS_29I.sh --timeout 90","cl131_post_seed2_tools/phase_b/ssh_log/12766_10.4.42.241"],["C5030","python -B cl131_post_seed2_tools\\phase_b\\ssh_log.py 10.4.42.241 --script cl1332_mtr_nuplan_118\\primary_29a\\env_29h\\29i\\P06_SOFTWARE_29I.sh --timeout 90","cl131_post_seed2_tools/phase_b/ssh_log/12768_10.4.42.241"]]:
        log("T5 PC actual command",label,command)
        where=W.parents[3]/directory
        for name in ("request.txt","stdout.txt","stderr.txt","meta.json"):
            buf=(where/name).read_bytes()
            total=len(buf.splitlines())
            log("receipt", directory+"/"+name,'lines',("1-"+str(total)) if total else "empty",'sha256',sha(buf))
            if name=="meta.json":
                rec=json.loads(buf)
                log('observed',rec['n'],rec['start'],rec['end'],'rc',rec['rc'])
    log('PC local scripts via python -IB -X utf8 SCRIPT SELF_SHA: step0_i, build_disks_i, accept_i, step0_d, before_disk, step0_s, receive_i, verify_paths_i, scan_i. Two planned checks additionally take filled PLAN_SHA and CLAIMS_SHA.')
    log('Read named local sources, documents and checksums. PowerShell Get-Content, Select-String on named source files only, Test-Path, Get-FileHash. Created work/records and new files, including two exclusive attempts, raw console notes, both original wrapper records. No task root traversal.')
    log('Live commands above use the assigned wrapper exclusively. Only the two actual calls, no writes on 241. Input to each equals LF bytes referenced by the accepted order. The wrapper writes request.txt as text (Windows CRLF); it submits the raw script.')
    log('Log names for numbering only. Prior 12765 meta was a digest binding of the same administrative orders. No other channel content. The wrapper implicitly appends the local index, unexamined. Both uses were individually assigned and released in this conversation.')
    log('Limit: no interactive server commands, dynamic input expansion or child tracing by scanner. The two actual commands and corresponding records above supplement the tool inputs. Bound review tools check their own dependencies by design.')
    log('Following snapshot only handoff, gate and local proof reads. Neither the draft paths/manifest request nor any repair is an issued command in this snapshot.')
    pin()
print('v4 29I scan snapshot')

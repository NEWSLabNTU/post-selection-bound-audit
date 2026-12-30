"""v4 C, 29L P06. This session only."""
import hashlib,json,mmap,re,sys
from pathlib import Path
W=Path(__file__).resolve().parent
src=Path('C:/Users/12254/.codex/sessions/2026/12/02/rollout-2026-12-02T23-07-11-01a2374b-9adf-7122-8e4f-82852e1ca366.jsonl')
manual=[
 [
  "\u524d\u63d0 0 C6600",
  "cl_mainline_coord_resume_20261226/takeover/P06_BASE_ONLY_29L.md"
 ],
 [
  "\u524d\u63d0 0 C6601",
  "cl_mainline_coord_resume_20261226/takeover/CLAIMS_P06_BASE_ONLY_29L.txt"
 ],
 [
  "\u80cc\u666f\u3000\u6d3e\u5355\u539f\u4ef6 C13",
  "cl_mainline_coord_resume_20261226/takeover/OWNER_1308_20261226.txt"
 ],
 [
  "\u80cc\u666f\u3000\u6d3e\u5355\u539f\u4ef6 C27",
  "cl_mainline_operations_20261222/REVIEW_RELEASE_07.tsv"
 ],
 [
  "\u80cc\u666f\u3000\u6d3e\u5355\u539f\u4ef6 C1800",
  "cl635_skills_release_active/DISPATCH_CHECK_DISCIPLINE_v4.md"
 ],
 [
  "\u524d\u63d0 1/2 C3895",
  "cl131_post_seed2_tools/phase_b/ssh_log.py"
 ],
 [
  "\u524d\u63d0 0 C4038",
  "cl_mainline_coord_resume_20261226/takeover/records/owner_primary29h.json"
 ],
 [
  "\u80cc\u666f\u3000\u6d3e\u5355\u539f\u4ef6 C4201",
  "cl131_post_seed2_tools/phase_b/ssh_log/12765_10.4.42.241/meta.json"
 ],
 [
  "\u80cc\u666f\u3000\u6d3e\u5355\u539f\u4ef6 C4622",
  "cl_mainline_coord_resume_20261226/takeover/P06_VOLUME_ORDER_29J.md"
 ],
 [
  "\u80cc\u666f\u3000\u6d3e\u5355\u539f\u4ef6 C4756",
  "cl_mainline_coord_resume_20261226/takeover/P12_AB_WATCH_29K_r2.md"
 ],
 [
  "\u80cc\u666f\u3000\u6d3e\u5355\u539f\u4ef6 C5012",
  "cl_mainline_coord_resume_20261226/takeover/P12_ACTIVE_29K_r2.md"
 ],
 [
  "\u80cc\u666f\u3000\u6d3e\u5355\u539f\u4ef6 C5042",
  "cl_mainline_coord_resume_20261226/takeover/P06_P09_ORIGIN_29K.md"
 ],
 [
  "\u524d\u63d0 0 C5180",
  "cl1332_mtr_nuplan_118/primary_29a/env_29h/29i/29k/HANDOFF_P06_29K.md"
 ],
 [
  "\u524d\u63d0 0 C5181",
  "cl1332_mtr_nuplan_118/primary_29a/env_29h/29i/29k/CLAIMS_HANDOFF_P06_29K.txt"
 ],
 [
  "\u524d\u63d0 1/2 C5182",
  "cl1332_mtr_nuplan_118/primary_29a/env_29h/29i/29k/P06_BASE_29K.sh"
 ],
 [
  "\u524d\u63d0 0 C5186",
  "cl1332_mtr_nuplan_118/primary_29a/env_29h/29i/29k/records/accept29k.txt"
 ],
 [
  "\u80cc\u666f\u3000\u6d3e\u5355\u539f\u4ef6 C5188",
  "cl_mainline_coord_resume_20261226/takeover/verify_29l_base.py"
 ],
 [
  "\u524d\u63d0 0 C5189",
  "cl_mainline_coord_resume_20261226/takeover/records/verify_29l_base.txt"
 ],
 [
  "\u80cc\u666f\u3000\u6d3e\u5355\u539f\u4ef6 C6401",
  "cl_mainline_coord_resume_20261226/takeover/CLAIMS_P06_P09_ORIGIN_29K.txt"
 ],
 [
  "\u5de5\u5177\u30000/1 C6412",
  "cl1332_mtr_nuplan_118/primary_29a/env_29h/29i/29k/accept29k.py"
 ],
 [
  "\u524d\u63d0 0 C6413",
  "cl1332_mtr_nuplan_118/primary_29a/env_29h/29i/29k/PLAN_29K.md"
 ],
 [
  "\u524d\u63d0 0 C6414",
  "cl1332_mtr_nuplan_118/primary_29a/env_29h/29i/29k/CLAIMS_PLAN_29K.txt"
 ],
 [
  "\u5de5\u5177\u30000/1 C6602",
  "cl1332_mtr_nuplan_118/primary_29a/env_29h/29i/29k/step0_29l.py"
 ],
 [
  "\u524d\u63d0 0 C6603",
  "cl1332_mtr_nuplan_118/primary_29a/env_29h/29i/29k/records/step0_29l.txt"
 ],
 [
  "\u5de5\u5177\u30000/1 C6604",
  "cl1332_mtr_nuplan_118/primary_29a/env_29h/29i/29k/preflight_29l.py"
 ],
 [
  "\u5de5\u5177\u30000/1 C6605",
  "cl1332_mtr_nuplan_118/primary_29a/env_29h/29i/29k/records/preflight_origin_29l.txt"
 ],
 [
  "\u5de5\u5177\u30000/1 C6606",
  "cl1332_mtr_nuplan_118/primary_29a/env_29h/29i/29k/preflight_29l_b.py"
 ],
 [
  "\u524d\u63d0 0 C6607",
  "cl1332_mtr_nuplan_118/primary_29a/env_29h/29i/29k/records/preflight_29l.txt"
 ],
 [
  "\u524d\u63d0 1/2 C6608",
  "cl1332_mtr_nuplan_118/primary_29a/env_29h/29i/29k/records/return_29l.txt"
 ],
 [
  "\u524d\u63d0 1/2 C6610",
  "cl131_post_seed2_tools/phase_b/ssh_log/12803_10.4.42.241/request.txt"
 ],
 [
  "\u524d\u63d0 1/2 C6611",
  "cl131_post_seed2_tools/phase_b/ssh_log/12803_10.4.42.241/stdout.txt"
 ],
 [
  "\u524d\u63d0 1/2 C6612",
  "cl131_post_seed2_tools/phase_b/ssh_log/12803_10.4.42.241/stderr.txt"
 ],
 [
  "\u524d\u63d0 1/2 C6613",
  "cl131_post_seed2_tools/phase_b/ssh_log/12803_10.4.42.241/meta.json"
 ],
 [
  "\u5de5\u5177\u30000/1 C6609",
  "cl1332_mtr_nuplan_118/primary_29a/env_29h/29i/29k/check_29l.py"
 ],
 [
  "\u524d\u63d0 1/2 C6614",
  "cl1332_mtr_nuplan_118/primary_29a/env_29h/29i/29k/records/check_29l.txt"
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
  "\u5de5\u5177\u3000\u626b\u63cf",
  "cl1332_mtr_nuplan_118/primary_29a/env_29h/29i/29k/scan_29l.py"
 ],
 [
  "\u524d\u63d0 3 \u626b\u63cf\u8f93\u51fa",
  "cl1332_mtr_nuplan_118/primary_29a/env_29h/29i/29k/records/scan_29l.txt"
 ],
 [
  "\u5de5\u5177\u3000\u5f85\u4ea4",
  "cl1332_mtr_nuplan_118/primary_29a/env_29h/29i/29k/HANDOFF_P06_BASE_29L.md"
 ],
 [
  "\u5de5\u5177\u3000\u5f85\u4ea4\u56de\u6267",
  "cl1332_mtr_nuplan_118/primary_29a/env_29h/29i/29k/CLAIMS_HANDOFF_P06_BASE_29L.txt"
 ]
]
risk=re.compile(r'''(?i)(?:^|[\s"';&|])((?:Remove-Item|Move-Item|Clear-Content|Set-Content|Stop-Process|rm|rmdir|mv|del|kill|sudo|ssh|scp|curl|Invoke-WebRequest|git\s+(?:push|restore|reset|clean))\b)|\.(unlink|rmdir|remove|rename|kill|send_signal|rmtree)\s*\(|\*\*\* (Delete|Update) File:''')
def sha(x):return hashlib.sha256(x).hexdigest()
with (W/'records/scan_29l.txt').open('x',encoding='utf-8') as fo,src.open('rb') as f,mmap.mmap(f.fileno(),0,access=mmap.ACCESS_READ) as m:
    def log(*x):print(*x,file=fo,flush=True)
    def pin():
        me=sha(Path(__file__).read_bytes())
        log('self observed',me,'expected',sys.argv[1])
        if me!=sys.argv[1]:raise SystemExit('scanner')
    pin()
    start=m.find(b'P06_BASE_ONLY_29L.md')
    log('source',src,'from P06_BASE_ONLY_29L.md',start,'to snapshot length',len(m))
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
        if 'ssh_log.py' in body and ('tools.exec_command(' in body or 'require_escalated' in body):
            log('wrapper literal',pos,'direct command',bool(re.search(r'cmd:\s*["\x27]python -B cl131_post_seed2_tools/phase_b/ssh_log.py',body)))
        hits=[z.group().strip() for z in risk.finditer(body)]
        if hits:
            flags.append(pos)
            for z in risk.finditer(body):log('literal',pos,repr(body[max(0,z.start()-24):z.end()+29]))
        log('call',pos,a.get('timestamp'),e.get('name'),e.get('call_id'),sha(body.encode()),'lex',hits,'ops',re.findall(r"(?:eval\(load\(['\"]([a-z0-9_]+)['\"]\)\)|tools\.([a-z_]+))",body)[:12])
    log('call count',len(calls),'lexical flags by byte offset',flags)
    log('First basename mention in active response items including source literals, not OS open tracing. Manual role map supplements generated references and dynamically composed paths.')
    for j,(role,path) in enumerate(manual):log(role,path,'mention',seen[j] if seen[j] else 'manual')
    log('Manual: single previously authorized wrapper invocation. Launch reference in records/return_29l.txt, command on line 2 and status on line 3.')
    log('PC 29L only. Commands: Get-Content, Get-FileHash, apply_patch adds, Python -IB -X utf8 with self hash for step0_29l, preflight_29l_b, check_29l and this scanner. First preflight draft never executed.')
    log('Observed from 12803 meta only. Wrapper created local numbered records and appends index.jsonl by design. No index contents read. C4201 hash only as named by the order.')
    log('Provisional wrapper number only from directory names. Own session used for duplication review. Reviewed skills, earlier ordinary source and tools reused in memory.')
    log('One submitted command:',(W/'records/return_29l.txt').read_text(encoding='utf8').splitlines()[1])
    for role,path in manual:
        if '/12803_10.4.42.241/' in path:
            data=(W.parents[4]/path).read_bytes()
            log('original',path,'lines',('1-'+str(len(data.splitlines()))) if data else 'empty','sha',sha(data))
            if path.endswith('/meta.json'):
                entry=json.loads(data)
                log('observed',entry['n'],entry['start'],entry['end'],'rc',entry['rc'])
    log('Supplement after scan: readback, writing handoff, local gate and hash checks. Dynamic tool paths and nested reads use source and tool list above. No further station requests.')
    pin()
print('29L current task local scan.')

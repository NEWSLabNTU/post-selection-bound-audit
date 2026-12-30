"""v4 C, scan_adapter. This session only."""
import hashlib,json,mmap,re,sys
from pathlib import Path
W=Path(__file__).resolve().parent
src=Path('C:/Users/12254/.codex/sessions/2026/12/02/rollout-2026-12-02T23-07-11-01a2374b-9adf-7122-8e4f-82852e1ca366.jsonl')
manual=[
 [
  "\u524d\u63d0 0 C7400",
  "cl_mainline_coord_resume_20261226/takeover/DISPATCH_DEV08_ADAPTER_29M.md"
 ],
 [
  "\u524d\u63d0 0 C7401",
  "cl_mainline_coord_resume_20261226/takeover/CLAIMS_DISPATCH_DEV08_ADAPTER_29M.txt"
 ],
 [
  "\u5de5\u5177 C7402",
  "cl1332_mtr_nuplan_118/dev08_29m/step0_adapter29m.py"
 ],
 [
  "\u524d\u63d0 0 C7403",
  "cl1332_mtr_nuplan_118/dev08_29m/records/step0_adapter29m.txt"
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
  "\u524d\u63d0 1/2 C5520",
  "cl_mainline_mtr_nuplan_heldout_20261225/DECISION_MTR_NUPLAN08_AND_HELDOUT_PATH_20261229.md"
 ],
 [
  "\u524d\u63d0 1/2 C5525",
  "cl_mainline_coord_resume_20261226/takeover/OWNER_MTR_08_SIGN_29M.txt"
 ],
 [
  "\u524d\u63d0 0 C5526",
  "cl_mainline_coord_resume_20261226/takeover/DISPATCH_MTR_08_HELDOUT_29M.md"
 ],
 [
  "\u524d\u63d0 1/2 C5656",
  "cl1332_mtr_nuplan_118/dev08_29m/ORDER_08.in.json"
 ],
 [
  "\u524d\u63d0 1/2 C5657",
  "cl1332_mtr_nuplan_118/dev08_29m/PACKING_08.in.json"
 ],
 [
  "\u524d\u63d0 0 C5680",
  "cl1332_mtr_nuplan_118/dev08_29m/HANDOFF_DEV08_29M.md"
 ],
 [
  "\u524d\u63d0 0 C5681",
  "cl1332_mtr_nuplan_118/dev08_29m/CLAIMS_HANDOFF_DEV08_29M.txt"
 ],
 [
  "\u524d\u63d0 1/2 C5682",
  "cl1332_mtr_nuplan_118/dev08_29m/REQUEST_DEV08_F3_29M.md"
 ],
 [
  "\u524d\u63d0 1/2 C5683",
  "cl1332_mtr_nuplan_118/dev08_29m/CLAIMS_REQUEST_DEV08_F3_29M.txt"
 ],
 [
  "\u524d\u63d0 1/2 C5684",
  "cl1332_mtr_nuplan_118/dev08_29m/REQUEST_DEV08_SCORE_29M.md"
 ],
 [
  "\u524d\u63d0 1/2 C5685",
  "cl1332_mtr_nuplan_118/dev08_29m/CLAIMS_REQUEST_DEV08_SCORE_29M.txt"
 ],
 [
  "\u524d\u63d0 0 C5687",
  "cl_mainline_coord_resume_20261226/takeover/records/accept_dev08_29m.txt"
 ],
 [
  "\u524d\u63d0 0 C7101",
  "cl_mainline_coord_resume_20261226/takeover/CLAIMS_DISPATCH_MTR_08_HELDOUT_29M.txt"
 ],
 [
  "\u524d\u63d0 1/2 C5521",
  "cl_mainline_mtr_nuplan_heldout_20261225/CLAIMS_DECISION_MTR_NUPLAN08_AND_HELDOUT_PATH_20261229_2.txt"
 ],
 [
  "\u524d\u63d0 0 \u65e2\u6709\u8f6f\u4ef6 C7122",
  "cl1332_mtr_nuplan_118/exec/dispositions/sign/check_signed.py"
 ],
 [
  "\u524d\u63d0 0 \u65e2\u6709\u8f6f\u4ef6 C7124",
  "cl1332_mtr_nuplan_118/exec/dispositions/sign/fill_signatures.py"
 ],
 [
  "\u524d\u63d0 1/2 C7134",
  "cl1332_mtr_nuplan_118/exec/scoring_prelaunch/r3/bundle_s06/candidate_01/scoring_entries.py"
 ],
 [
  "\u524d\u63d0 1/2 C7135",
  "cl1332_mtr_nuplan_118/exec/scoring_prelaunch/r3/bundle_s06/candidate_01/access_io.py"
 ],
 [
  "\u524d\u63d0 1/2 C7136",
  "cl1332_mtr_nuplan_118/exec/scoring_prelaunch/r3/bundle_s06/candidate_01/preconditions.py"
 ],
 [
  "\u524d\u63d0 1/2 C7137",
  "cl1332_mtr_nuplan_118/exec/scoring_prelaunch/r3/bundle_s06/candidate_01/packing_gate.py"
 ],
 [
  "\u524d\u63d0 1/2 C7138",
  "cl1332_mtr_nuplan_118/exec/scoring_prelaunch/r3/bundle_s06/candidate_01/order_gate.py"
 ],
 [
  "\u524d\u63d0 0 \u65e2\u6709\u8f6f\u4ef6 C7154",
  "cl1332_mtr_nuplan_118/dev08_29m/build_29m.py"
 ],
 [
  "\u524d\u63d0 0 \u65e2\u6709\u8f6f\u4ef6 C7155",
  "cl1332_mtr_nuplan_118/dev08_29m/readback_29m.py"
 ],
 [
  "\u524d\u63d0 1/2 C7162",
  "cl1332_mtr_nuplan_118/dev08_29m/RECORD_DEV08_29M.txt"
 ],
 [
  "\u524d\u63d0 0 C7166",
  "cl1332_mtr_nuplan_118/dev08_29m/records/readback_29m.txt"
 ],
 [
  "\u5de5\u5177 C7404",
  "cl1332_mtr_nuplan_118/dev08_adapter_29m/basis_adapter.py"
 ],
 [
  "\u524d\u63d0 0 C7405",
  "cl1332_mtr_nuplan_118/dev08_adapter_29m/records/basis_adapter.txt"
 ],
 [
  "\u524d\u63d0 1/2 C7406",
  "cl1332_mtr_nuplan_118/dev08_adapter_29m/adapter08.py"
 ],
 [
  "\u5de5\u5177 C7407",
  "cl1332_mtr_nuplan_118/dev08_adapter_29m/accept_adapter.py"
 ],
 [
  "\u524d\u63d0 1/2 C7408",
  "cl1332_mtr_nuplan_118/dev08_adapter_29m/PLAN_ADAPTER_29M.md"
 ],
 [
  "\u524d\u63d0 1/2 C7409",
  "cl1332_mtr_nuplan_118/dev08_adapter_29m/CLAIMS_PLAN_ADAPTER_29M.txt"
 ],
 [
  "\u524d\u63d0 1/2 C7410",
  "cl1332_mtr_nuplan_118/dev08_adapter_29m/records/accept_adapter.txt"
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
  "cl1332_mtr_nuplan_118/dev08_adapter_29m/scan_adapter.py"
 ],
 [
  "\u524d\u63d0 3 \u626b\u63cf\u539f\u4ef6",
  "cl1332_mtr_nuplan_118/dev08_adapter_29m/records/scan_adapter.txt"
 ],
 [
  "\u5de5\u5177 \u9884\u5217\u4ea4\u63a5",
  "cl1332_mtr_nuplan_118/dev08_adapter_29m/HANDOFF_ADAPTER_29M.md"
 ],
 [
  "\u5de5\u5177 \u9884\u5217\u56de\u6267",
  "cl1332_mtr_nuplan_118/dev08_adapter_29m/CLAIMS_HANDOFF_ADAPTER_29M.txt"
 ]
]
risk=re.compile(r'''(?i)(?:^|[\s"';&|])((?:Remove-Item|Move-Item|Clear-Content|Set-Content|Stop-Process|rm|rmdir|mv|del|kill|sudo|ssh|scp|curl|Invoke-WebRequest|git\s+(?:push|restore|reset|clean))\b)|\.(unlink|rmdir|remove|rename|kill|send_signal|rmtree)\s*\(|\*\*\* (Delete|Update) File:''')
def sha(x):return hashlib.sha256(x).hexdigest()
with (W/'records/scan_adapter.txt').open('x',encoding='utf-8') as fo,src.open('rb') as f,mmap.mmap(f.fileno(),0,access=mmap.ACCESS_READ) as m:
    def log(*x):print(*x,file=fo,flush=True)
    def pin():
        me=sha(Path(__file__).read_bytes())
        log('self observed',me,'expected',sys.argv[1])
        if me!=sys.argv[1]:raise SystemExit('scanner')
    pin()
    start=m.find(b'DISPATCH_DEV08_ADAPTER_29M.md')
    log('source',src,'from DISPATCH_DEV08_ADAPTER_29M.md',start,'to snapshot length',len(m))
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
    log("Manual: 29M adapter only. Before the order contents were available, step0_adapter29m.py and its own new output lived in dev08_29m. All subsequent new adapter work is in dev08_adapter_29m. No pre-existing file was replaced.")
    log("Manual: PC new files by apply_patch, named SHA256 and Get-Content, earlier named skill and source buffers, Python -IB -X utf8. step0_adapter29m, basis_adapter, accept_adapter and scan_adapter take their own hashes. accept_adapter also takes the two plan hashes. Bound gate_all.py uses its designed dependency checks.")
    log("Manual: No station calls or SSH records for this order. No study, storage, ledger, label, access or log entry invoked. In-memory projected parents stay synthetic, and the three named validation functions alone run from pinned ordinary source.")
    log("Manual: After snapshot only receipt readback, local handoff, claims check and digests. No retries or new grants.")
    pin()
print('local scan.')

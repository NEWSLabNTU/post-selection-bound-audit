"""v4 C, stop notice only. Read only this NM Codex session, never any task files."""
import hashlib,json,mmap,re,sys
from pathlib import Path
W=Path(__file__).resolve().parent
src=Path('C:/Users/12254/.codex/sessions/2026/12/02/rollout-2026-12-02T23-07-11-01a2374b-9adf-7122-8e4f-82852e1ca366.jsonl')
manual=[
 [
  "\u524d\u63d0 0",
  "cl_mainline_coord_resume_20261226/takeover/DISPATCH_AUX_28I.md"
 ],
 [
  "\u524d\u63d0 0",
  "cl_mainline_coord_resume_20261226/takeover/CLAIMS_DISPATCH_AUX_28I.txt"
 ],
 [
  "\u524d\u63d0 0",
  "cl_mainline_coord_resume_20261226/takeover/RECEIPT_AUX_28H_r2.md"
 ],
 [
  "\u524d\u63d0 0",
  "cl_mainline_coord_resume_20261226/takeover/CLAIMS_RECEIPT_AUX_28H_r2.txt"
 ],
 [
  "\u524d\u63d0 0",
  "cl_mainline_coord_resume_20261226/takeover/AUX_BOARD_20261228_r11.html"
 ],
 [
  "\u524d\u63d0 0",
  "cl_mainline_coord_resume_20261226/takeover/OWNER_1308_20261226.txt"
 ],
 [
  "\u524d\u63d0 0",
  "cl_mainline_operations_20261222/REVIEW_RELEASE_07.tsv"
 ],
 [
  "\u524d\u63d0 0",
  "cl635_skills_release_active/DISPATCH_CHECK_DISCIPLINE_v4.md"
 ],
 [
  "\u524d\u63d0 0",
  "cl_mainline_coord_resume_20261226/takeover/records/owner_aux_28i.json"
 ],
 [
  "\u524d\u63d0 A04",
  "cl1332_mtr_nuplan_118/range_a04_28d/HANDOFF_NM_A04_28D.md"
 ],
 [
  "\u524d\u63d0 A04",
  "cl1332_mtr_nuplan_118/range_a04_28d/CLAIMS_HANDOFF_NM_A04_28D.txt"
 ],
 [
  "\u524d\u63d0 A04",
  "cl1332_mtr_nuplan_118/range_a04_28h/HANDOFF_NM_A04_28H.md"
 ],
 [
  "\u524d\u63d0 A04",
  "cl1332_mtr_nuplan_118/range_a04_28h/CLAIMS_HANDOFF_NM_A04_28H.txt"
 ],
 [
  "\u5de5\u5177",
  "C:/Users/12254/.codex/skills/research-core/SKILL.md"
 ],
 [
  "\u5de5\u5177",
  "C:/Users/12254/.codex/skills/research-analysis/SKILL.md"
 ],
 [
  "\u524d\u63d0 A04",
  "cl829_mtr_formal_training_entry/exec/mtr_dev_input_20261212/DELIVERY_CL1017_20_DEV_INPUT_20261212.md"
 ],
 [
  "\u524d\u63d0 N10",
  "cl829_mtr_formal_training_entry/exec/mtr_noise_20261212/ACCEPTANCE_PLAN_NOISE.md"
 ],
 [
  "\u80cc\u666f",
  "cl829_mtr_formal_training_entry/exec/mtr_scoring_20261212/ACCEPTANCE_PLAN_SCORING.md"
 ],
 [
  "\u524d\u63d0 N08 N09",
  "cl1332_mtr_nuplan_118/exec/CLAIMS_REPORT_MTR_NUPLAN07_LEDGERS_118_20261224_r2.txt"
 ],
 [
  "\u524d\u63d0 N08 N09",
  "cl1332_mtr_nuplan_118/exec/CLAIMS_REPORT_MTR_NUPLAN08_LEDGERS_118_20261226_r2.txt"
 ],
 [
  "\u5de5\u5177",
  "cl635_skills_release_active/ENVIRONMENT.md"
 ],
 [
  "\u5de5\u5177",
  "cl958_reviewer_tools_v6/r3/README_v6.md"
 ],
 [
  "\u5de5\u5177",
  "cl958_reviewer_tools_v6/r3/gate_all.py"
 ],
 [
  "\u5de5\u5177",
  "cl958_reviewer_tools_v6/r3/commit_gate.py"
 ],
 [
  "\u5de5\u5177",
  "cl958_reviewer_tools_v6/r3/review_rules.py"
 ],
 [
  "\u524d\u63d0 0",
  "cl1332_mtr_nuplan_118/aux_28i/step0_i.py"
 ],
 [
  "\u524d\u63d0 0",
  "cl1332_mtr_nuplan_118/aux_28i/records/step0_i.txt"
 ],
 [
  "\u524d\u63d0 A04 N08 N09",
  "cl1332_mtr_nuplan_118/aux_28i/title_i.py"
 ],
 [
  "\u524d\u63d0 A04 N08 N09",
  "cl1332_mtr_nuplan_118/aux_28i/records/title_i.txt"
 ],
 [
  "\u524d\u63d0 A04 N08 N09",
  "cl1332_mtr_nuplan_118/aux_28i/admin_i.py"
 ],
 [
  "\u524d\u63d0 A04 N08 N09",
  "cl1332_mtr_nuplan_118/aux_28i/records/admin_i.txt"
 ],
 [
  "\u524d\u63d0 A04 N08 N09",
  "cl1332_mtr_nuplan_118/aux_28i/sources_i_02.py"
 ],
 [
  "\u524d\u63d0 A04 N08 N09",
  "cl1332_mtr_nuplan_118/aux_28i/records/sources_i.txt"
 ],
 [
  "\u524d\u63d0 A04 N08 N09",
  "cl1332_mtr_nuplan_118/aux_28i/binding_i.py"
 ],
 [
  "\u524d\u63d0 A04 N08 N09",
  "cl1332_mtr_nuplan_118/aux_28i/records/binding_i.txt"
 ],
 [
  "\u524d\u63d0 N10/\u505c\u6b62",
  "cl1332_mtr_nuplan_118/aux_28i/nm10_i.py"
 ],
 [
  "\u524d\u63d0 N10/\u505c\u6b62",
  "cl1332_mtr_nuplan_118/aux_28i/nm10_cases_i.py"
 ],
 [
  "\u524d\u63d0 N10/\u505c\u6b62",
  "cl1332_mtr_nuplan_118/aux_28i/PLAN_NM10_28I.md"
 ],
 [
  "\u524d\u63d0 N10/\u505c\u6b62",
  "cl1332_mtr_nuplan_118/aux_28i/CLAIMS_PLAN_NM10_28I.txt"
 ],
 [
  "\u5de5\u5177",
  "cl1332_mtr_nuplan_118/aux_28i/accept_i.py"
 ],
 [
  "\u5de5\u5177",
  "cl1332_mtr_nuplan_118/aux_28i/records/cases_design_i.txt"
 ],
 [
  "\u5de5\u5177",
  "cl1332_mtr_nuplan_118/aux_28i/records/display_01.js"
 ],
 [
  "\u5de5\u5177",
  "cl1332_mtr_nuplan_118/aux_28i/records/display_01.txt"
 ],
 [
  "\u5de5\u5177",
  "cl1332_mtr_nuplan_118/aux_28i/records/display_diag.js"
 ],
 [
  "\u5de5\u5177",
  "cl1332_mtr_nuplan_118/aux_28i/records/display_diag.txt"
 ],
 [
  "\u5de5\u5177",
  "cl1332_mtr_nuplan_118/aux_28i/records/display_note.txt"
 ],
 [
  "\u5de5\u5177",
  "cl1332_mtr_nuplan_118/aux_28i/display_02.js"
 ],
 [
  "\u5de5\u5177",
  "cl1332_mtr_nuplan_118/aux_28i/records/display_02.txt"
 ],
 [
  "\u5de5\u5177",
  "cl1332_mtr_nuplan_118/aux_28i/edit_diag_i.py"
 ],
 [
  "\u5de5\u5177",
  "cl1332_mtr_nuplan_118/aux_28i/records/edit_diag_i.txt"
 ],
 [
  "\u5de5\u5177",
  "cl1332_mtr_nuplan_118/aux_28i/edit_recover_i.py"
 ],
 [
  "\u5de5\u5177",
  "cl1332_mtr_nuplan_118/aux_28i/records/edit_note_i.txt"
 ],
 [
  "\u5de5\u5177",
  "cl1332_mtr_nuplan_118/aux_28i/records/edit_recover_i.txt"
 ],
 [
  "\u5de5\u5177",
  "cl1332_mtr_nuplan_118/aux_28i/records/edit_call_i.js.txt"
 ],
 [
  "\u5de5\u5177",
  "cl1332_mtr_nuplan_118/aux_28i/records/edit_i.diff"
 ],
 [
  "\u5de5\u5177",
  "cl1332_mtr_nuplan_118/aux_28i/scan_v4_i.py"
 ],
 [
  "\u5de5\u5177",
  "cl1332_mtr_nuplan_118/aux_28i/records/scan_v4_i_02.txt"
 ],
 [
  "\u5de5\u5177 \u4ec5\u8349\u7a3f \u672a\u8fd0\u884c",
  "cl1332_mtr_nuplan_118/aux_28i/scan_stop_i.py"
 ]
]
risk=re.compile(r'''(?i)(?:^|[\s"';&|])((?:Remove-Item|Move-Item|Clear-Content|Set-Content|Stop-Process|rm|rmdir|mv|del|kill|sudo|ssh|scp|curl|Invoke-WebRequest|git\s+(?:push|restore|reset|clean))\b)|\.(unlink|rmdir|remove|rename|kill|send_signal|rmtree)\s*\(|\*\*\* (Delete|Update) File:''')
def sha(x):return hashlib.sha256(x).hexdigest()
with (W/'records/scan_v4_i.txt').open('x',encoding='utf-8') as fo,src.open('rb') as f,mmap.mmap(f.fileno(),0,access=mmap.ACCESS_READ) as m:
    def log(*x):print(*x,file=fo,flush=True)
    def pin():
        me=sha(Path(__file__).read_bytes())
        log('self observed',me,'expected',sys.argv[1])
        if me!=sys.argv[1]:raise SystemExit('scanner')
    pin()
    start=m.find(b'DISPATCH_AUX_28I')
    log('source',src,'from DISPATCH_AUX_28I',start,'to snapshot length',len(m))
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
        log('call',pos,a.get('timestamp'),e.get('name'),e.get('call_id'),sha(body.encode()),'lex',hits)
    log('call count',len(calls),'lexical flags by byte offset',flags)
    log('First basename mention in active response items including source literals, not OS open tracing. Manual role map supplements generated references and dynamically composed paths.')
    for j,(role,path) in enumerate(manual):log(role,path,'mention',seen[j] if seen[j] else 'manual')
    log('No server or SSH action in this task. No claim on unobserved process state or a scientific outcome.')
    log('Local Python invocations: -IB -X utf8, script and pin. The V8 viewer restored ordinary uncached handoffs. Gate uses -B gate_all.py PLAN_NM10_28I.md --t5 ROOT --expect-sha DRAFT. First refusal retained, no execution of N10 checks.')
    log('Missing production-specific order and receipt evidence is unresolved within the administrative projection, not filesystem absence. No server commands or result files inspected. Does not trace library internals or calls after this snapshot.')
    pin()
print('v4 stop-record scan only')

"""v4 C, 29J P06. Own session and retained local diagnostics only."""
import hashlib,json,mmap,re,sys
from pathlib import Path
W=Path(__file__).resolve().parent
src=Path('C:/Users/12254/.codex/sessions/2026/12/02/rollout-2026-12-02T23-07-11-01a2374b-9adf-7122-8e4f-82852e1ca366.jsonl')
manual=[
 [
  "\u80cc\u666f C13",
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
  "\u524d\u63d0 2 C4038",
  "cl_mainline_coord_resume_20261226/takeover/records/owner_primary29h.json"
 ],
 [
  "\u524d\u63d0 0 C6000",
  "cl_mainline_coord_resume_20261226/takeover/P06_VOLUME_ORDER_29J.md"
 ],
 [
  "\u524d\u63d0 0 C6001",
  "cl_mainline_coord_resume_20261226/takeover/CLAIMS_P06_VOLUME_ORDER_29J.txt"
 ],
 [
  "\u524d\u63d0 0 C6008",
  "cl1332_mtr_nuplan_118/primary_29a/volume_29j/step0_volume.py"
 ],
 [
  "\u524d\u63d0 0 C6009",
  "cl1332_mtr_nuplan_118/primary_29a/volume_29j/records/step0_volume.txt"
 ],
 [
  "\u524d\u63d0 0 C6010",
  "cl1332_mtr_nuplan_118/primary_29a/volume_29j/records/BOUNDARY_29J.txt"
 ],
 [
  "\u524d\u63d0 0 C6013",
  "cl1332_mtr_nuplan_118/primary_29a/env_29h/29i/29j/source_29j.py"
 ],
 [
  "\u524d\u63d0 0 C6014",
  "cl1332_mtr_nuplan_118/primary_29a/env_29h/29i/29j/records/source_29j.txt"
 ],
 [
  "\u524d\u63d0 0 C6015",
  "cl1332_mtr_nuplan_118/primary_29a/env_29h/29i/29j/records/ORIGIN.txt"
 ],
 [
  "\u80cc\u666f C4557",
  "cl_mainline_coord_resume_20261226/takeover/records/owner_29j.json"
 ],
 [
  "\u80cc\u666f C4550",
  "cl_mainline_second_use_20261226/NOTE_TO_COORDINATOR_SUPP04_AND_SPEED_20261229.md"
 ],
 [
  "\u80cc\u666f C4490",
  "cl_mainline_coord_resume_20261226/takeover/DISPATCH_NUPLAN_DEV_FOUR_PREP_20261226.md"
 ],
 [
  "\u80cc\u666f C4496",
  "cl_mainline_coord_resume_20261226/takeover/NEXT_RUNTIME_PRIMARY_29I.md"
 ],
 [
  "\u524d\u63d0 1/2 C4610",
  "cl_mainline_coord_resume_20261226/takeover/budget29j/desk29j.py"
 ],
 [
  "\u80cc\u666f C4614",
  "cl_mainline_coord_resume_20261226/takeover/budget29j/records/first.txt"
 ],
 [
  "\u80cc\u666f C4616",
  "cl_mainline_coord_resume_20261226/takeover/budget29j/records/desk.diff"
 ],
 [
  "\u524d\u63d0 2 C4400",
  "cl1332_mtr_nuplan_118/exec/dev0607_gate26_pc01/HANDOFF_DEV0607_PC26.md"
 ],
 [
  "\u524d\u63d0 2 C6011",
  "cl1332_mtr_nuplan_118/primary_29a/HANDOFF_P06_29A_r2.md"
 ],
 [
  "\u80cc\u666f C6012",
  "cl1332_mtr_nuplan_118/primary_29a/CLAIMS_HANDOFF_P06_29A_r2.txt"
 ],
 [
  "\u524d\u63d0 1/2 C3322",
  "cl1332_mtr_nuplan_118/exec/dev0607_gate26_pc01/prestart_admin_1228/BINDINGS_0607.in.json"
 ],
 [
  "\u524d\u63d0 2 C3323",
  "cl1332_mtr_nuplan_118/exec/dev0607_gate26_pc01/prestart_admin_1228/PREFLIGHT_241.in.json"
 ],
 [
  "\u524d\u63d0 1/2 C3201",
  "cl1332_mtr_nuplan_118/exec/dev0607_gate26_pc01/start_evidence_pc01/witness.py"
 ],
 [
  "\u524d\u63d0 2 C4617",
  "cl1332_mtr_nuplan_118/primary_29a/env_29h/29i/outer_29i/HANDOFF_P06_OUTER_29I.md"
 ],
 [
  "\u524d\u63d0 2 C4618",
  "cl1332_mtr_nuplan_118/primary_29a/env_29h/29i/outer_29i/CLAIMS_HANDOFF_P06_OUTER_29I.txt"
 ],
 [
  "\u80cc\u666f C4567",
  "cl_mainline_coord_resume_20261226/takeover/records/verify_primary29j.txt"
 ],
 [
  "\u524d\u63d0 0 C4607",
  "cl1332_mtr_nuplan_118/primary_29a/collect_29f/runtime06.py"
 ],
 [
  "\u524d\u63d0 1/2 C4606",
  "cl1332_mtr_nuplan_118/primary_29a/collect_29f/disks06.py"
 ],
 [
  "\u524d\u63d0 1/2 C5046",
  "cl1332_mtr_nuplan_118/exec/dev0607_gate26_pc01/prestart_admin_1228/admin_link.py"
 ],
 [
  "\u524d\u63d0 1/2 C4493",
  "cl1332_mtr_nuplan_118/exec/dev0607_gate26_pc01/prepare.py"
 ],
 [
  "\u524d\u63d0 1/2 C4120",
  "cl1332_mtr_nuplan_118/primary_29a/entry29.py"
 ],
 [
  "\u524d\u63d0 1/2 C3206",
  "cl1332_mtr_nuplan_118/exec/dev0607_gate26_pc01/start_evidence_pc01/01_s06_f3.in"
 ],
 [
  "\u524d\u63d0 1/2 C3207",
  "cl1332_mtr_nuplan_118/exec/dev0607_gate26_pc01/start_evidence_pc01/02_s06_score.in"
 ],
 [
  "\u524d\u63d0 1/2 C3208",
  "cl1332_mtr_nuplan_118/exec/dev0607_gate26_pc01/start_evidence_pc01/03_s07_f3.in"
 ],
 [
  "\u524d\u63d0 1/2 C3209",
  "cl1332_mtr_nuplan_118/exec/dev0607_gate26_pc01/start_evidence_pc01/04_s07_score.in"
 ],
 [
  "\u524d\u63d0 1/2 C4231",
  "cl1332_mtr_nuplan_118/primary_29a/admin_29d/receive06.py"
 ],
 [
  "\u524d\u63d0 2 C6016",
  "cl1332_mtr_nuplan_118/primary_29a/env_29h/29i/29j/P06_FIRST_29J.md"
 ],
 [
  "\u524d\u63d0 2 C6017",
  "cl1332_mtr_nuplan_118/primary_29a/env_29h/29i/29j/CLAIMS_P06_FIRST_29J.txt"
 ],
 [
  "\u524d\u63d0 1/2 C6018",
  "cl1332_mtr_nuplan_118/primary_29a/env_29h/29i/29j/sources29j.py"
 ],
 [
  "\u524d\u63d0 1/2 C6019",
  "cl1332_mtr_nuplan_118/primary_29a/env_29h/29i/29j/volume29j.py"
 ],
 [
  "\u524d\u63d0 1/2 C6020",
  "cl1332_mtr_nuplan_118/primary_29a/env_29h/29i/29j/load29j.py"
 ],
 [
  "\u524d\u63d0 0 C6021",
  "cl1332_mtr_nuplan_118/primary_29a/env_29h/29i/29j/accept_29j.py"
 ],
 [
  "\u524d\u63d0 0 C6143",
  "cl1332_mtr_nuplan_118/primary_29a/env_29h/29i/29j/PLAN_29J.md"
 ],
 [
  "\u524d\u63d0 0 C6144",
  "cl1332_mtr_nuplan_118/primary_29a/env_29h/29i/29j/CLAIMS_PLAN_29J.txt"
 ],
 [
  "\u524d\u63d0 0 C6145",
  "cl1332_mtr_nuplan_118/primary_29a/env_29h/29i/29j/resume_step0.py"
 ],
 [
  "\u524d\u63d0 0 C6146",
  "cl1332_mtr_nuplan_118/primary_29a/env_29h/29i/29j/records/resume_step0.txt"
 ],
 [
  "\u524d\u63d0 0 C6022",
  "cl1332_mtr_nuplan_118/primary_29a/env_29h/29i/29j_r2/PLAN_29J.md"
 ],
 [
  "\u524d\u63d0 0 C6023",
  "cl1332_mtr_nuplan_118/primary_29a/env_29h/29i/29j_r2/CLAIMS_PLAN_29J.txt"
 ],
 [
  "\u524d\u63d0 0 C6147",
  "cl1332_mtr_nuplan_118/primary_29a/env_29h/29i/29j_r2/accept_29j.py"
 ],
 [
  "\u524d\u63d0 0 C6148",
  "cl1332_mtr_nuplan_118/primary_29a/env_29h/29i/29j/DELTA_PLAN_29J.txt"
 ],
 [
  "\u524d\u63d0 0 C6149",
  "cl1332_mtr_nuplan_118/primary_29a/env_29h/29i/29j_r2/records/ORIGIN.txt"
 ],
 [
  "\u524d\u63d0 0 C6150",
  "cl1332_mtr_nuplan_118/primary_29a/env_29h/29i/29j/diff_plan.py"
 ],
 [
  "\u524d\u63d0 0 C6151",
  "cl1332_mtr_nuplan_118/primary_29a/env_29h/29i/29j/records/diff_plan.txt"
 ],
 [
  "\u524d\u63d0 1/2 C6152",
  "cl1332_mtr_nuplan_118/primary_29a/env_29h/29i/29j_r2/records/accept_29j.txt"
 ],
 [
  "\u524d\u63d0 1/2 C6153",
  "cl1332_mtr_nuplan_118/primary_29a/env_29h/29i/29j/diag_case410.py"
 ],
 [
  "\u524d\u63d0 1/2 C6154",
  "cl1332_mtr_nuplan_118/primary_29a/env_29h/29i/29j/records/diag_case410.txt"
 ],
 [
  "\u80cc\u666f \u539f\u6e05\u5355\u53ca\u6458\u8981 C4406",
  "cl1332_mtr_nuplan_118/primary_29a/admin_29d/ADMIN06_29D.in.json"
 ],
 [
  "\u80cc\u666f \u539f\u6e05\u5355\u53ca\u6458\u8981 C4416",
  "cl1328_wf_origin/nuplan_service241_import_pc01/short01/request_r2.sh"
 ],
 [
  "\u80cc\u666f \u539f\u6e05\u5355\u53ca\u6458\u8981 C4477",
  "cl_mainline_coord_resume_20261226/takeover/records/accept_late29i.txt"
 ],
 [
  "\u80cc\u666f \u539f\u6e05\u5355\u53ca\u6458\u8981 C4494",
  "cl1332_mtr_nuplan_118/exec/dev0607_gate26_pc01/desk.py"
 ],
 [
  "\u80cc\u666f \u539f\u6e05\u5355\u53ca\u6458\u8981 C4530",
  "cl_mainline_coord_resume_20261226/takeover/P06_OUTER_ORDER_29I.md"
 ],
 [
  "\u80cc\u666f \u539f\u6e05\u5355\u53ca\u6458\u8981 C4611",
  "cl_mainline_coord_resume_20261226/takeover/budget29j/check29j.py"
 ],
 [
  "\u80cc\u666f \u539f\u6e05\u5355\u53ca\u6458\u8981 C4612",
  "cl_mainline_coord_resume_20261226/takeover/budget29j/PLAN.txt"
 ],
 [
  "\u80cc\u666f \u539f\u6e05\u5355\u53ca\u6458\u8981 C4807",
  "cl1332_mtr_nuplan_118/primary_29a/env_29h/P06_ENV_29H.in.json"
 ],
 [
  "\u80cc\u666f \u539f\u6e05\u5355\u53ca\u6458\u8981 C4810",
  "cl1332_mtr_nuplan_118/primary_29a/env_29h/request_h_r2.py"
 ],
 [
  "\u80cc\u666f \u539f\u6e05\u5355\u53ca\u6458\u8981 C4811",
  "cl1332_mtr_nuplan_118/primary_29a/env_29h/parse_h.py"
 ],
 [
  "\u80cc\u666f \u539f\u6e05\u5355\u53ca\u6458\u8981 C4816",
  "cl1332_mtr_nuplan_118/primary_29a/env_29h/DELTA_AND_PORTS_P06_29H.txt"
 ],
 [
  "\u80cc\u666f \u539f\u6e05\u5355\u53ca\u6458\u8981 C5809",
  "cl1332_mtr_nuplan_118/primary_29a/env_29h/29i/outer_29i/records/check_outer.txt"
 ],
 [
  "\u5de5\u5177 \u7b2c07\u7248",
  "C:/Users/12254/.codex/skills/research-core/SKILL.md"
 ],
 [
  "\u5de5\u5177 \u7b2c07\u7248",
  "C:/Users/12254/.codex/skills/research-analysis/SKILL.md"
 ],
 [
  "\u5de5\u5177 \u6587\u8bc1",
  "cl958_reviewer_tools_v6/r3/gate_all.py"
 ],
 [
  "\u5de5\u5177 \u672c\u4f1a\u8bdd\u8bb0\u5f55",
  "C:/Users/12254/.codex/sessions/2026/12/02/rollout-2026-12-02T23-07-11-01a2374b-9adf-7122-8e4f-82852e1ca366.jsonl"
 ],
 [
  "\u5de5\u5177 \u626b\u63cf\u4e0e\u6536\u5c3e",
  "cl1332_mtr_nuplan_118/primary_29a/env_29h/29i/29j/scan_29j.py"
 ],
 [
  "\u5de5\u5177 \u626b\u63cf\u4e0e\u6536\u5c3e",
  "cl1332_mtr_nuplan_118/primary_29a/env_29h/29i/29j/records/scan_29j.txt"
 ],
 [
  "\u5de5\u5177 \u626b\u63cf\u4e0e\u6536\u5c3e",
  "cl1332_mtr_nuplan_118/primary_29a/env_29h/29i/29j/STOP_P06_29J.md"
 ],
 [
  "\u5de5\u5177 \u626b\u63cf\u4e0e\u6536\u5c3e",
  "cl1332_mtr_nuplan_118/primary_29a/env_29h/29i/29j/CLAIMS_STOP_P06_29J.txt"
 ]
]
risk=re.compile(r'''(?i)(?:^|[\s"';&|])((?:Remove-Item|Move-Item|Clear-Content|Set-Content|Stop-Process|rm|rmdir|mv|del|kill|sudo|ssh|scp|curl|Invoke-WebRequest|git\s+(?:push|restore|reset|clean))\b)|\.(unlink|rmdir|remove|rename|kill|send_signal|rmtree)\s*\(|\*\*\* (Delete|Update) File:''')
def sha(x):return hashlib.sha256(x).hexdigest()
with (W/'records/scan_29j.txt').open('x',encoding='utf-8') as fo,src.open('rb') as f,mmap.mmap(f.fileno(),0,access=mmap.ACCESS_READ) as m:
    def log(*x):print(*x,file=fo,flush=True)
    def pin():
        me=sha(Path(__file__).read_bytes())
        log('self observed',me,'expected',sys.argv[1])
        if me!=sys.argv[1]:raise SystemExit('scanner')
    pin()
    start=m.find(b'P06_VOLUME_ORDER_29J.md')
    log('source',src,'from P06_VOLUME_ORDER_29J.md',start,'to snapshot length',len(m))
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
    log('Manual: Only local 29J. No remote operation, server command or new SSH line range.')
    log('PC: Get-Content read ordinary sources. Get-FileHash for pins. apply_patch adds files. python -B gate_all.py with input pins and adjacent claims. Bound programs use their own references.')
    log('PC: python -IB -X utf8 SCRIPT SHA, for step0_volume, source_29j, resume_step0, diff_plan, diag_case410 and this scanner.')
    log('PC: python -IB -X utf8',manual[[n for n,(tag,path) in enumerate(manual) if tag.endswith("C6147")][0]][1],
        '377b44e4ba52936118b9b4ddf22ffa59af5c4ad44a727d7a0d243732a0e902b0','969abd705467a44f14f7ee195b1dcef20c2785576f55d5f9133cc8b583e9e1a2','50628a4b4206b8b7e40b87d3fcd9215488d075406a97e9995edd49fe6162d5a7')
    log('Scan does not infer nested program reads, context reconstruction, or later actions. Manual rows cover the active JS helpers, original tool inputs and final gate, readback and hashes.')
    path=W.parent/'29j_r2'/'records'/'accept_29j.txt'
    body=path.read_bytes()
    log('first output observed',sha(body),'expected','fbe3ae620faf64435ee9ee78c05089714d062263599d71655e0e91df06633ee2')
    if sha(body)!='fbe3ae620faf64435ee9ee78c05089714d062263599d71655e0e91df06633ee2':raise SystemExit('retained output')
    records=body.decode('utf-8').splitlines()
    rows=[s for s in records if re.match(r'^R[1-9][.]',s)]
    log('retained printed cases',len(rows),'of planned',81,'not reached',81-len(rows))
    log('raw groups',[(k,sum(r.startswith(k+'.') for r in rows)) for k in ('R'+str(i) for i in range(1,10))])
    log('observations matching printed expectations',sum(v.partition(' expected ')[0]==v.partition(' expected ')[2] for v in (r.partition(' observed ')[2] for r in rows)))
    log('last raw line',records[-1])
    pin()
print('P06 29J session scan and retained output inventory only')

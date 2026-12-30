"""v4 C, 29J P06. Own session and retained local diagnostics only."""
import hashlib,json,mmap,re,sys
from pathlib import Path
W=Path(__file__).resolve().parent
src=Path('C:/Users/12254/.codex/sessions/2026/12/02/rollout-2026-12-02T23-07-11-01a2374b-9adf-7122-8e4f-82852e1ca366.jsonl')
manual=[
 [
  "\u524d\u63d0 0 C6157",
  "cl1332_mtr_nuplan_118/primary_29a/env_29h/29i/29j/records/JS_DRAFT_ERROR_29J.txt"
 ],
 [
  "\u524d\u63d0 0/3 C6155",
  "cl1332_mtr_nuplan_118/primary_29a/env_29h/29i/29j/scan_29j.py"
 ],
 [
  "\u524d\u63d0 0/3 C6156",
  "cl1332_mtr_nuplan_118/primary_29a/env_29h/29i/29j/records/scan_29j.txt"
 ],
 [
  "\u524d\u63d0 0 C6158",
  "cl1332_mtr_nuplan_118/primary_29a/env_29h/29i/29j/resume410.py"
 ],
 [
  "\u524d\u63d0 0 C6159",
  "cl1332_mtr_nuplan_118/primary_29a/env_29h/29i/29j/records/resume410.txt"
 ],
 [
  "\u524d\u63d0 0 C6160",
  "cl1332_mtr_nuplan_118/primary_29a/env_29h/29i/29j/DELTA_410_29J.txt"
 ],
 [
  "\u524d\u63d0 0 C6161",
  "cl1332_mtr_nuplan_118/primary_29a/env_29h/29i/29j_r3/accept_29j.py"
 ],
 [
  "\u524d\u63d0 0 C6162",
  "cl1332_mtr_nuplan_118/primary_29a/env_29h/29i/29j_r3/PLAN_29J.md"
 ],
 [
  "\u524d\u63d0 0 C6163",
  "cl1332_mtr_nuplan_118/primary_29a/env_29h/29i/29j_r3/CLAIMS_PLAN_29J.txt"
 ],
 [
  "\u524d\u63d0 0 C6164",
  "cl1332_mtr_nuplan_118/primary_29a/env_29h/29i/29j_r3/records/ORIGIN.txt"
 ],
 [
  "\u524d\u63d0 0 C6165",
  "cl1332_mtr_nuplan_118/primary_29a/env_29h/29i/29j/diff410.py"
 ],
 [
  "\u524d\u63d0 0 C6166",
  "cl1332_mtr_nuplan_118/primary_29a/env_29h/29i/29j/records/diff410.txt"
 ],
 [
  "\u524d\u63d0 1/2 C6167",
  "cl1332_mtr_nuplan_118/primary_29a/env_29h/29i/29j_r3/records/accept_29j.txt"
 ],
 [
  "\u5de5\u5177 \u626b\u63cf\u4e0e\u6536\u5c3e",
  "cl1332_mtr_nuplan_118/primary_29a/env_29h/29i/29j/scan_end29j.py"
 ],
 [
  "\u5de5\u5177 \u626b\u63cf\u4e0e\u6536\u5c3e",
  "cl1332_mtr_nuplan_118/primary_29a/env_29h/29i/29j/records/scan_end29j.txt"
 ],
 [
  "\u5de5\u5177 \u626b\u63cf\u4e0e\u6536\u5c3e",
  "cl1332_mtr_nuplan_118/primary_29a/env_29h/29i/29j/HANDOFF_P06_29J.md"
 ],
 [
  "\u5de5\u5177 \u626b\u63cf\u4e0e\u6536\u5c3e",
  "cl1332_mtr_nuplan_118/primary_29a/env_29h/29i/29j/CLAIMS_HANDOFF_P06_29J.txt"
 ]
]
risk=re.compile(r'''(?i)(?:^|[\s"';&|])((?:Remove-Item|Move-Item|Clear-Content|Set-Content|Stop-Process|rm|rmdir|mv|del|kill|sudo|ssh|scp|curl|Invoke-WebRequest|git\s+(?:push|restore|reset|clean))\b)|\.(unlink|rmdir|remove|rename|kill|send_signal|rmtree)\s*\(|\*\*\* (Delete|Update) File:''')
def sha(x):return hashlib.sha256(x).hexdigest()
with (W/'records/scan_end29j.txt').open('x',encoding='utf-8') as fo,src.open('rb') as f,mmap.mmap(f.fileno(),0,access=mmap.ACCESS_READ) as m:
    def log(*x):print(*x,file=fo,flush=True)
    def pin():
        me=sha(Path(__file__).read_bytes())
        log('self observed',me,'expected',sys.argv[1])
        if me!=sys.argv[1]:raise SystemExit('scanner')
    pin()
    start=200412587
    log('source',src,'from scan_29j.txt L2 end',start,'to snapshot length',len(m))
    log('Only response_item tool inputs, byte offsets, timestamps, call ids, SHA256 of input, lexical flags; no prior task or external sources.')
    if start>=len(m):raise SystemExit('anchor')
    m.seek(start)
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
            for z in risk.finditer(body):
                log('literal',pos,repr(body[max(0,z.start()-32):z.end()+38]))
        log('call',pos,a.get('timestamp'),e.get('name'),e.get('call_id'),sha(body.encode()),'lex',hits,'ops',re.findall(r"(?:eval\(load\(['\"]([a-z0-9_]+)['\"]\)\)|tools\.([a-z_]+))",body)[:12])
    log('call count',len(calls),'lexical flags by byte offset',flags)
    log('First basename mention in active response items including source literals, not OS open tracing. Manual role map supplements generated references and dynamically composed paths.')
    for j,(role,path) in enumerate(manual):log(role,path,'mention',seen[j] if seen[j] else 'manual')
    log('The section 0/1/2/3 role list continues the previous scan. STOP_P06_29J and adjacent claims were prospective names in that scan. The new order superseded that drafting step before either was drafted.')
    log('Manual local-only operations: Get-FileHash, Get-Content, JS source and line presentation, apply_patch add, python -B gate_all.py on r3 plan with adjacent CLAIMS. No deployment, new SSH call, remote log lines or process action.')
    log('Generation: source of 29j_r2 acceptance kept byte-identical to 29j. r3 generated by the single literal replacement in DELTA_410_29J.txt. Plan changed self-test path, digest and gate fill time. See diff410.txt.')
    log('PC: python -IB -X utf8 SCRIPT SHA for resume410.py, diff410.py and scan_end29j.py. No operational calls from the failed JS expression.')
    log('PC: python -IB -X utf8 cl1332_mtr_nuplan_118/primary_29a/env_29h/29i/29j_r3/accept_29j.py c7127bcd7d5bd1ade520b0080fc7fec5946bde8ec24a85afb3055b984342f723 88af1a7508d6310a1f66b705ba200bba5402600cc3a1bd89955596ed39139a43 8b71e002766ccd6fb638a9984d1079b892268d7643742709f42be249236c98ce')
    log('Manual after snapshot: read printed and cached records and ordinary pinned source text, add handoff, local hash, gate_all.py using bound programs and the listed files by design, adjacent claims and final hashes.')
    log('Incremental source before end is covered by scan_29j. No external log contents checked. Absence of independent live baseline = not supplied in this commission, no filesystem absence assertion.')
    for folder,pin0 in [('29j_r2','fbe3ae620faf64435ee9ee78c05089714d062263599d71655e0e91df06633ee2'),('29j_r3','79ce04d4628c44a2e080b362628203c34b284203e45653e2e1dc9beaba7486f3')]:
        data=(W.parent/folder/'records'/'accept_29j.txt').read_bytes()
        log('record',folder,'observed',sha(data),'expected',pin0)
        if sha(data)!=pin0:raise SystemExit('retention')
        rows=[r for r in data.decode().splitlines() if re.match(r'^R[1-9][.]',r)]
        if folder=='29j_r2':
            retained=rows
        else:
            log('printed first 42 unchanged observed',len(retained)==42 and rows[:42]==retained,'expected',True)
            if len(retained)!=42 or rows[:42]!=retained:raise SystemExit('prior')
            log('later printed cases',len(rows[42:]))
    pin()
print('29J session continuation, closed PC output inventory only')

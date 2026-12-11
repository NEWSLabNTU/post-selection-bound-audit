"""Codex-owned script/receipt scan; the full desktop transcript is not its input."""
import hashlib,json,re
from pathlib import Path
w=Path(__file__).parent
rows=[]
for p in sorted(w.rglob('*')):
    if not p.is_file() or p.suffix not in ('.py','.sh','.json','.jsonl','.txt','.md','.diff','.sqlite'):continue
    if 'indexes' in p.parts or p.name in ('source_inventory_241.txt','fetch_sample_241.txt','fetch_rehearsal_118.txt','collect_final_118.txt'):continue
    if p.name.startswith(('DELIVERY','CLAIMS_','premise_scan')):continue
    raw=p.read_bytes();role='tooling' if p.suffix in ('.py','.sh') else 'premise'
    matches=[]
    if p.suffix in ('.py','.sh'):
        for n,line in enumerate(raw.decode(errors='replace').splitlines(),1):
            if re.search(r'\b(sudo|kill|pkill|killall|rm|rmdir|Stop-Process|terminate|unlink)\b',line):matches.append(dict(line=n,text=line[:250]))
    rows.append(dict(path=str(p),role=role,sha256=hashlib.sha256(raw).hexdigest(),bytes=len(raw),command_matches=matches))
result=dict(scope='Task-private scripts and retained receipts, plus manually disclosed desktop tool calls. This is not a claim of full transcript coverage.',items=rows,manual_uncovered=['Initial T5 root rg traversal and shared-volume inventory denial are retained in the chat and covered by the two continuation rulings.','Desktop sandbox SSH/CIM permission denials preceded approved sandbox-external executions.','PC Stop-Process calls intentionally ended only identity-checked task-owned transfer Python/SSH processes. Exact identities are in interrupted_*_processes.json.','Read-only Get-Content/Get-FileHash/rg calls on named sources and the commit-gate tools are outside this file-content scan.','Final raw validation payloads/future values were not read into the chat. Source deserializations are accounted as builds.'])
(w/'records/premise_scan_r4.json').write_text(json.dumps(result,indent=2));print('SCANNED',len(rows),'SCRIPT_MATCHES',sum(len(r['command_matches']) for r in rows))

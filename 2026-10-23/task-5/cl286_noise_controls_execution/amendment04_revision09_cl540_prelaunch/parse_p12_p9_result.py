"""Summarize saved successful query only; no server access or re-comparison."""
from pathlib import Path
import hashlib,json,time
C=Path(__file__).resolve().parent;R=C/'records'
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
raw=R/'p12_p9_r1_query.stdout.txt';rows=[json.loads(l) for l in raw.read_text(encoding='utf-8').splitlines() if l.startswith('{')]
final=[r for r in rows if r.get('kind')=='FINAL_RESULT'];assert len(final)==1
v=final[0];exit_record=json.loads((R/'p12_p9_r1_query.exit.json').read_bytes());after=json.loads((R/'p12_p9_r1.after.json').read_bytes())
assert exit_record['rc']==0 and after['rc']==0 and after['unchanged'] and v['error'] is None
assert len(v['P12'])==6 and all(r['passed'] for r in v['P12'])
assert len(v['P9'])==3 and all(r['passed'] and len(r['comparisons'])==4 and all(c['equal'] for c in r['comparisons']) for r in v['P9'])
summary=dict(at=time.time(),passed=True,P12_cases=len(v['P12']),action_rows=sum(r['actions'] for r in v['P12']),window_rows=sum(r['windows'] for r in v['P12']),action_key_fields=sum(r['actions']*r['action_columns'] for r in v['P12']),window_metadata_fields=sum(r['windows']*r['window_metadata_columns'] for r in v['P12']),P9_comparisons=sum(len(r['comparisons']) for r in v['P9']),result=v,raw_path=str(raw),raw_sha256=sha(raw),script_sha256=sha(Path(__file__)))
with (R/'P12_P9_RESULT.json').open('x',encoding='utf-8') as f:json.dump(summary,f,indent=2)
print(json.dumps({k:v for k,v in summary.items() if k!='result'},ensure_ascii=False))

import json,hashlib
from pathlib import Path
w=Path(__file__).parent;t5=w.parents[3]
log=t5/'cl250_womd_eval_ledger_forward/WOMD_EVAL_TRUTH_ACCESS_LOG.md'
source=w/'records/transfer_streamed.txt'
events=[json.loads(x[7:]) for x in source.read_text().splitlines() if x.startswith('ACCESS ')]
assert [e['kind'] for e in events]==['start','end'] and events[-1]['stored_windows']==5858
before=log.read_bytes()
addition=('\n\n## NDPNet / DenseTNT native history and map streamed rebuild on 241\n\nBuild, not a read. Raw validation remains on 241. Native projection drops track, signal and timestamp future rows immediately after deserialization; prediction annotations are removed. Receipt SHA-256: '+hashlib.sha256(source.read_bytes()).hexdigest()+'\n\n```jsonl\n'+'\n'.join(json.dumps(e) for e in events)+'\n```\n').encode()
with log.open('ab') as f:f.write(addition)
after=log.read_bytes();assert after==before+addition
receipt=dict(prefix_sha256=hashlib.sha256(before).hexdigest(),suffix_sha256=hashlib.sha256(addition).hexdigest(),final_sha256=hashlib.sha256(after).hexdigest(),events=events)
(w/'records/access_append_stream.json').write_text(json.dumps(receipt,indent=2));print(json.dumps(receipt))


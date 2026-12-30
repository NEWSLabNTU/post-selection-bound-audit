"""Extract the coordinator message alone from this thread. No other conversation is read."""
from pathlib import Path
import sys,json
from itertools import islice
src=Path(sys.argv[1])
assert src.name=='rollout-2026-12-29T10-39-52-01a2bfab-1fae-7852-aa0e-9118b18f0710.jsonl'
with src.open('rb') as f:
    item=json.loads(next(islice(f,579,580)))
msg=item['payload']['output']
print('source',src,580,item['timestamp'],item['payload']['type'])
print('observed',msg.splitlines()[:3],'expected the 29J B3 coordinator delegation')
assert msg.startswith('<codex_delegation>') and '统筹已核首错，批准新工程版' in msg
with (Path(__file__).resolve().parent/'records/b3/authorization.txt').open('x',encoding='utf8',newline='\n') as fp:
    fp.write(msg)


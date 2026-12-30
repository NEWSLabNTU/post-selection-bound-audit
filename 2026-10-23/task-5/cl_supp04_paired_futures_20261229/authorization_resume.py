from pathlib import Path
import sys,json
from itertools import islice
src=Path(sys.argv[1])
assert src.name=='rollout-2026-12-29T10-39-52-01a2bfab-1fae-7852-aa0e-9118b18f0710.jsonl'
with src.open('rb') as f:item=json.loads(next(islice(f,870,871)))
out=Path(__file__).resolve().parent/'records/b3'
msg=item['payload']['output']
print('source',src,871,item['timestamp'],item['payload']['type'])
print('observed coordinator instruction',msg.startswith('<codex_delegation>') and '主线统筹确令。负责人刚明确' in msg,'expected True')
assert msg.startswith('<codex_delegation>') and '主线统筹确令。负责人刚明确' in msg
with (out/'resume.txt').open('x',encoding='utf8',newline='\n') as fp:fp.write(msg)


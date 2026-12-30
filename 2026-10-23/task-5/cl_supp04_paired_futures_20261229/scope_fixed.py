"""Check the current dispatch, the earlier four-world receipt and the narrow request recorded in this thread."""
from pathlib import Path
from itertools import islice
import json,sys,runpy
root=Path(__file__).resolve().parent
env=runpy.run_path(str(root/'intake.py'))
eq,sha,receipt=[env[n] for n in ('eq','sha','receipt')]
dest=root/'records'/'fixed'
dest.mkdir()
r=root/'HANDOFF_29J_B3_REMAINDER.md'
c=root/'CLAIMS_HANDOFF_29J_B3_REMAINDER.txt'
receipt(r,c)
eq('remainder',sha(r),'3958595382e44fff568119ae3ae11c18632629aeb0f34232d1592b8031415993')
eq('receipt',sha(c),'c87ad9cc0f3f4653499710c3bf7e2ea84ccefd419938b021d0016a3c7c70ceb5')
for line in r.read_text('utf8').splitlines():
    if ' | sha | ' in line:
        key,_,path,digest=line.split(' | ')
        eq(key+' '+path,sha(root.parent/path[3:]),digest)
src=Path(sys.argv[1])
eq('thread',src.name,'rollout-2026-12-29T10-39-52-01a2bfab-1fae-7852-aa0e-9118b18f0710.jsonl')
with src.open('rb') as fp:item=json.loads(next(islice(fp,1054,1055)))
msg=item['payload']['output']
print('thread line',1055,item['timestamp'])
eq('coordinator',msg.startswith('<codex_delegation>') and '<source_thread_id>01a278fd-4f4d-72d1-9018-7cd1f5bd5826</source_thread_id>' in msg,True)
eq('scope','新覆盖工程只补尚未触发的性质 48、49 的反例分支' in msg,True)
with (dest/'scope.txt').open('x',encoding='utf8',newline='\n') as fp:fp.write(msg)
print('scope sha',sha(dest/'scope.txt'))
print('STEP0 AND RECEIPT MATCH')

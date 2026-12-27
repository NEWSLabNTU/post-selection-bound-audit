"""Send the reviewed methods question once, retaining the exact response before parsing."""
from pathlib import Path
from datetime import datetime
import hashlib,json,os,httpx
d=Path(__file__).resolve().parent
sha=lambda x: hashlib.sha256(x).hexdigest()
data=(d/'REQUEST_CL1276.json').read_bytes()
q=(d/'QUESTION_CL1276.md').read_bytes()
assert sha(data)=='89d4497fc61b0372309d5efdb7161746af1a781c28525bb6e35fcb4bc11e5b58' and sha(q)=='880ff8a9424e1f504ad58ea596915f5333e5d3d5a6ef6699f23ae9164c65e70e'
payload=json.loads(data)
assert payload['messages']==[{'role':'user','content':q.decode('utf8')}]
def ts():return datetime.now().astimezone().isoformat()
def save(name,x):
    with (d/name).open('xb') as f:
        f.write(x); f.flush(); os.fsync(f.fileno())
def record(name,**kw):save(name,(json.dumps(kw,indent=2,ensure_ascii=False)+'\n').encode())
with httpx.Client(timeout=1100,follow_redirects=False) as client:
    req=client.build_request('POST','https://api.anthropic.com/v1/messages',headers={'Content-Type':'application/json','anthropic-version':'2023-06-01','x-api-key':os.environ['ANTHROPIC_API_KEY']},content=data)
    assert req.content==data
    record('PRE_SEND_CL1276.txt',time=ts(),question_sha256=sha(q),request_sha256=sha(data),model=payload['model'],limit=payload['max_tokens'])
    with (d/'REPLY_CL1276.sse').open('xb') as wire:
        r=client.send(req,stream=True)
        try:
            for x in r.iter_bytes():wire.write(x);wire.flush()
        finally:
            wire.flush();os.fsync(wire.fileno());r.close()
if r.status_code!=200:raise SystemExit('http '+str(r.status_code))
raw=(d/'REPLY_CL1276.sse').read_bytes()
stop=False;reason=model=None;parts={};closed=set()
for line in raw.splitlines():
    if not line.startswith(b'data:'): continue
    obj=json.loads(line[5:].strip())
    ev=obj['type']
    if ev=='message_start':model=obj['message']['model']
    if ev=='content_block_start' and obj['content_block']['type']=='text':parts[obj['index']]=[obj['content_block'].get('text','')]
    if ev=='content_block_delta' and obj['delta']['type']=='text_delta':parts[obj['index']].append(obj['delta']['text'])
    if ev=='content_block_stop': closed.add(obj['index'])
    if ev=='message_delta' and obj['delta'].get('stop_reason'):reason=obj['delta']['stop_reason']
    if ev=='error': raise SystemExit('stream error')
    if ev=='message_stop':stop=True
ans=''.join(''.join(parts[i]) for i in sorted(parts)).encode('utf8')
complete=bool(ans) and stop and reason=='end_turn' and set(parts)<=closed
record('RECEIPT_CL1276.txt',time=ts(),request=sha(data),response=sha(raw),text=sha(ans),complete=complete,model=model,reason=reason,text_blocks=sorted(parts))
if not complete:raise SystemExit('incomplete')
save('RAW_CL1276.md',ans)
print('complete',model,sha(ans))

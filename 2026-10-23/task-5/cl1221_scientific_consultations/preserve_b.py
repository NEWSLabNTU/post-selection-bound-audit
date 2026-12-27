"""CL1221 B authorized replacement only. Store the exact response body before extracting assistant text."""
import os,anthropic,hashlib,json,datetime
from pathlib import Path
D=Path(__file__).resolve().parent
def sha(b):return hashlib.sha256(b).hexdigest()
src=(D/"QUESTION_CL1221_B_r2.md").read_bytes()
assert sha(src)=='964d7347a07694fcd42cb1b6957e01f7fe4314edb41c1acc164d9bfd19905ba5'
wire=D/'RESPONSE_CL1221_B.json'
out=D/'RAW_CL1221_B.md'
assert not wire.exists() and not out.exists()
c=anthropic.Anthropic(base_url='https://api.anthropic.com',max_retries=0,timeout=270)
try:
    msg=c.messages.with_raw_response.create(model='claude-fable-5-2',max_tokens=12500,messages=[{'role':'user','content':src.decode('utf8')}])
except Exception as e:
    print(type(e).__name__,getattr(e,'status_code',None))
    raise SystemExit(1)
raw=msg.content
with wire.open('xb') as f:
    f.write(raw)
    f.flush()
    os.fsync(f.fileno())
data=json.loads(raw)
blocks=[b['text'] for b in data.get('content',[]) if b.get('type')=='text']
print(datetime.datetime.now().astimezone().isoformat(),data.get('model'),data.get('stop_reason'),sha(src),sha(raw),len(blocks))
if blocks:
    body=''.join(blocks).encode('utf8')
    with out.open('xb') as f:f.write(body)
    print(sha(body),list(map(len,blocks)))

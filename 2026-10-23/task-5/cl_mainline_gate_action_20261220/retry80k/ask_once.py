"""One authorized methods question, using the official Messages API. No files are uploaded."""
from pathlib import Path
from datetime import datetime
import hashlib, httpx, json, os, sys
root=Path(__file__).resolve().parent
def H(b):return hashlib.sha256(b).hexdigest()
def now():return datetime.now().astimezone().isoformat()
def put(name,b):
    with (root/name).open("xb") as f:
        f.write(b)
        f.flush()
        os.fsync(f.fileno())
def pack(x):return json.dumps(x,ensure_ascii=False,separators=(',',':')).encode('utf-8')
q=(root.parent/'QUESTION.md').read_bytes()
if H(q)!='e0098dd363a08ea8e35225aa970d097fd7366f8d761bb156b56fd07b5f2bf6e4':
    raise SystemExit('Question changed')
model='claude-fable-5-2'
body=pack(dict(model=model,max_tokens=80000,stream=True,messages=[dict(role='user',content=q.decode('utf-8'))]))
prev=json.loads((root.parent/'request.json').read_bytes())
receipt0=json.loads((root.parent/'RECEIPT.json').read_bytes())
if (json.loads(body)!=dict(prev,max_tokens=80000) or json.loads(body)['max_tokens']!=80000
    or receipt0['response_bytes']!=0 or receipt0['complete'] or receipt0['reason']!='max_tokens'):
    raise SystemExit('Incorrect retry scope')
if sys.argv[1:]==['--prepare']:
    put('request.json',body)
    print('Local preparation only',H(body))
    sys.exit(0)
if len(sys.argv)!=3 or sys.argv[1]!='--send-once' or sys.argv[2]!=H(body) or body!=(root/'request.json').read_bytes():
    raise SystemExit('Missing reviewed request')
key=os.environ['ANTHROPIC_API_KEY']
dest='https://api.anthropic.com/v1/messages'
receipt=dict(max_tokens=json.loads(body)['max_tokens'],auto_retries=0,begin=now(),endpoint=dest,model_requested=model,question_sha=H(q),request_sha=H(body),httpx=httpx.__version__,complete=False)
put('sent_once.json',pack(receipt))
parts={}; ended=set(); stop=False
try:
    with httpx.Client(timeout=httpx.Timeout(3600,connect=40),follow_redirects=False) as client, (root/'VISIBLE_STREAM.txt').open('xb',buffering=0) as visible:
        with client.stream('POST',dest,headers={'content-type':'application/json','x-api-key':key,'anthropic-version':'2023-06-01'},content=body) as r:
            receipt['status']=r.status_code
            receipt['request_id']=r.headers.get('request-id')
            print('HTTP',r.status_code,flush=True)
            if r.status_code!=200:
                detail=json.loads(r.read()).get('error',{})
                receipt['error']=detail.get('type','http')
                msg=str(detail.get('message','')).replace(key,'[omitted]')[:250]
                if 'sk-ant-' not in msg: print(receipt['error'],msg,flush=True)
                raise SystemExit('No model reply')
            for line in r.iter_lines():
                if not line.startswith('data:'):continue
                v=json.loads(line[5:].strip())
                e=v.get('type')
                if e=='message_start':
                    receipt['model']=v['message']['model']
                    receipt['message_id']=v['message'].get('id')
                    receipt['usage']=v['message'].get('usage',{})
                    print('Started',receipt['model'],flush=True)
                if e=='content_block_start' and v['content_block']['type']=='text':
                    parts[v['index']]=[v['content_block'].get('text','')]
                    visible.write(parts[v['index']][0].encode('utf8'))
                    print('Visible answer block started',flush=True)
                if e=='content_block_delta' and v['delta']['type']=='text_delta':
                    parts[v['index']].append(v['delta']['text'])
                    visible.write(v['delta']['text'].encode('utf8'))
                if e=='content_block_stop':ended.add(v['index'])
                if e=='message_delta':
                    if v['delta'].get('stop_reason'):receipt['reason']=v['delta']['stop_reason']
                    receipt.setdefault('usage',{}).update(v.get('usage',{}))
                if e=='message_stop':stop=True
                if e=='error':
                    receipt['error']=v['error']['type']
                    break
except Exception as ex:
    receipt['error']=type(ex).__name__
finally:
    answer=''.join(''.join(parts[i]) for i in sorted(parts)).encode('utf-8')
    ok=bool(answer and set(parts)<=ended and stop and receipt.get('reason')=='end_turn' and 'error' not in receipt)
    receipt.update(complete=ok,end=now(),response_bytes=len(answer),answer_sha=H(answer))
    if answer:put('ANSWER.md' if ok else 'PARTIAL.txt',answer)
    put('RECEIPT.json',(json.dumps(receipt,indent=2)+'\n').encode())
    print('Complete',ok,'model',receipt.get('model'),'reason',receipt.get('reason'),'error',receipt.get('error'),'text bytes',len(answer),'SHA',H(answer))
if not ok:sys.exit(2)

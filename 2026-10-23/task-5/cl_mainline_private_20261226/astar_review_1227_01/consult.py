"""One explicitly requested methods consultation. No retries. Named inputs only."""
from pathlib import Path
import hashlib, json, os, datetime, sys, urllib.request, urllib.error, ssl
root=Path(__file__).parent
def now():return datetime.datetime.now().astimezone().isoformat()
def digest(b):return hashlib.sha256(b).hexdigest()
def check(name,val,exp):
    print(name,'observed',val,'expected',exp,flush=True)
    if val!=exp:raise SystemExit('Mismatch: '+name)
def store(name,b):
    if isinstance(b,dict):b=json.dumps(b,ensure_ascii=False,indent=2).encode()
    if isinstance(b,str):b=b.encode()
    with (root/name).open('xb') as f:f.write(b)
    print(name,len(b),digest(b),flush=True)
mode=sys.argv[1]
check('mode',mode in ('dry','send'),True)
for f,sha in [('PRIOR.md','121480c0f7382176bfa2a556294976652df375287900302d5dd48660c8ec4280'),('QUESTION.md','167f5c7b9a288f4c2a5cc4d3a6ddb34b378f5fcb5ba790a1366354173e475fe7')]:
    check(f,digest((root/f).read_bytes()),sha)
key=os.environ.get('OPENAI_API_KEY')
check('existing environment key present',bool(key),True)
url='https://api.openai.com/v1/responses'
payload=dict(model='gpt-6.3-astra',reasoning={'effort':'max'},max_output_tokens=120000,input=(root/'QUESTION.md').read_text(encoding='utf-8'),store=False,stream=True)
data=json.dumps(payload,ensure_ascii=False,separators=(',',':')).encode()
p=json.loads(data)
check('model',p['model'],'gpt-6.3-astra')
check('reasoning',p['reasoning']['effort'],'max')
check('max_output_tokens',p['max_output_tokens'],120000)
check('input bytes only neutral question',digest(p['input'].encode()),sha)
check('private path, prior or key in request',any(x in data for x in (key.encode(),b'cl_mainline',b'task-5',b'D:\\',b'PRIOR.md')),False)
for f in ('send_once.json','ANSWER.md','receipt.json'):
    check('new '+f,(root/f).exists(),False)
if mode=='dry':
    store('request.json',data)
    print('NO CALL',now())
    sys.exit(0)
check('body unchanged',digest(data),digest((root/'request.json').read_bytes()))
class NoRedirect(urllib.request.HTTPRedirectHandler):
    def redirect_request(self,*a,**kw):return None
opener=urllib.request.build_opener(NoRedirect())
req=urllib.request.Request(url,data=data,method='POST',headers={'Content-Type':'application/json','Authorization':'Bearer '+key,'Accept':'text/event-stream'})
store('send_once.json',{'time':now(),'body':digest(data),'method':'POST','url':url,'model':p['model'],'effort':p['reasoning']['effort'],'max_output_tokens':p['max_output_tokens']})
partial=[];result={};status=0;err=''
try:
    with opener.open(req,timeout=1800) as resp:
        status=resp.status
        for line in resp:
            if not line.startswith(b'data:'):continue
            v=line[5:].strip()
            if v==b'[DONE]':break
            o=json.loads(v)
            if o.get('type')=='response.output_text.delta':partial.append(o['delta'])
            if o.get('type') in ('response.completed','response.incomplete','response.failed'):
                result=o['response'];break
            if o.get('type')=='error':
                err=o.get('message','API error')[:500].replace(key,'[redacted]');break
except urllib.error.HTTPError as e:
    status=e.code
    err=e.read(1000).decode('utf-8','replace').replace(key,'[redacted]')
except Exception as e:
    err=type(e).__name__+' '+str(e)[:500].replace(key,'[redacted]')
ans='\n'.join(c['text'] for v in result.get('output',[]) if v.get('type')=='message' for c in v.get('content',[]) if c.get('type')=='output_text') or ''.join(partial)
store('ANSWER.md',ans)
r={k:result.get(k) for k in ('id','model','status','usage','reasoning','max_output_tokens','incomplete_details','error')}
r.update(time=now(),http=status,problem=err,body=digest(data),answer=digest(ans.encode()))
store('receipt.json',r)
print(json.dumps(r,ensure_ascii=False))
if r['status']!='completed' or not ans:raise SystemExit(2)
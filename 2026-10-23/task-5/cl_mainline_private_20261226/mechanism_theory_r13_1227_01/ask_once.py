"""OpenAI Responses only, one authorized request; no credentials persisted. Dry step first."""
from pathlib import Path
from hashlib import sha256
from datetime import datetime
import requests,os,json,sys
P=Path(__file__).resolve().parent
def now():return datetime.now().astimezone().isoformat()
def dig(b):return sha256(b).hexdigest()
def stamp(p,obj):
    with (P/p).open('x',encoding='utf8',newline='\n') as h:
        json.dump(obj,h,ensure_ascii=False,indent=2)
        h.write('\n')
sign={'PRIOR.md':'f384e973a6cf06141b55e32061ca2de7848c7e65721a184d1737fa2f2597699e','QUESTION.md':'f00cad6d7cf96de9b6d2b4d9f593a5b64fc163eecee6fe0feff4669950d756a3'}
for k,v in sign.items():
    print(k,'expected',v,'seen',dig((P/k).read_bytes()))
    assert dig((P/k).read_bytes())==v
text=(P/'QUESTION.md').read_text(encoding='utf8')
body=dict(model='gpt-6.3-astra',reasoning=dict(effort='max'),max_output_tokens=120000,input=text,store=False,stream=True)
assert len(text)>6200 and not any(v in text.lower() for v in ['sk-proj-','d:\\','key=','authorization:','ssh','t5\\'])
data=json.dumps(body,separators=(',',':'),ensure_ascii=False).encode('utf8')
cfg={k:v for k,v in body.items() if k!='input'}
cfg.update(body_digest=dig(data),body_bytes=len(data),source=sign,client=dig(Path(__file__).read_bytes()))
print(cfg,flush=True)
if sys.argv[1:] == ['prepare']:
    assert os.environ.get('OPENAI_API_KEY')
    assert not (P/'sent.json').exists()
    stamp('prior_binding.json',dict(at=now(),**cfg))
    print('PRIOR locked and dry request checked offline; no transmission',dig((P/'prior_binding.json').read_bytes()))
    sys.exit(0)
assert len(sys.argv)==3 and sys.argv[1]=='once'
seal=(P/'prior_binding.json').read_bytes()
assert dig(seal)==sys.argv[2]
signed=json.loads(seal);print('prior binding observed',dig(seal),'expected',sys.argv[2])
assert all(signed[k]==v for k,v in cfg.items())
url='https://api.openai.com/v1/responses'
headers={'Content-Type':'application/json','Authorization':'Bearer '+os.environ['OPENAI_API_KEY']}
parts=[]
with requests.Session() as s:
    s.mount('https://',requests.adapters.HTTPAdapter(max_retries=0))
    req=requests.Request('POST',url,data=data,headers=headers).prepare()
    assert dig(req.body)==cfg['body_digest'] and req.url==url
    stamp('sent.json',dict(at=now(),seal=dig(seal),**cfg))
    try:
        with s.send(req,stream=True,allow_redirects=False,timeout=(30,2400)) as rr:
            print('http status expected 200 observed',rr.status_code,flush=True)
            facts=dict(status=rr.status_code,at=now(),request_id=rr.headers.get('x-request-id'))
            stamp('http.json',facts)
            if rr.status_code!=200:
                try:err=rr.json()['error'];info={k:err.get(k) for k in ['type','code','param']}
                except Exception:info={'format':'not standard JSON'}
                stamp('non200.json',info)
                print(info)
                sys.exit(2)
            with (P/'ANSWER.md').open('x',encoding='utf8',newline='\n') as out:
                for line in rr.iter_lines():
                    if not line.startswith(b'data: ') or line.endswith(b'[DONE]'):continue
                    a=json.loads(line[6:]);typ=a.get('type')
                    if typ=='response.output_text.delta':
                        out.write(a['delta']);parts.append(a['delta'])
                    if typ in ('response.created','response.completed','response.failed','response.incomplete','error'):
                        res=a.get('response',a);stat={k:res.get(k) for k in ['id','model','status','max_output_tokens','reasoning','usage','incomplete_details']}
                        stat['type']=typ;stat['time']=now()
                        print(stat,flush=True)
                        if typ=='response.created':stamp('created.json',stat)
                        else:
                            out.flush()
                            stat['visibleTextBytes']=len(''.join(parts).encode())
                            stat['answerSHA']=dig((P/'ANSWER.md').read_bytes())
                            stamp('usage.json',stat);print('answer bytes and SHA',stat['visibleTextBytes'],stat['answerSHA'])
                            if typ=='response.completed' and parts:sys.exit(0)
                            sys.exit(3)
                print('no end marker');sys.exit(4)
    except Exception as exc:
        print('Exception class',type(exc).__name__,'no retry')
        stamp('exception.json',dict(time=now(),type=type(exc).__name__,visible_chars=sum(map(len,parts))))
        sys.exit(5)

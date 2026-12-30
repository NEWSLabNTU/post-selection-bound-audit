"""Two independent single-use reviews. Public math and simulated examples only. No sharing of responses, secrets or actual study data."""
from pathlib import Path
import sys, json, os, requests, hashlib, datetime
p=Path(__file__).resolve().parent
def stamp(): return datetime.datetime.now().astimezone().isoformat()
def digest(buf): return hashlib.sha256(buf).hexdigest()
def record(name,v):
    with (p/name).open('x',encoding='utf8',newline='\n') as f:
        json.dump(v,f,ensure_ascii=False,indent=2)
        f.write('\n')
pins={'PRIOR.md':'79b9c9d9436d8750b43cec8eb7f0781ed8440d5337215ea4579eb5379feb8089','QUESTION.md':'effbfc881e7fe8861666c542a7d831a158bed4a6c4c5c23eec39e54a2d02668d'}
for name,h in pins.items():
    obs=digest((p/name).read_bytes());print(name,'observed',obs,'expected',h)
    assert h==obs
text=(p/'QUESTION.md').read_text('utf8')
assert len(text)>8000 and all(t not in text.lower() for t in ('sk-proj-', 'sk-ant-', 'd:\\','t5\\','authorization:', 'api_key','ssh_log'))
def body(provider):
    if provider=='astra':
        url='https://api.openai.com/v1/responses'
        data={'model':'gpt-6.3-astra','max_output_tokens':128000,'reasoning':{'effort':'max'},'store':False,'stream':True,'input':text}
        key=os.environ['OPENAI_API_KEY']; headers={'Authorization':'Bearer '+key}
    else:
        assert provider=='fable'
        url='https://api.anthropic.com/v1/messages'
        data={'model':'claude-fable-5-2','max_tokens':128000,'output_config':{'effort':'max'},'thinking':{'type':'adaptive'},'stream':True,'messages':[{'role':'user','content':text}]}
        import winreg
        with winreg.OpenKey(winreg.HKEY_CURRENT_USER,'Environment') as scope:key=winreg.QueryValueEx(scope,'ANTHROPIC_API_KEY')[0]
        headers={'x-api-key':key,'anthropic-version':'2023-06-01'}
    assert key and key not in text
    headers['content-type']='application/json'
    wire=json.dumps(data,ensure_ascii=False,separators=(',',':')).encode()
    req=requests.Request('POST',url,data=wire,headers=headers).prepare()
    obj=json.loads(req.body)
    assert req.url==url and req.body==wire and obj==data and obj['stream'] is True
    if provider=='astra':
        assert obj['model']=='gpt-6.3-astra' and obj['max_output_tokens']==128000 and obj['reasoning']['effort']=='max' and obj['input']==text
    else:
        assert obj['model']=='claude-fable-5-2' and obj['max_tokens']==128000 and obj['output_config']['effort']=='max' and obj['messages']==[{'role':'user','content':text}]
    cfg={k:v for k,v in obj.items() if k not in ('input','messages')}
    return req, dict(payload=cfg,destination=url,wire_sha=digest(req.body),source=pins,script=digest(Path(__file__).read_bytes()))
if sys.argv[1:]==['prepare']:
    cfg={k:body(k)[1] for k in ('astra','fable')}
    print('Expected max and 128000 for each. Observed',cfg)
    record('LOCK.json',dict(at=stamp(),configs=cfg))
    print('Offline LOCK SHA',digest((p/'LOCK.json').read_bytes()))
    sys.exit(0)
assert len(sys.argv)==4 and sys.argv[1]=='once'
provider=sys.argv[2]
req,cfg=body(provider)
lock=(p/'LOCK.json').read_bytes()
print('LOCK observed',digest(lock),'expected',sys.argv[3])
assert digest(lock)==sys.argv[3] and json.loads(lock)['configs'][provider]==cfg
out=p/(provider+'_answer.md')
assert not out.exists()
a=provider=='astra'
status={'completed':False,'usage':{}}
with requests.Session() as client:
    client.mount('https://',requests.adapters.HTTPAdapter(max_retries=0))
    assert digest(req.body)==cfg['wire_sha']
    print('wire identity checked before send',cfg,flush=True)
    record(provider+'_sent.json',dict(at=stamp(),lock=digest(lock),**cfg))
    try:
        with client.send(req,stream=True,allow_redirects=False,timeout=(30,5400)) as r:
            print('HTTP seen',r.status_code,'expected 200',flush=True)
            rec=dict(at=stamp(),code=r.status_code,request_id=r.headers.get('x-request-id' if a else 'request-id'))
            record(provider+'_http.json',rec)
            if r.status_code!=200:
                try:e=r.json()['error'];err={k:e.get(k) for k in ['type','code','param']}
                except Exception:err={'format':'other'}
                print(err);record(provider+'_error.json',err);sys.exit(2)
            with out.open('x',encoding='utf8',newline='\n') as f:
                for line in r.iter_lines():
                    if not line.startswith(b'data: ') or line.endswith(b'[DONE]'):continue
                    e=json.loads(line[6:]); t=e.get('type')
                    if t=='error':
                        status.update(error=e.get('error',{}).get('type'));break
                    if a:
                        if t=='response.output_text.delta':f.write(e['delta']);f.flush()
                        if t in ('response.created','response.completed','response.incomplete','response.failed'):
                            c=e['response']
                            status.update({k:c.get(k) for k in ['id','model','max_output_tokens','reasoning','usage','status','incomplete_details']})
                            if t=='response.created':
                                record(provider+'_started.json',dict(at=stamp(),**status));print(t,status['model'],flush=True)
                            else:
                                status['completed']=t=='response.completed';break
                    else:
                        if t=='message_start':
                            b=e['message'];status.update(model=b.get('model'),id=b.get('id'),usage=b.get('usage',{}))
                            record(provider+'_started.json',dict(at=stamp(),**status));print(t,status['model'],flush=True)
                        elif t=='content_block_start' and e['content_block']['type']=='text':f.write(e['content_block'].get('text',''))
                        elif t=='content_block_delta' and e['delta']['type']=='text_delta':f.write(e['delta']['text']);f.flush()
                        elif t=='message_delta':
                            status['stop_reason']=e['delta'].get('stop_reason') or status.get('stop_reason')
                            status['usage'].update(e.get('usage',{}))
                        elif t=='message_stop':status['completed']=status.get('stop_reason')=='end_turn';break
    except Exception as e:
        status['exception_type']=type(e).__name__
    ans=out.read_bytes() if out.exists() else b''
    status.update(at=stamp(),answer_sha=digest(ans),bytes=len(ans))
    record(provider+'_usage.json',status);print(status)
    if not(status['completed'] and ans):sys.exit(3)

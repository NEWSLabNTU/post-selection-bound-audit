"""One explicitly requested Claude Messages consultation. Same question as the authorized OpenAI query. No retry."""
from pathlib import Path
from hashlib import sha256
from datetime import datetime
import requests,os,json,sys
P=Path(__file__).resolve().parent
def now():return datetime.now().astimezone().isoformat()
def dig(b):return sha256(b).hexdigest()
def stamp(name,obj):
    with (P/name).open('x',encoding='utf8',newline='\n') as f:
        json.dump(obj,f,ensure_ascii=False,indent=2)
        f.write('\n')
old=json.loads((P/'sent.json').read_bytes())
q=(P/'QUESTION.md').read_bytes()
qhash=dig(q)
print('Question SHA expected/seen',old['source']['QUESTION.md'],qhash)
assert qhash==old['source']['QUESTION.md']=='cac431efaed44f6b1e3cf0fc3211420047c13dc9164a7260817cda94c21c89fe'
text=(P/'QUESTION.md').read_text(encoding='utf8')
def encode(m):return json.dumps(m,separators=(',',':'),ensure_ascii=False).encode('utf8')
first=encode(dict(model='gpt-6.3-astra',reasoning=dict(effort='max'),max_output_tokens=120000,input=text,store=False,stream=True))
print('Previous request recreated offline. expected/seen',old['body_digest'],dig(first))
assert dig(first)==old['body_digest']
body=dict(model='claude-fable-5-2',max_tokens=128000,output_config={'effort':'max'},thinking={'type':'adaptive'},stream=True,messages=[{'role':'user','content':text}])
payload=encode(body)
url='https://api.anthropic.com/v1/messages'
# Owner approved one retry after refreshing the Windows user key. Read only that value, not general secrets.
import winreg
with winreg.OpenKey(winreg.HKEY_CURRENT_USER,'Environment') as keystore:
    key=winreg.QueryValueEx(keystore,'ANTHROPIC_API_KEY')[0]
assert json.loads((P/'claude_http.json').read_bytes())['status']==401
assert dig(payload)==json.loads((P/'claude_sent.json').read_bytes())['payload_sha']=='b31a2a0b1564500416e207a83d0e224f079e0e65e8baf5b464afa328bf03eff8'
print("Reusing identical request bytes after explicit owner retry authorization",flush=True)
assert key and key not in text and not any(t in text.lower() for t in ['sk-ant-','sk-proj-','d:\\','ssh','t5\\'])
req=requests.Request('POST',url,data=payload,headers={'content-type':'application/json','anthropic-version':'2023-06-01','x-api-key':key}).prepare()
parsed=json.loads(req.body)
assert parsed['messages']==[{'role':'user','content':json.loads(first)['input']}]
assert parsed['max_tokens']==128000 and parsed['output_config']['effort']=='max' and parsed['model']=='claude-fable-5-2'
assert req.url==url and req.body==payload
cfg={k:v for k,v in parsed.items() if k!='messages'}
cfg.update(payload_sha=dig(payload),source_sha=qhash,source_chars=len(text),script_sha=dig(Path(__file__).read_bytes()))
print(cfg,flush=True)
if sys.argv[1:]==['prepare']:
    assert not (P/'claude_retry_sent.json').exists()
    stamp('claude_retry_binding.json',dict(at=now(),**cfg))
    print('No transmission. Request body checked offline. Binding',dig((P/'claude_retry_binding.json').read_bytes()))
    sys.exit(0)
assert len(sys.argv)==3 and sys.argv[1]=='once'
seal=(P/'claude_retry_binding.json').read_bytes()
assert dig(seal)==sys.argv[2] and all(json.loads(seal)[k]==v for k,v in cfg.items())
print('Claude bind expected/observed',sys.argv[2],dig(seal))
with requests.Session() as s:
    s.mount('https://',requests.adapters.HTTPAdapter(max_retries=0))
    stamp('claude_retry_sent.json',dict(at=now(),seal=dig(seal),**cfg))
    try:
        with s.send(req,stream=True,allow_redirects=False,timeout=(30,3600)) as rr:
            print('HTTP expected 200 observed',rr.status_code,flush=True)
            stamp('claude_retry_http.json',dict(at=now(),status=rr.status_code,request_id=rr.headers.get('request-id')))
            if rr.status_code!=200:
                try:err=rr.json()['error']; info={k:err.get(k) for k in ['type','code','param']}
                except Exception:info={'format':'nonJSON'}
                stamp('claude_retry_non200.json',info);print(info);sys.exit(2)
            state={'stop_reason':None,'usage':{},'done':False}
            with (P/'CLAUDE_RETRY_ANSWER.md').open('x',encoding='utf8',newline='\n') as out:
                for line in rr.iter_lines():
                    if not line.startswith(b'data: '):continue
                    msg=json.loads(line[6:]);kind=msg.get('type')
                    if kind=='message_start':
                        m=msg['message']
                        state.update(model=m.get('model'),id=m.get('id'),started=now())
                        state['usage'].update(m.get('usage',{}))
                        stamp('claude_retry_started.json',state);print('Started',state['model'],state['started'],flush=True)
                    elif kind=='content_block_delta' and msg['delta']['type']=='text_delta':
                        out.write(msg['delta']['text']);out.flush()
                    elif kind=='content_block_start' and msg['content_block']['type']=='text':
                        out.write(msg['content_block'].get('text',''))
                    elif kind=='message_delta':
                        state['stop_reason']=msg['delta'].get('stop_reason') or state['stop_reason']
                        state['usage'].update(msg.get('usage',{}))
                    elif kind=='message_stop':
                        state['done']=True;break
                    elif kind=='error':
                        state['error']=msg.get('error',{}).get('type');break
            answer=(P/'CLAUDE_RETRY_ANSWER.md').read_bytes()
            state.update(finished=now(),bytes=len(answer),answer_sha=dig(answer))
            stamp('claude_retry_usage.json',state);print(state)
            if not(state['done'] and state['stop_reason']=='end_turn' and answer):sys.exit(3)
    except Exception as exc:
        print('Failure type',type(exc).__name__);sys.exit(4)
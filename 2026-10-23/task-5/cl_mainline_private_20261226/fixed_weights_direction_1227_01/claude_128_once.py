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
from fable52_max_body import make_body,validate_wire
src=Path(r"cl_mainline_private_20261226\mechanism_theory_r13_1227_01")
prev=json.loads((src/'claude_usage.json').read_bytes())
assert prev['done'] and prev['stop_reason']=='max_tokens' and prev['bytes']==0 and prev['usage']['output_tokens_details']['thinking_tokens']==prev['usage']['output_tokens']==80000
assert not (src/'CLAUDE_ANSWER.md').read_bytes()
qhash=dig((src/'QUESTION.md').read_bytes())
assert qhash=='f00cad6d7cf96de9b6d2b4d9f593a5b64fc163eecee6fe0feff4669950d756a3'
text=(src/'QUESTION.md').read_text('utf8')
payload=make_body(text)
assert dig(payload)=='1a7745a1defd12c2a5a8dbc296f6824f4165f7e0228c0836419badcdcd2a309c'
guard=dig((P/'fable52_max_body.py').read_bytes())
assert guard=='ce77e66d5394ad775277e087e21f4b945656e0e2831bcd524179a346d3ce9d33'
print('Prior answer zero bytes, retry authorized once. Corrected request only. Guard SHA',guard)
url='https://api.anthropic.com/v1/messages'
# One new review. Read only this user setting. No retry.
import winreg
with winreg.OpenKey(winreg.HKEY_CURRENT_USER,'Environment') as keystore:
    key=winreg.QueryValueEx(keystore,'ANTHROPIC_API_KEY')[0]
assert key and key not in text and not any(t in text.lower() for t in ['sk-ant-','sk-proj-','d:\\','ssh','t5\\'])
req=requests.Request('POST',url,data=payload,headers={'content-type':'application/json','anthropic-version':'2023-06-01','x-api-key':key}).prepare()
validate_wire(req.body)
parsed=json.loads(req.body)
assert parsed['messages']==[{'role':'user','content':text}]
assert parsed['max_tokens']==128000 and parsed['output_config']['effort']=='max' and parsed['model']=='claude-fable-5-2'
assert req.url==url and req.body==payload
cfg={k:v for k,v in parsed.items() if k!='messages'}
cfg.update(payload_sha=dig(payload),source_sha=qhash,source_chars=len(text),script_sha=dig(Path(__file__).read_bytes()))
print(cfg,flush=True)
if sys.argv[1:]==['prepare']:
    assert not (P/'claude_sent.json').exists()
    stamp('claude_binding.json',dict(at=now(),**cfg))
    print('No transmission. Request body checked offline. Binding',dig((P/'claude_binding.json').read_bytes()))
    sys.exit(0)
assert len(sys.argv)==3 and sys.argv[1]=='once'
seal=(P/'claude_binding.json').read_bytes()
assert dig(seal)==sys.argv[2] and all(json.loads(seal)[k]==v for k,v in cfg.items())
print('Claude bind expected/observed',sys.argv[2],dig(seal))
with requests.Session() as s:
    s.mount('https://',requests.adapters.HTTPAdapter(max_retries=0))
    validate_wire(req.body)
    stamp('claude_sent.json',dict(at=now(),seal=dig(seal),**cfg))
    try:
        with s.send(req,stream=True,allow_redirects=False,timeout=(30,3600)) as rr:
            print('HTTP expected 200 observed',rr.status_code,flush=True)
            stamp('claude_http.json',dict(at=now(),status=rr.status_code,request_id=rr.headers.get('request-id')))
            if rr.status_code!=200:
                try:err=rr.json()['error']; info={k:err.get(k) for k in ['type','code','param']}
                except Exception:info={'format':'nonJSON'}
                stamp('claude_non200.json',info);print(info);sys.exit(2)
            state={'stop_reason':None,'usage':{},'done':False}
            with (P/'CLAUDE_ANSWER.md').open('x',encoding='utf8',newline='\n') as out:
                for line in rr.iter_lines():
                    if not line.startswith(b'data: '):continue
                    msg=json.loads(line[6:]);kind=msg.get('type')
                    if kind=='message_start':
                        m=msg['message']
                        state.update(model=m.get('model'),id=m.get('id'),started=now())
                        state['usage'].update(m.get('usage',{}))
                        stamp('claude_started.json',state);print('Started',state['model'],state['started'],flush=True)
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
            answer=(P/'CLAUDE_ANSWER.md').read_bytes()
            state.update(finished=now(),bytes=len(answer),answer_sha=dig(answer))
            stamp('claude_usage.json',state);print(state)
            if not(state['done'] and state['stop_reason']=='end_turn' and answer):sys.exit(3)
    except Exception as exc:
        print('Failure type',type(exc).__name__);sys.exit(4)


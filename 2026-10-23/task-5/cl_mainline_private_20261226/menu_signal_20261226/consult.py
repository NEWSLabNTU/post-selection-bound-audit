from pathlib import Path
from hashlib import sha256
from datetime import datetime,timezone
import os,sys,json,urllib.request,urllib.error
folder=Path(__file__).resolve().parent
dest=folder/'records'
def enc(d):return json.dumps(d,ensure_ascii=False,separators=(',',':')).encode('utf8')
def digest(b):return sha256(b).hexdigest()
def put(filename,b):
    with filename.open('xb') as f:f.write(b)
    print('written',filename.name,'bytes',len(b),'sha256',digest(b),flush=True)
def stamp():return datetime.now(timezone.utc).isoformat()
def check(s,a,b):
    print(s,'observed',a,'expected',b,flush=True)
    if a!=b:raise ValueError(s)
def packet():
    text=(folder/'QUESTION.md').read_bytes()
    check('prior',digest((folder/'PRIOR.md').read_bytes()),'dd8eea2588c49e4a5a48715099c658a5c9d42ec83a463b7e0ede686ee0f3b26c')
    check('prior-read-only receipt',digest((dest/'prior_seal.txt').read_bytes()),'84a0b21b4d21dcaa55f148ba994662f835f8e6ba1929eb5073afc8a8c3b0d27a')
    check('consultation',digest(text),'ab8999361561882c59d8e8ee918495401322482f24de47963fc817db48376b9c')
    obj={'model':'gpt-6.3-astra','input':text.decode('utf8'),'max_output_tokens':120000,'reasoning':{'effort':'max'},'store':False,'stream':True}
    b=enc(obj)
    a=json.loads(b)
    check('model',a['model'],'gpt-6.3-astra')
    check('effort',a['reasoning']['effort'],'max')
    check('max_output_tokens',a['max_output_tokens'],120000)
    check('send same bytes',a['input'].encode('utf8')==text,True)
    check('no other sources',set(a),{'model','reasoning','input','max_output_tokens','stream','store'})
    check('no private paths or credentials',any(k in a['input'] for k in ('D:\\','sk-','https://','ssh_log','window_id','veh-','gcloud')),False)
    return b
def parse(stream,raw,live):
    last=None
    for line in stream:
        raw.write(line)
        if not line.startswith(b'data: '):continue
        data=line[6:].strip()
        if not data or data==b'[DONE]':continue
        obj=json.loads(data)
        tt=obj.get('type')
        if tt=='response.output_text.delta':
            live.write(obj['delta'].encode('utf8'))
        if tt in ('response.created','response.in_progress'):
            print(stamp(),tt,obj.get('response',{}).get('model'),flush=True)
        if tt in ('response.completed','response.incomplete','response.failed','error'):
            last=obj.get('response',obj);break
    return last
def run():
    print(stamp(),'script',digest(Path(__file__).read_bytes()),sys.version,flush=True)
    b=packet()
    target=dest/'request.json'
    if sys.argv[1]=='prep':
        import io
        trial={'status':'completed'}
        x,y=io.BytesIO(),io.BytesIO()
        result=parse([b'data: '+enc({'type':'response.output_text.delta','delta':'测试'}),b'data: '+enc({'type':'response.completed','response':trial})],x,y)
        check('fixture', (result,y.getvalue().decode('utf8')),(trial,'测试'))
        put(target,b)
        return
    check('mode',sys.argv[1],'send')
    check('outgoing request sha',digest(target.read_bytes()),sys.argv[2])
    check('bound full payload',b==target.read_bytes(),True)
    class Direct(urllib.request.HTTPRedirectHandler):
        def redirect_request(self,*args,**kwargs):return None
    req=urllib.request.Request('https://api.openai.com/v1/responses',data=b,method='POST',headers={'Authorization':'Bearer '+os.environ['OPENAI_API_KEY'],'Content-Type':'application/json','Accept':'text/event-stream'})
    put(dest/'one_request.lock',enc({'time':stamp(),'sha256':digest(b),'attempt':1}))
    with (dest/'response.sse').open('xb',buffering=0) as raw,(dest/'visible.txt').open('xb',buffering=0) as live:
        try:
            with urllib.request.build_opener(Direct).open(req, timeout=2400) as res:
                print(stamp(),'HTTP',res.status,'request',res.headers.get('x-request-id'),flush=True)
                last=parse(res,raw,live)
        except urllib.error.HTTPError as err:
            put(dest/'api_error.json',err.read())
            print('http_status',err.code,flush=True);raise
    if last is None:raise ValueError('no final event, do not resend')
    put(dest/'final.json',enc(last))
    info={k:last.get(k) for k in ['id','status','model','max_output_tokens','reasoning','usage','incomplete_details','error','store']}
    info['received_utc']=stamp()
    put(dest/'usage.json',enc(info));print(enc(info).decode('utf8'),flush=True)
    msg=''.join(c['text'] for o in last.get('output',[]) if o['type']=='message' for c in o['content'] if c['type']=='output_text').encode('utf8')
    put(folder/'ANSWER.md',msg)
    check('complete',last.get('status'),'completed')
    check('answer present',bool(msg),True)
    check('stream matches',msg==(dest/'visible.txt').read_bytes(),True)
    print('RESULT: PASS',flush=True)
run()
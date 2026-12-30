"""One streaming completion per provider. No redirect, no retries, no credentials written. Offline rehearsal with no network."""
import sys,os,json,datetime,hashlib,urllib.request,urllib.error,ssl,runpy,re,time
from pathlib import Path
from hashlib import sha256
P=Path(__file__).resolve().parent
R=P/'records'
def now():return datetime.datetime.now(datetime.timezone.utc).isoformat()
def save(path,x): 
    with path.open('x',encoding='utf-8') as f:json.dump(x,f,ensure_ascii=False,indent=2)
def digest(x):return sha256(x).hexdigest()
A=runpy.run_path(r'cl_mainline_private_20261226\fixed_weights_direction_1227_01\fable52_max_body.py',run_name='fable_helper')
text=(P/'CONSULT_POOL_r2.md').read_bytes()
assert digest(text)=='68132129367ffd7d516ed371fc73e7b0e3eb7f3034e638628c6a8b7b959b46b5'
q=text.decode().split('Action: none',1)[1].split(chr(96)*3+'claims')[0]
q=re.sub(r'\s*\[(?:C01|C02|N01)\]','',q).strip()
assert not re.search(r'[\u3400-\u9fff]',q)
assert not any(x in q for x in ['T5\\','D:\\','C:\\','/Users','sha256','N01','C01','file://','sk-'])
m={'openai':'gpt-6.3-astra','claude':'claude-fable-5-2'}
def wire(name):
    if name=='claude':return A['make_body'](q)
    return json.dumps(dict(model=m[name],input=q,max_output_tokens=128000,reasoning={'effort':'max'},stream=True,store=False),separators=(',',':'),ensure_ascii=False).encode()
def safety(name,payload):
    d=json.loads(payload)
    if name=='claude':A['validate_wire'](payload)
    assert d['model']==m[name] and (d.get('input') if name=='openai' else d['messages'][0]['content'])==q
    assert d['stream'] is True and (d['max_tokens'] if name=='claude' else d['max_output_tokens'])==128000
    assert d['output_config' if name=='claude' else 'reasoning']['effort']=='max'
    return {k:v for k,v in d.items() if k not in ['input','messages']}
class NoRedirect(urllib.request.HTTPRedirectHandler):
    def redirect_request(self,*args,**kwargs):return None
def consume(name,source,out):
    meta={'events':0,'usage':{},'finished':False,'model':None,'status':None,'stop_reason':None}
    started=time.monotonic()
    for b in source:
        if not b.startswith(b'data:'): continue
        B=b[5:].strip()
        if B==b'[DONE]':break
        e=json.loads(B)
        h=e.get('type')
        meta['events']+=1
        msg=e.get('message') if name=='claude' else e.get('response')
        if isinstance(msg,dict):
            for k in ['id','model','status']:
                if msg.get(k):meta[k]=msg[k]
            if msg.get('usage'):meta['usage'].update(msg['usage'])
        if h=='error' or h=='response.failed':
            er=e.get('error') or (msg or {}).get('error') or {}
            meta['error_type']=er.get('type')
            meta['error_code']=er.get('code')
            break
        if h=='content_block_delta' and e['delta']['type']=='text_delta':out.write(e['delta']['text']);out.flush()
        if h=='response.output_text.delta':out.write(e['delta']);out.flush()
        if h=='message_delta':
            meta['usage'].update(e.get('usage',{}))
            meta['stop_reason']=e['delta'].get('stop_reason')
        if h=='message_stop':
            meta['finished']=meta['stop_reason']=='end_turn'
            break
        if h in ('response.completed','response.incomplete'):
            meta['stop_reason']=((msg or {}).get('incomplete_details') or {}).get('reason') or h
            meta['finished']=h=='response.completed' and meta.get('status')=='completed'
            break
        if time.monotonic()-started>120:
            print('stream',name,now(),meta['events'],'text bytes',out.tell(),flush=True)
            started=time.monotonic()
    return meta
def rehearse():
    import io
    print('prompt',digest(q.encode()),len(q.encode()),'helper',digest(Path(r'cl_mainline_private_20261226\fixed_weights_direction_1227_01\fable52_max_body.py').read_bytes()))
    for name in m:
        data=wire(name);print(name,safety(name,data),digest(data))
        try:safety(name,data.replace(b'128000',b'80000'))
        except (AssertionError,ValueError):print(name,'lower cap rejected as expected')
        else:raise AssertionError()
        test=[{'type':'message_start','message':{'model':m[name]}},{'type':'content_block_delta','delta':{'type':'text_delta','text':'abc'}},{'type':'message_delta','delta':{'stop_reason':'end_turn'}},{'type':'message_stop'}] if name=='claude' else [{'type':'response.output_text.delta','delta':'abc'},{'type':'response.completed','response':{'model':m[name],'status':'completed'}}]
        o=io.StringIO();ms=consume(name,[b'data: '+json.dumps(t).encode() for t in test],o)
        print('offline',ms,'text',o.getvalue(),'expected completed abc')
        assert ms['finished'] and o.getvalue()=='abc'
    print('PASS. No request sent.')
def send(name,expected):
    data=wire(name)
    assert digest(data)==expected
    meta=safety(name,data)
    url='https://api.openai.com/v1/responses' if name=='openai' else 'https://api.anthropic.com/v1/messages'
    hdr={'Content-Type':'application/json','Accept':'text/event-stream','User-Agent':'research-consult/1.0'}
    if name=='openai':hdr['Authorization']='Bearer '+os.environ['OPENAI_API_KEY']
    else:hdr.update({'x-api-key':os.environ['ANTHROPIC_API_KEY'],'anthropic-version':'2023-06-01'})
    req=urllib.request.Request(url,headers=hdr,data=data,method='POST')
    op=urllib.request.build_opener(NoRedirect)
    dest=P/(name+'_answer.md')
    assert not dest.exists()
    meta.update({'url':url,'utc':now(),'payload_sha256':digest(req.data),'prompt_sha256':digest(q.encode()),'script':digest(Path(__file__).read_bytes())})
    for k,x in safety(name,req.data).items():assert meta[k]==x
    save(R/(name+'_wire.json'),meta);print(meta,flush=True)
    result={'finished':False}
    try:
        with dest.open('x',encoding='utf-8',newline='') as out,op.open(req,timeout=3200) as h:
            result['http']=h.status
            result.update(consume(name,h,out))
    except urllib.error.HTTPError as e:
        result.update({'http':e.code,'exception':'HTTPError'})
        try:
            err=json.loads(e.read()).get('error',{})
            result.update({'type':err.get('type'),'code':err.get('code')})
        except Exception:pass
    except Exception as e:
        result['exception']=type(e).__name__
        if hasattr(e,'reason'):result['reason_type']=type(e.reason).__name__
    result.update({'end_utc':now(),'text_bytes':dest.stat().st_size,'text_sha256':digest(dest.read_bytes())})
    save(R/(name+'_usage.json'),result);print(result,flush=True)
    return 0 if result['finished'] and result['text_bytes'] else 2
if __name__=='__main__':
    if len(sys.argv)==1:rehearse()
    else:sys.exit(send(sys.argv[1],sys.argv[2]))
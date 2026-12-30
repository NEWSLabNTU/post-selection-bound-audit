"""One streaming completion per provider. No redirect, no retries, no credentials written. Offline rehearsal with no network."""
import sys,os,json,datetime,hashlib,urllib.request,urllib.error,time
from pathlib import Path
from hashlib import sha256
P=Path(__file__).resolve().parent
R=P/'records'
def now():return datetime.datetime.now(datetime.timezone.utc).isoformat()
def save(path,x): 
    with path.open('x',encoding='utf-8') as f:json.dump(x,f,ensure_ascii=False,indent=2)
def digest(x):return sha256(x).hexdigest()
q="""Independently review a proposed ablation for a paper on decision making with a frozen multi-agent trajectory predictor. Treat this as a methods problem with synthetic examples only. Give a recommendation first. Find flaws, construct counterexamples and check the algebra. No literature review or external lookup needed.

Given a scene, the frozen model has a base trajectory, and a finite set of legal single-agent replacements, each giving a displacement trajectory d. Denote the held-out future displacement from the base by u. L is the average over frames of the 2D Euclidean norm, G(d)=L(u)-L(u-d). For each scene we have a fitted point prediction p of u and a collection of donor residual trajectories obtained entirely out of fold from training scenes. The ensemble action minimizes empirical mean L over the legal replacements (excluding no-op, deterministic ties). It acts when the predicted improvement vs no-op exceeds a learned threshold. Tuning of shrinkage, multipliers, etc. uses training folds. The main comparison, on real held-out targets, is a tuned local distribution selector vs a separately tuned direct correction allowed the same information about the donor distribution but no replacement menu. Its ungated optimum is the framewise geometric median. Secondary comparisons use the old selector, old direct correction and a borrowed menu. No new data, no changing the primary comparison, no fresh tuning for ablations. A goal is to audit why a distribution-aware ranking helps, if at all, and avoid claims of privileged new information or causation. Scoring the entire pool per candidate is potentially expensive.

At the selector's selected settings let k be its fixed nonnegative residual multiplier. The collection of residuals e is the training pool for this fold. Local means 201 donors nearest to that scene in speed. All medians below are framewise geometric medians, each donor trajectory is kept together. Use deterministic conventions in ties. The two possible centers are m0=p+k*med(pool), m1=p+k*med(local). Define three zero-median residual distributions:
R = k*(e-med(pool)), uniform over the pool.
E = k*(h-med(h)), where for each donor j, h_j=e_j-med(the 201 speed neighbors of donor j in the pool). One shared distribution for this fold, accounting for location shifts before pooling.
Laws denoted by Lc = k*(e_local-med(local)), uniform over the 201 local donors.
For a cell (i,j) choose d_ij minimizing the expected distance under center m_i plus residual law j. Let V_ij=average of A*G(d_ij) over ALL eligible scenes including zeros. A is the gate of the actual local policy (1,Lc) for every cell. Gate of raw pooled policy (0,R) is B using the same numerical threshold but its own score. The actual selector vs raw pooled policy difference is V_1Lc - V_0R plus average of (A-B)*G(d_0R). This is distinct from selector vs unrestricted direct correction. We also have nearest-to-center action M1 (point mass at m1). Current diagnostics score (0,R), (1,E), (1,Lc), M1. The difference V_1E-V_0R has sometimes been called center effect. The difference V_1Lc-V_1E is shape at the local center. V_1E-V(M1) is common distribution scoring vs point. The latter two sum to local distribution scoring vs point.

Toy challenge: three equal-size speed clusters of 201 donors, residuals constant per cluster at (-1,0), (0,0), (1,0), local group known, p=(4,0), k=1, true u=m1, menu m1+(1,0) and m1+(0,0.8). Repeat frames if needed. Both gates active. Compare moving the center while keeping different laws fixed. Two further types of worlds of interest are an abrupt speed-related center change with common noise, and speed-dependent skew. A finite-neighbor window can straddle a change. Think about constant laws or a control calculation for any additional falsification.

Should we compute both orders of changing center and law, and their interaction? Which square(s) actually answer the paper question, which new cells are needed, and what is left unidentified? Consider R vs E, E vs Lc, R vs Lc, and a point-mass baseline if helpful. Is there a sharper, cheaper or more informative alternative? Derive the accounting incl. gate, discuss signs, the toy, finite-donor bias, whether performance interactions identify changes in predictive uncertainty, and statistical reporting. Can a large interaction arise with no change in local spread, or a zero interaction hide large effects? Is cross-model comparison across five separately trained predictors on partly shared scenes warranted? What would a skeptical reviewer accept, and which exact result, if any, would change your recommendation? Prefer concrete mathematical and implementable comments over proposals to add unrelated experiments. Answer in English."""
assert q.isascii() and digest(q.encode())=='dcbd0d00c2b9b8bccba156ff387fa8196cde065f76b81f1a57dc476e45e80e33'
assert not any(x in q for x in ['T5\\','D:\\','C:\\','/Users','sha256','N01','C01','file://','sk-'])
m={'openai':'gpt-6.3-astra','claude':'claude-fable-5-2'}
def wire(name):
    if name=='claude':return json.dumps(dict(model=m[name],max_tokens=128000,output_config={'effort':'max'},thinking={'type':'adaptive'},stream=True,messages=[{'role':'user','content':q}]),separators=(',',':'),ensure_ascii=False).encode()
    return json.dumps(dict(model=m[name],input=q,max_output_tokens=128000,reasoning={'effort':'max'},stream=True,store=False),separators=(',',':'),ensure_ascii=False).encode()
def safety(name,payload):
    d=json.loads(payload)
    if name=='claude':
        assert d==dict(model='claude-fable-5-2',max_tokens=128000,output_config={'effort':'max'},thinking={'type':'adaptive'},stream=True,messages=[{'role':'user','content':q}])
    else:
        assert d==dict(model='gpt-6.3-astra',input=q,max_output_tokens=128000,reasoning={'effort':'max'},stream=True,store=False)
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
    print('prompt',digest(q.encode()),len(q.encode()))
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
    meta.update({'url':url,'utc':now(),'payload_sha256':digest(req.data),'prompt_sha256':digest(q.encode())})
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
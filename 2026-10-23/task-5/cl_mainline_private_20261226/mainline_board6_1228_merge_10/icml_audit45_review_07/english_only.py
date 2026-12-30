"""Standalone OpenAI consultation. No local files read, no imports of project code, no redirects or retries. Public, synthetic method question only."""
import sys,os,json,datetime,urllib.request,urllib.error,time,re
from pathlib import Path
from hashlib import sha256
P=Path(__file__).resolve().parent
R=P/'records'
# Literal outbound text, no file interpolation or other data source.
q="""This is a confidential methodological consultation in English. Please answer in English, with independent derivations, small numerical checks and decisive counterexamples as warranted. Do not invoke tools, access private data, contact anyone, or propose operational changes outside this scientific question. You may provide explicit proofs and results without disclosing hidden reasoning.

## Research question

We study five frozen motion forecasters. The input preprocessor can swap one included neighboring agent for an excluded one. Each legal swap produces one complete candidate trajectory. There is no framewise splicing. We audit the gap between hindsight optimization, feasible decision policies, and direct output correction. A proposed post-first-read supplement asks who wins when both sides can use empirical residual scenarios. What exactly is learned by adding a common, recentered error law as a control? Does the design separate a change of scoring function from the actual benefit of choosing donor residuals by speed? This is a one-pass opportunity if later approved. We favor discriminating comparisons over expanding the protocol.

Write u=y-C for the realized residual from the calibrated origin and d for the full swap displacement. L is the mean of the 30 planar Euclidean norms, in mm. G(d)=L(u)-L(u-d) is realized gain. The legal menu is fixed at decision time. Abstention gives zero, handled by a separate strict gate. With expected loss J_Q(d)=E_Q L(t-d), one arm W selects d_Q minimizing J_Q among swaps, breaking ties by original menu order. It acts if J_Q(0)-J_Q(d_Q)>tau. A direct arm R takes the unconstrained framewise geometric median of its scenarios and uses the same gate principle. A third arm B uses a speed-matched borrowed menu. The original point-based swap and correction are S and CG. Each main arm has the same opportunity to tune ridge penalty, prior scale, kappa in {0,1}, and gate via nested fivefold cross-fitting on training outcomes. A utility tie within tolerance favors kappa=0, then inherited order. Arm-specific tuning can yield different centers and gates. Primary F1=W-R. Also F2=W-S, F3=R-CG, F4=W-B, I=F2-F3, hence F1=(S-CG)+I using common support. Existing diagnostics compare W to executing W's own median on W's action mask. These comparisons are in held-out realized gains, larger is better.

For W's fixed selected recipe in one seed and outer fold, p_i is a fitted point residual. Donor residuals e_j=u_j-p_j come from eligible training folds only. Target outer and current inner folds are excluded from donor calibration and prediction, and a donor's prior also excludes its own fold even upstream. For each target i form Q_i from t_ij=p_i+kappa e_j at the 201 closest speeds in this donor library, deterministic key ties. A 101 odd-rank sensitivity run reselects full arms. Let b_i be the framewise geometric median of e in this neighborhood, b_0 that of all eligible donors under the same exclusions and recipe, with size usually in the thousands and possibly even. Let m_i=p_i+kappa b_i, m0_i=p_i+kappa b_0.

## Proposed third revision to evaluate

Hold W's parameters, target window, legal menu, and actual binary action mask A fixed. For each target, use four complete actions (the first one is W's action). Each minimizes expected ADE for the indicated scenarios.

- Q uses m_i + kappa (e_j-b_i) for the nearest 201 donors.
- Cc uses m_i + kappa (e_j-b_0) for the entire eligible pool.
- M is the action closest to m_i under L.
- P uses p_i + kappa e_j for the entire eligible pool.

Define V(a)=mean of A G(a) on the whole replaceable support, including zero for closed windows. Compute scoring T=V(Cc)-V(M), shape H=V(Q)-V(Cc), center K=V(Cc)-V(P). Report T+H as ranking beyond the same median and H+K as the total effect of speed-matching. Also report forced actions on every eligible window. If the median projection does not pass W's gate on its own predicted score, separate those contributions and also show W versus abstention. Report the action-distance cap for H, exposure to kappa=1, and paired differences recomputed on the same scene draws. Equal average of three fitted seeds within a scene. Fitted policies and donor pools fixed during resampling. Models share many scenes, but supports differ. No model-specific numerical data are disclosed. Some models have small old gaps versus correction, one a clear positive gap, one a large negative gap. Another beats a borrowed menu while not decisively outperforming direct correction.

Synthetic pilots can yield a positive T when all speeds share the same time-varying spread, positive H when the high-variance frames vary by speed, and a dominant K when skew changes with speed. No real results exist for these new contrasts in this consultation. The full pool was chosen to avoid arbitrary subsampling, with a suggestion that this makes a positive H more demanding. The intended reading of K>0 is that speed moved the center in the right direction and direct correction can also get that part. The proposed null for H says that conditional on all decision data, errors around m_i genuinely follow this centered empirical pooled law. The paper must distinguish this from a generic common but unknown law.

## Three concrete test worlds

Use one frame repeated throughout. Center m=(2,2). Menu actions m+(1,0), m+(0,0.8). Two equal-size groups. Local estimated laws are X in group 1 and Y in group 2. X has offsets (-1,0),(0,0),(1,0) with probabilities .4,.2,.4. Y rotates X by 90 degrees. Both local estimates and the balanced mixture have this same center. The full estimated pool is their equal mixture. All gates are open. True laws by group are (X,Y), (X,X), and (Y,X), with the fitted library held fixed. Also consider how the answer changes if the pooled law is the actual unconditional population law. Integer version: counts 80,41,80 per neighborhood of 201, or 40,21,40 for 101. Hand examples are in mm.

## What to decide

1. Independently audit the definitions, algebra and wording. Recompute these worlds. Which apparent positive results can arise without speed being genuinely useful? Specify your null conditions and distinguish realized, conditional and fitted-policy results.
2. Find a sharp example where a component or attribution is misleading, especially under interactions of menu geometry, centers, gates or finite donor counts. Investigate whether a pooled empirical median tie matters for the comparison and what smallest deterministic repair works.
3. Can we do better without another fitted arm? Think of an estimand that separates matching the local shape to the right target from the change between optimizing a common mixture and using multiple local rules. Consider holding the center fixed while reassigning intact local libraries within the same training recipe. Would this answer a useful question? What if menus or gates differ? Give practical low-cost options, or explain why a smaller design is preferable.
4. State what a reviewer can reasonably infer about forecasting uncertainty, model comparison, and the need for a new paper claim. Discuss computational feasibility when there are hundreds of swaps per window and thousands of donors. We want the smallest worthwhile change before any second use of outcomes, with binding separation from the main policy comparison. Give a concrete recommendation, statements to keep or remove, and a methods paragraph."""
assert len(q.encode('ascii'))==7429 and not re.search(r'([a-f0-9]{16,}|[:][/]|[\\/][a-zA-Z]+[\\/])',q,re.I)
m={'openai':'gpt-6.3-astra'}
def wire():
    return json.dumps(dict(model=m['openai'],input=q,max_output_tokens=128000,reasoning={'effort':'max'},stream=True,store=False),separators=(',',':'),ensure_ascii=False).encode()
def now():return datetime.datetime.now(datetime.timezone.utc).isoformat()
def save(path,x): 
    with path.open('x',encoding='utf-8') as f:json.dump(x,f,ensure_ascii=False,indent=2)
def digest(x):return sha256(x).hexdigest()

class NoRedirect(urllib.request.HTTPRedirectHandler):
    def redirect_request(self,*args,**kwargs):return None
def consume(src,f):
    meta={'events':0,'usage':{},'finished':False,'model':None,'status':None,'stop_reason':None}
    for line in src:
        if not line.startswith(b'data:'):continue
        content=line[5:].strip()
        if content==b'[DONE]': break
        event=json.loads(content)
        meta['events']+=1
        h=event.get('type')
        if h=='response.output_text.delta': f.write(event['delta']);f.flush()
        if h in ('error','response.failed','response.completed','response.incomplete'):
            msg=event.get('response') or {}
            meta.update({k:msg.get(k) for k in ('id','model','status','usage')})
            meta['stop_reason']=(msg.get('incomplete_details') or {}).get('reason') or h
            meta['finished']=h=='response.completed' and meta.get('status')=='completed'
            break
    return meta
def send():
    import io
    data=wire()
    body=json.loads(data)
    assert body==dict(model='gpt-6.3-astra',input=q,max_output_tokens=128000,reasoning={'effort':'max'},stream=True,store=False)
    assert digest(data)=='ef84edab2308458367c9778b18dcbc3a34717a434baf46ded774e8c544fb080f'
    assert digest(q.encode())=='4e45b28a847241007f50912032d0ab708806b8fe1848d5e18e167631474aea73'
    print('literal English only, chars',len(q),'prompt',digest(q.encode()),'wire',digest(data),'model',body['model'],body['reasoning'],body['max_output_tokens'])
    f=io.StringIO()
    sim=[{'type':'response.output_text.delta','delta':'abc'},{'type':'response.completed','response':{'model':m['openai'],'status':'completed'}}]
    assert consume([b'data: '+json.dumps(t).encode() for t in sim],f)['finished'] and f.getvalue()=='abc'
    print('offline test passed',flush=True)
    if len(sys.argv)==1:return 0
    assert sys.argv[1:]==['submit-english-once']
    url='https://api.openai.com/v1/responses'
    req=urllib.request.Request(url,headers={'Content-Type':'application/json','Accept':'text/event-stream','Authorization':'Bearer '+os.environ['OPENAI_API_KEY']},data=data,method='POST')
    op=urllib.request.build_opener(NoRedirect)
    assert req.data==data
    meta={k:v for k,v in body.items() if k!='input'}
    meta.update(dict(url=url,utc=now(),payload_sha256=digest(req.data),prompt_sha256=digest(q.encode()),source='literal English only'))
    save(R/'openai_wire.json',meta)
    print(meta,flush=True)
    dest=P/'openai_answer.md'
    result={'finished':False}
    transcript=io.StringIO()
    try:
        with dest.open('x',encoding='utf-8',newline='') as f,op.open(req,timeout=3200) as h:
            class Sink:
                def write(self,x): transcript.write(x);f.write(x)
                def flush(self): f.flush()
            result['http']=h.status
            result.update(consume(h,Sink()))
    except urllib.error.HTTPError as exc:
        result.update({'http':exc.code,'exception':'HTTPError'})
    except Exception as exc:
        result.update({'exception':type(exc).__name__})
    final=transcript.getvalue().encode()
    result.update({'end_utc':now(),'text_bytes':len(final),'text_sha256':digest(final)})
    save(R/'openai_usage.json',result)
    print(result,flush=True)
    return 0 if result['finished'] and final else 2
if __name__=='__main__':sys.exit(send())
"""Audit the consultation against aggregate results. No external call, no instance data."""
import runpy, contextlib, hashlib, json, io
from pathlib import Path
D=Path(__file__).resolve().parent
recv=json.loads((D/'RECEIPT_MODELS.json').read_text(encoding='utf-8-sig'))
for name,key in [('QUESTION_MODELS.md','question_sha'),('request.json','request_sha'),('ANSWER_MODELS.md','answer_sha')]:
    assert hashlib.sha256((D/name).read_bytes()).hexdigest()==recv[key]
assert recv['complete'] and recv['model']=='claude-fable-5-2' and recv['status']==200 and recv['reason']=='end_turn'
print('Single API receipt: question, request and response file hashes match; complete',recv['model'])
with contextlib.redirect_stdout(io.StringIO()):
    g=runpy.run_path(str(D/'verify_models.py'))
pos=lambda x:max(x,0)
for x in range(-3,4):
    for y in range(-3,4):
        a=pos(x)-pos(y); b=pos(-y)-pos(-x)
        assert pos(a)==pos(x-max(0,y)) and pos(-a)==pos(y-max(0,x))
        assert pos(b)==pos(min(x,0)-y) and pos(-b)==pos(min(0,y)-x)
        assert a+b==x-y and pos(x-y)==pos(a)+pos(b) and pos(y-x)==pos(-a)+pos(-b)
print('Exact branch examples: all 49 integer pairs incl. ties passed')
for k in ('a','w'):
    data=g[k];r=data[-1];n=r['D'];v=r['absD'];s=r['s']
    x=r['xp']+r['hs'];y=r['yp']+r['hn'];j=(x+y-v)/2
    g['near'](j,r['shared_up']+r['shared_down'])
    print(k,'net/absolute %',100*n/v,'positive+negative ratio',v/n,'gap if pure nonnegative scaling',abs(x-y))
    print(k,'overlap magnitude',j,'relative to X and Y %',100*j/x,100*j/y)
    print(k,'N vs best(C,S)',-n-r['hs'],'S vs best(C,N)',r['R'],'action %',s*100,'minimum X=0 % any seed',100*(1-max(d['s'] for d in data[:3])))
    print(k,'on A per acted mean',*[u+'='+str(r[u]/s) for u in ('p','ca','X','xp','hs')],'on A bounds for W2 contribution',r['low_A'],r['high_A'])
    print(k,'N only perfect, 5%, 10% loss of beneficial magnitude',*[(n+f*r['yp'])/r['hn'] for f in [0,.05,.1]])
    print(k,'net when veto 25% harm at 5% gain cost; N only then symmetric',n-.25*r['hn']+.05*r['yp'],n-.25*r['b']-.05*r['a'])
    print(k,'direct share B,W4,W2 of total in WOMD, %')
    base={'a':6.536,'w':2.088}[k]
    print(k,'approx using displayed B',*(100*c/(base+r['X']) for c in [base,r['Y'],n]),'W4 over W1',100*r['Y']/r['X'])
print('AB dated displacement summaries: upper group W2 + rest',float(g['act'][7][10]),float(g['act'][7][8])-float(g['act'][7][10]))
print('All tests OK. Derived descriptions only. No refitting or inference.')

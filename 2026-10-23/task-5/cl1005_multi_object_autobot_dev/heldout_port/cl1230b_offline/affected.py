"""CL1230B only. Reuse the reviewed fixture, actual band imports and toy authority."""
from pathlib import Path
import sys
sys.path.append(str(Path('../cl1230_interfaces').resolve()))
src=Path('../cl1230_interfaces/test_interfaces.py').read_text(encoding='utf8')
def reuse(start,end):
    a=src.index(start)
    exec(compile(src[a:src.index(end,a)],'reviewed fixture','exec'),globals())
reuse('import ast,copy','for kind in (')
reuse("check=parts('../cl1220_offline","binding=provider.prepare")
from test_q6 import reject
reject(lambda:provider.prepare(run,pop,S.PURPOSE,caller_run='d'*64))
reject(lambda:signed().preflight(S.PURPOSE,run.root,p.order,p.release,caller_run='d'*64))
assert auth.events==[]
provider=Provider(signed(),history,stats,tok,check.found)
binding=provider.prepare(run,pop,S.PURPOSE,caller_run='a'*64)
print('PASS independent caller mismatch refused at provider and session before count, match accepted')
reuse('loss={s:',"want={c:")
primary=S.primary_adapter(tab,m,pop)
def view(g,registered=reg):
    return S.summarize(pop,(tuple(keys),g),loss,stats,primary,registered=registered)
out=view(binding[1])
ref=parts('../cl1230_interfaces/scene.py',['summarize'],SYSTEMS=S.SYSTEMS,
          require=S.require,defaultdict=S.defaultdict,mean_rows=S.mean_rows,fsum=S.fsum,
          hierarchical=S.hierarchical,paired=S.paired,pair=S.pair)
assert out==ref.summarize(pop,binding,loss,stats,primary)
print('PASS full support result equals reviewed output including both bands and paired contrasts')
small=binding[1].copy()
small[(small==2)&(day>=4)]=1
def coverage_only(v):
    assert set(v)=={'coverage'} and len(v['coverage'])==3
    assert all(set(entry)=={'windows','days','recordings'} for entry in v['coverage'])
sparse=view(small)
coverage_only(sparse)
assert sparse['coverage'][2]['days']==4
wrong=copy.deepcopy(reg)
wrong['S-N6']['average']['point']+=1
try:view(small,wrong)
except ValueError:pass
else:raise AssertionError
print('PASS single 4-day hidden high bin: coverage only, wrong F0 still refused internally')
prior=pop.L.copy()
pop.L=prior.copy()
# Middle bin has zero E for every window. Preserve losses and registered comparison.
pop.L[(binding[1]==1)&(day>=4)]=0
coverage_only(view(binding[1]))
pop.L=prior.copy()
pop.L[(binding[1]==1)&(day>=4)]=2
coverage_only(view(binding[1]))
print('PASS sparse opportunity and its complement: no p, E, conditional, masses, composition or contrasts')
pop.L=prior.copy()
pop.L[(binding[1]==0)&(day<4)&(prior>0)]=27
pop.v0[0]=6
partial=view(binding[1])
assert all('speed' not in entry and 'L' not in entry for entry in partial['bins'])
assert partial['high_low']==out['high_low']
pop.L=prior
pop.v0[0]=1
print('PASS sparse composition vector withheld across bins; supported contrasts unchanged')
import io,zipfile,audit
from unittest.mock import patch
from isolation import Ordinary
ns=Ordinary(p,auth)
t=tok['date'][0].replace(b'-',b'')
assert audit.planted_dates(tok['date']) and all(check.planted(tok).values())
def scan(data):
    for file in ('check_run.py','check_run_2.py'):
        from isolation import guard
        f=parts(file,['walk'],guard=guard,namespace=ns)
        with patch('builtins.open',side_effect=lambda *args:io.BytesIO(data)),patch('os.path.isfile',return_value=True),patch('os.walk',return_value=[]):
            report=audit.ordinary(['/run/fake/RESULTS_DESCRIPTIVE.json'],tok,f.walk,audit.found)
            reject(lambda:audit.ordinary(['/sealed/fake'],tok,f.walk,audit.found))
        assert t.decode() not in json.dumps(report)
        yield report
for blob,ok in [(b'1'+t+b'2 3'+t+b'4',True),(b'_'+t+b'1 1'+t+b'_',False),(t+b' '+t,False)]:
    reports=list(scan(blob))
    assert reports[0]==reports[1] and reports[0]['ok']==ok and len(reports[0]['hits'])==2
    print('ordinary',json.dumps(reports[0]['hits']), 'raw strict',reports[0]['strict']['date'],'edited',reports[0]['edited']['date'],'accepted',ok)
stream=io.BytesIO()
with zipfile.ZipFile(stream,'w',compression=zipfile.ZIP_DEFLATED) as z:
    z.writestr('toy',b'1'+t+b'_ '+tok['recording'][0])
evidence=[]
with patch.object(S,'serialize',return_value=stream.getvalue()):
    try:provider.retain(loss,n,evidence.append)
    except audit.Detection as err:assert evidence==[err.report]
    else:raise AssertionError
assert len(evidence[0]['hits'])==2 and not auth.events
assert all('member#0' in h['location'] for h in evidence[0]['hits'])
assert t.decode() not in json.dumps(evidence) and tok['recording'][0].decode() not in json.dumps(evidence)
print('memory refusal before reservation',json.dumps(evidence[0]['hits']))
# A fresh independent toy session for the successful path.
provider=Provider(signed(),history,stats,tok,check.found)
provider.prepare(run,pop,S.PURPOSE,caller_run='a'*64)
events=[]
receipt=provider.retain(loss,n,events.append)
assert events[0]['ok'] and receipt['counts']==[1,2]
print('PASS in-memory evidence before stop; separate clean fixture uses provisional two reservations')

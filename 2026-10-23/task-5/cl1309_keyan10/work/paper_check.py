"""Constructed numeric summaries only, isolated from all real loaders."""
from context9 import *
from types import SimpleNamespace as NS
import sys,ast,copy
sys.path[:0]=[str(R/'k31'),str(R8),str(R8/'k31'),str(dev8)]
import paper1309 as p
# Borrow only the existing arithmetic fixture definitions. No candidate invocation.
fixture=identify('XR12').read_text('utf8')
fixture=fixture[fixture.index('import numpy as np'):fixture.index('for ix in masks:')]
fixture=fixture.replace("sys.path[:0]=[str(R),str(R/'k31'),str(dev8)]",'')
exec(compile(fixture,'<CL1308 arithmetic definitions>','exec'))
def refused(thunk):
    try:thunk()
    except (ValueError,KeyError):return
    raise AssertionError
def make(ix,pending):
    items=[k31(i,ready=(i!=pending)) for i in ix]
    ready=[t['seed']for t in items]
    j=dict(passing=ready,model='NDPNet',gates=[{'pass':i in ix}for i in range(3)],label='fixture',n_passing=len(ix),
           status='archive only' if not ix else 'seed only' if len(ix)==1 else 'joint',
           per_seed={str(t['seed']):env['ws']([t],M,False)for t in items})
    if len(ix)>=2:j.update(env['ws'](items,M,True))
    z=basis1308.combine(items,j,M,env['VIEWS'][0],draws)
    return j,z
for ix in masks:
    j,z=make(ix,None)
    for model in ('NDPNet','DenseTNT'):
        j['model']=model
        a=p.build(j,z)
        assert len(a.groups)==len(ix)+int(len(ix)>1)
        for section in a.groups:
            assert len(section.values)==8 and [v.field for v in section.values]==list(dual.COLUMNS)
            assert all(v.state is None for v in section.values if section.group=='seed' or v.field in dual.DESCRIPTIVE)
            for cell in section.values:
                mu=ref(np.mean([expected(p.SEEDS.index(i))[cell.field]for i in section.members],axis=0))
                np.testing.assert_allclose((cell.point,*cell.a95),mu,rtol=0,atol=1e-12)
j,z=make((0,1),1)
a=p.build(j,z)
assert [[v.field for v in g.values if v.point is None]for g in a.groups]==[[],['W3','B_minus_W3'],['W3','B_minus_W3']]
z1=copy.deepcopy(z);z1['joint'].pop('W1')
refused(lambda:p.build(j,z1))
z1=copy.deepcopy(z);z1['per'][p.SEEDS[0]]['N6']['point']+=1
refused(lambda:p.build(j,z1))
refused(lambda:p.build(dict(j,gates=j['gates'][:2]),z))
refused(lambda:p.build(dict(j,passing=j['passing'][::-1]),z))
src=identify('YK00').read_text('utf8')
assert src.index('receive=runtime.paper_summary')<src.index('with runtime.reserve(')
assert src.index('j.pop("_private_decomp")')<src.index('paper=paper1309.build')<src.index('write_bytes(encode(j))')<src.index('need(receive(pin,paper) is True')<src.index('j["_private_decomp"]=private_decomp')
out('k31/ALGEBRA.txt','Internal, constructed values only. No formal reader run, no caller privilege and no publication.\nPASS 8 masks x 2 model names. All 8 mm gains, point and paired A95, including one-passer, two-passer and zero-passer cases. Same matrix as CL1308.\nPASS W3 missing on one seed: withhold that W3 and B-W3 plus pooled counterparts only. Four invalid handoffs rejected.\nStatic order: resolve local recipient pre-access, consume same-call paper table before return. Neither JSON schema changed. Live recipient and formal binding untested.\n')
print('PASS')

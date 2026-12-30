import sys, math, difflib
from pathlib import Path
from hashlib import sha256
D=Path(__file__).resolve().parent
def same(k,x,y):
    print(k,'observed',x,'expected',y)
    if x!=y: raise ValueError(k)
def reject(k,fn,why):
    try: fn()
    except ValueError as e: same(k,str(e),why)
    else: raise ValueError('accepted '+k)
old=D.parent/'single_n.py'
new=D/'single_r3.py'
def verify():
    same('joint',sha256(old.read_bytes()).hexdigest(),'98f31a20eb5c9c76fb4ae78fd860acc933e253ea0d2c7d0af8522e9de327ba2a')
    same('candidate',sha256(new.read_bytes()).hexdigest(),'cbeded58a8fdc023edbd29bb668af3f5d492fd665d5f2763a743091753b9ead9')
verify()
with (D/'records'/'binding.diff').open('x',encoding='utf-8',newline='\n') as f:
    f.writelines(difflib.unified_diff(old.read_text().splitlines(True),new.read_text().splitlines(True),old.name,new.name))
sys.path.insert(0,str(D))
import single_r3 as x
o,link,ctx,fn=x.load()
fit=sys.modules['fit_n_r3']
same('linked',(link is sys.modules['link_n'],ctx.reader is o.q.old,ctx.name,ctx.job is o.job,fn is fit.teacher,'fit_n_final' in sys.modules),(True,True,'NDPNet',True,True,False))
same('fit source',sha256(Path(fit.__file__).read_bytes()).hexdigest(),'e7494f82a46ad9b74e974c3d9485aee62cf7fae867b0a8a9fad2f85d9e4e9f3a')
same('owner callback',callable(x.owner_call(o,ctx,fn,None,x.Budget(x.NAME,1,1))),True)
reject('substituted callback',lambda:x.owner_call(o,ctx,lambda *v:None,None,x.Budget(x.NAME,1,1)),'teacher-version')
same('math',fit.grid.grid_thresholds.__globals__.get('math') is math,True)
same('empty grid',list(fit.grid.grid_thresholds([])),list(enumerate([math.inf]*10+[-math.inf,0.])))
pair=dict(W3='coarse',fine_W='detail')
same('distinct fields',(ctx.job.distinct(pair),pair['W3'],pair['fine_W']),(None,'coarse','detail'))
reject('remove detail',lambda:ctx.job.distinct(dict(W3='coarse')),'two-W-fields')
same('meter slots',len(ctx.job.control.LABELS),19)
x.pinned(True)
verify()
print('RESULT: PASS')

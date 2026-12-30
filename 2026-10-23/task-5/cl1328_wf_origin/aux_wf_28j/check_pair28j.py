"""First checks of new 28J functions. Use only invented in-memory objects."""
import ast
import hashlib
import math
from collections import namedtuple
from pathlib import Path
import sys
from types import SimpleNamespace as NS, ModuleType
import numpy as np

D=Path(__file__).resolve().parent
R=D/'records'
T=D.parents[1]


def check(label,expected,value):
    ok=expected==value
    if isinstance(expected,float) and isinstance(value,(int,float,np.floating)):
        ok=math.isclose(expected,value,rel_tol=0.,abs_tol=1.e-12)
    print(label,'expected',repr(expected),'observed',repr(value),'MATCH' if ok else 'HOLD',file=out,flush=True)
    if not ok:
        raise SystemExit(2)


def reject(code,fn,*args):
    try:
        fn(*args)
    except ValueError as e:
        check('reject '+code,code,str(e))
    else:
        check('reject '+code,code,None)


def source(path,pin):
    raw=path.read_bytes()
    check(path.name,pin,hashlib.sha256(raw).hexdigest())
    return raw


def module(name,pin):
    f=D/(name+'.py')
    m=ModuleType(name)
    sys.modules[name]=m
    exec(compile(source(f,pin),str(f),'exec'),m.__dict__)
    return m


def types_only(name,pin,fields):
    # Interpret literal namedtuple declarations only, never run an old module.
    items={}
    for n in ast.parse(source(T/name,pin)).body:
        if not isinstance(n,ast.Assign) or len(n.targets)!=1 or not isinstance(n.targets[0],ast.Name):
            continue
        k=n.targets[0].id
        if k in fields and isinstance(n.value,ast.Call) and getattr(n.value.func,'id',None)=='namedtuple':
            items[k]=namedtuple(*[ast.literal_eval(x) for x in n.value.args])
    check('literal declarations',sorted(fields),sorted(items))
    return NS(**items)


def scene(i,L):
    def token(n):
        return 'paper-%02d-%02d'%(i,n)
    slots=tuple(token(n) for n in range(32)) if L else (token(0),)+(None,)*31
    return 'paper-s%d'%i,'paper-w%d'%(9-i),slots,tuple(token(40+j) for j in range(L))


def frame_order(full,idx):
    return n.layout(full,NS(ids=tuple(full[i][0] for i in idx),store=idx),a.Frame)


def ctx(s,g='paper-small'):
    return a.Context(g,'paper-'+s,'paper-wt'+s,'paper-zero'+s)


def keys(c):
    # Independent direct row construction in paired_r3 format.
    return ((0,-1,-1,None,None),)+tuple((1,i,-1,c.slots[i],None) for i in range(1,c.k+1))+tuple(
        (2,i,j,c.slots[i],y) for i in range(1,c.k+1) for j,y in enumerate(c.outs))


def clean_rows(order,gains):
    rows=[]
    for k,i in enumerate(order.selected):
        c=order.cache[i]
        grid=keys(c)
        v=[20.]+[1.]*c.k+[20.-x for x in gains[k]]+[20.]*(c.k*len(c.outs)-len(gains[k]))
        rows.append((c.frame.recording_id,c.slots,c.outs,grid,np.array(v,dtype=float)))
    return rows


def pos(i):
    return w.Position(i,i//128,i%128)


def loss(x):
    return a.Loss(float(x),0.,0.)


def perturb(b,amp,gs):
    selected={i:j for j,i in enumerate(b.layout.selected)}
    windows=[]
    for i,c in enumerate(b.layout.cache):
        j=selected.get(i)
        if j is None:
            windows.append(a.Window(c.frame,i,c.k,len(c.outs),(),None,None,None,None,None))
            continue
        base=21.+(0,1,5)[j]
        actions=[]
        for k,v in enumerate(keys(c)):
            entry=w.Physical(pos(k),('S0','D','R')[v[0]],*v[1:])
            off=k-1-c.k
            g=(0 if k==0 else 19 if k<=c.k else gs[j][off] if off<len(gs[j]) else 0)
            actions.append(a.Action(entry,0,loss(base-g),loss(g)))
        # Expected B winner indices are supplied by hand from the clean table.
        fixed=(32,33,0)[j] if b.rows[j].peak!=0 else 0
        windows.append(a.Window(c.frame,i,c.k,len(c.outs),tuple(actions),loss(base),
                       loss(max([0]+list(gs[j]))),actions[fixed],None,None))
    part=a.Part((b.context.seed,'N2',amp,('0.01','0.1')[amp]),tuple(windows))
    return a.Computed(b.context,(part,))


def change(computed,i,**attrs):
    p=computed.parts[0]
    ws=list(p.windows)
    ws[i]=ws[i]._replace(**attrs)
    return computed._replace(parts=(p._replace(windows=tuple(ws)),))


def search_packet(b,m,i):
    windows=[]
    for c in b.layout.cache:
        k=len(c.outs)
        actions=[]
        for q in range(31*k):
            g={0:-2,32:7,992:6}.get(q,0)
            e=w.Noise(pos(q),q,q%k if m=='N1' else None,())
            actions.append(a.Action(e,0,loss(20-g),loss(g)))
        windows.append(a.Window(c.frame,c.qrow,c.k,k,tuple(actions),loss(20),loss(7 if k else 0),None,None,None))
    return a.Computed(b.context,(a.Part((b.context.seed,m,i,('0.1','0.3','1.0','3.0')[i]),tuple(windows)),))


def run():
    full=tuple(scene(i,L) for i,L in enumerate((2,1,0,2)))
    order=frame_order(full,(3,0,2))
    ga=((0,4,4),(),())
    gb=((6,1,0,-2,6),(0,4,-1),())
    gc=((0,0,0,5),(5,5),())
    gp=((2,-3,8,1),(5,1),())
    empty=((),(),())
    A,B,C=(n.original(ctx(s),order,clean_rows(order,g)) for s,g in zip('ABC',(ga,gb,gc)))
    group=(A,B,C)
    check('final cache offsets',(3,0,2),order.selected)
    check('S0/D/R, slot before candidate and explicit abstention',((33,0,0),(32,33,0),(35,32,0)),
          tuple(tuple(v.winner.position for v in u.rows) for u in group))
    ref=n.reference(a,B,0,None)
    check('reference uses existing winner class',a.Winner(32,('R',1,0,'paper-03-01','paper-03-40')),ref.winner)
    part=perturb(B,1,gp)
    col=n.n2(B,part,1,group)
    check('matched nonabstentions',{'paper-A':1,'paper-B':2,'paper-C':2},col.counts)
    check('preserve negative action payoff',-3.,col.values[0]['dp','paper-A'])
    check('match final frame ids',(3,0,2),tuple(f.ordinal for f in col.frames))
    z,s=p.point(col)
    for k,x in [(('Q','paper-A'),1/10),(('Q','paper-C'),-1/5),(('Qp','paper-A'),-3/13),
                (('Qp','paper-C'),6/13),('R',3/13),('one_minus_R',10/13),('T',-1/20),
                ('S',73/273),('Tp',3/26),('Sp',3/23),('hp_over_h',13/10),
                ('same',0.),('native_abs',3.),('cross_rank',1.)]:
        check('N2 '+str(k),x,z[k])
    check('rank support',2,s['rank'])
    m=n.n2(B,perturb(B,0,gb),0,group)
    r0=p.point(m)[0]
    check('other amplitude',(1.,1.,False),(r0['R'],r0['Sp'],'S' in r0))
    check('ties in ranks',-1.,n.rankcorr([0.,0.,1.],[1.,1.,0.]))
    check('not a hit on empty replacement',2,s['same'])
    miss=n.Missing(C.context,'paper-absent')
    x=p.point(n.n2(B,part,1,(A,B,miss)))[0]
    check('missing source retains R',3/13,x['R'])
    check('no single-source substitute',(None,)*4,tuple(x[k] for k in ('T','S','Tp','Sp')))
    flat=n.original(B.context,order,clean_rows(order,empty))
    y=p.point(n.n2(flat,perturb(flat,1,gp),1,(A,flat,C)))[0]
    check('zero h',(0.,None,None,2),(y['R'],y['T'],y['hp_over_h'],y['constant']))
    y=p.point(n.n2(B,perturb(B,1,empty),1,group))[0]
    check('zero hp',(None,None,None,None,0.),tuple(y[k] for k in ('R','Tp','Sp','S','hp_over_h')))
    identical=tuple(n.original(ctx(k),order,clean_rows(order,gb)) for k in 'ABC')
    x=p.point(n.n2(B,perturb(B,1,gb),1,identical))[0]
    check('T and Tp at unity',(1.,1.,None,None),(x['T'],x['Tp'],x['S'],x['Sp']))
    draws=np.array([[0,0,2],[1,1,0],[2,2,2]],dtype='<i8')
    ordinary={'paper-'+s:NS(source='paper-'+s,target='paper-B',swap=swap,prefix=prefix)
              for s,swap,prefix in [('A',(1/3)/(10/3),(1/6,1/14)),('C',(-2/3)/(10/3),(-1/3,-1/7))]}
    e=p._kernel(col,draws[:2],draws[:2],ordinary)
    for j,wgt in enumerate((.00625,.99375)):
        check('R paired '+str(j),2/9+wgt*(1/4-2/9),e.bands['R'][j])
        check('reverse '+str(j),1.-e.bands['R'][1-j],e.bands['one_minus_R'][j])
    check('point-only',False,'hp_over_h' in e.bands or 'cross_rank' in e.bands)
    check('T repeats',-1/12+.00625*(-1/28+1/12),e.bands['T'][0])
    e=p._kernel(col,draws,draws[:2],ordinary)
    check('one bad draw',(1,None,3/13),(e.undefined['R'],e.bands['R'],e.point['R']))
    check('unaffected band',True,e.bands['native_abs'] is not None)
    reject('INDEX_PREFIX',p._kernel,col,draws,draws[1:],ordinary)
    other=dict(ordinary)
    other['paper-A']=NS(source='paper-A',target='paper-B',swap=(1/3)/(10/3),prefix=(1/6,1/13))
    reject('ORDINARY_PREFIX',p._kernel,col,draws,draws[:2],other)
    reject('DRAW_COUNT',p.paired,col,col.frames,draws,draws[:2],ordinary)
    reject('THREE_STATUS',n.n2,B,part,1,(A,B))
    reject('MISSING_REASON',n.n2,B,part,1,(A,B,miss._replace(reason='')))
    reject('FINAL_ORDER',n.layout,full,NS(ids=tuple(x[0] for x in full),store=(3,1,2,0)),a.Frame)
    bad=clean_rows(order,gb)
    reject('ORIGINAL_COUNT',n.original,B.context,order,bad[:-1])
    bad[0]=bad[0][:3]+(bad[0][3][:-1]+bad[0][3][-2:-1],bad[0][4])
    reject('ORIGINAL_GRID',n.original,B.context,order,bad)
    bad=clean_rows(order,gb)
    bad[0][-1][5]=float('nan')
    reject('SCALARS',n.original,B.context,order,bad)
    row=part.parts[0].windows[3]
    reject('FIXED',n.n2,B,change(part,3,fixed=row.actions[34]),1,group)
    wrong=row.actions[32]._replace(entry=row.actions[32].entry._replace(candidate_id='paper-wrong'))
    reject('PERTURBED_GRID',n.n2,B,change(part,3,actions=row.actions[:32]+(wrong,)+row.actions[33:]),1,group)
    reject('SHARE_ROW',n.n2,B,change(part,3,share_row=0),1,group)
    reject('CONTEXT',n.n2,B,part._replace(context=A.context),1,group)
    reject('PART',n.n2,B,part,0,group)
    reject('WINDOW',n.n2,B,change(part,2,frame=row.frame),1,group)

    large=frame_order((scene(0,33),scene(1,0)),(0,1))
    base=tuple((c.frame,20.,14. if c.outs else 0.) for c in large.cache)
    b=p.search_base(ctx('B','paper-curve'),large,base)
    bb=p.search_base(ctx('B'),large,base)
    packets=[]
    for m,aligned in [('N1',6.),('N1b',7.)]:
        job=search_packet(b,m,1)
        result=n.w07_curve(b,job,m,1)
        check('q gap',0.,result.values[1]['P'])
        e=p._kernel(result,np.array([[0,1],[0,0]],dtype='<i8'),np.array([[0,1]],dtype='<i8'),{})
        for k,x in [('P',3.5),('rho',.5),('signed',11/2046),('worst',1.),('aligned',aligned)]:
            check(m+' '+k,x,e.point[k])
        check('aligned support and band',(1,(aligned,aligned)),(e.support['aligned'],e.bands['aligned']))
        check('one curve, no first point',e,p.curve_points(None,(e,None,None))[1])
        packets.append(e)
    small=n.w06_search(bb,search_packet(bb,'N1',0),'N1')
    check('small isolated',.5,p.point(small)[0]['rho'])
    reject('CURVE_INDEX',n.w07_curve,b,job,'N1b',0)
    reject('ROUTE',n.w06_search,b,job,'N1b')
    reject('CURVE_ORDER',p.curve_points,None,(None,packets[0],None))
    q=job.parts[0].windows[0].actions
    badq=q[0]._replace(entry=q[0].entry._replace(q=1))
    reject('Q',n.w07_curve,b,change(job,0,actions=(badq,)+q[1:]),'N1b',1)
    reject('BASE_COUNT',p.search_base,b.context,large,base[:-1])
    print('RESULT: PASS',file=out)


with (R/'checked.txt').open('x',encoding='utf8',newline='\n') as out:
    n=module('noise28j','65a34c6afe5867dd05ea26c42e683ea6e610956dce14bb09e60b8e1e77e95b12')
    p=module('paired28j','6fcb9ef434617be2d3b9d790d38e50d154f74b5304de98d1bacccb3d04eee612')
    a=types_only('cl1328_wf_origin/aux_28i/consume28i.py','7f794ab5ccfbacbb79ca403f575b9524d3c91be4a1658856c7c66f40676cd9e2',
                 'Frame Context Reference Winner Loss Action Window Part Computed'.split())
    w=types_only('cl1328_wf_origin/aux_w05_index28/window_index.py','e082079e714dc5f346e9460a1e7341c42a3a4ff4a84223e66fd9ec6dc9a55e9a','Position Physical Noise'.split())
    run()

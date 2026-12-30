"""New independent 28I oracle. Never imports the consumer or the earlier tests."""
from pathlib import Path
import json
from math import hypot
D=Path(__file__).resolve().parent/'records'
SELS=[('N1',i,x) for i,x in enumerate(['0.1','0.3','1.0','3.0'])]
SELS+= [('N1b',i,x) for i,x in enumerate(['0.1','0.3','1.0','3.0'])]
SELS+= [('N2',0,'0.01'),('N2',1,'0.1')]
SHAPES=((31,9),(2,0),(31,2))


def eq(label,expected,got):
    print(label,'expected',expected,'observed',got,file=out,flush=True)
    if expected!=got:
        raise AssertionError(label)


def table(m,k,L):
    entries=[]
    if m=='N2':
        entries.append(['S0',-1,-1,None,None])
        for o in range(1,k+1):
            entries.append(['D',o,-1,'paper-slot%d'%o,None])
    ang=0
    for o in range(1,k+1):
        for i in range(L):
            if m=='N2':
                entries.append(['R',o,i,'paper-slot%d'%o,'paper-spare%d'%i])
            elif m=='N1':
                entries.append([len(entries),i,[[o,'paper-slot%d'%o,ang]]])
                ang+=1
            else:
                moved=[]
                for s in range(1,k+1):
                    moved.append([s,'paper-slot%d'%s,ang])
                    ang+=1
                entries.append([len(entries),None,moved])
    return entries


def ade(u,odd):
    # Unit error vector is vertical for ten frames and a 6-8-10 triangle for twenty.
    p=(0.,0.,.25,0.,.25,.5) if odd else (.25,.25,.25,.125,.125,0.)
    row=[]
    for d in (2,0,1,5,4,3):
        a=u+d
        sums=0.
        for tick in range(30):
            tx,ty=tick-7,11-tick
            x,y=(tx,ty-4*a) if tick<10 else (tx-6*a,ty+8*a)
            sums+=hypot(x-tx,y-ty)
        row.append(sums*1000/30)
    mode=p.index(max(p))
    return mode, [row[mode],sum(x*y for x,y in zip(p,row)),min(row)]


def numeric(s,t,i,menu):
    kind,a,_=t
    b=29+i+s*3
    n2=kind=='N2'
    base=ade(18+a+i+s*3 if n2 else b,False)[1]
    actions=[]
    best=[0.]*3
    deletes=[0.]*3
    for q,key in enumerate(menu):
        if n2:
            if key[0]=='S0': u=18+a+i+s*3
            elif key[0]=='D': u=2+key[1]
            elif key[1:3]==[11,6]: u=35+a
            elif key[1:3]==[25,8]: u=4+a
            elif key[1:3]==[31,1]: u=8
            else: u=40+key[1]+key[2]
        else:
            u=45+q
            if q==127: u=14
            if q==128: u=6
            if q==256: u=5
            if q==61: u=7
            u+=a+(1 if kind=='N1b' else 0)
        mode,loss=ade(u,q in (128,256))
        gains=[x-y for x,y in zip(base,loss)]
        actions.append([mode,loss,gains])
        if n2 and key[0]=='D':
            deletes=[max(x,y) for x,y in zip(deletes,gains)]
        elif not n2 or key[0]=='R':
            best=[max(x,y) for x,y in zip(best,gains)]
    fixed=(128,0,93)[i] if n2 else None
    return dict(baseline=base,actions=actions,peak=best,fixed=fixed,
                hdel=(deletes if i!=1 else [0.]*3) if n2 else None,
                hdelall=deletes if n2 else None)


def run():
    menus={m:[table(m,k,L) for k,L in SHAPES] for m in ('N1','N1b','N2')}
    for name,rows in menus.items():
        eq(name+' totals',[311,3,94] if name=='N2' else [279,0,62],list(map(len,rows)))
    edges=(127,128,255,256)
    eq('single',[(15,1),(15,2),(29,3),(29,4)],
       [(menus['N1'][0][q][2][0][0],menus['N1'][0][q][1]) for q in edges])
    eq('all',[(3937,3967),(3968,3998),(7905,7935),(7936,7966)],
       [(menus['N1b'][0][q][2][0][-1],menus['N1b'][0][q][2][-1][-1]) for q in edges])
    eq('swap',[[11,5],[11,6],[25,7],[25,8]],[menus['N2'][0][q][1:3] for q in edges])
    eq('last physical',[31,1],menus['N2'][2][93][1:3])
    eq('unit tied',(0,[24000.,23000.,8000.]),ade(1,False))
    eq('unit unique',(5,[32000.,30000.,8000.]),ade(1,True))
    examples=[[[numeric(s,t,i,menu) for i,menu in enumerate(menus[t[0]])]
               for t in SELS] for s in range(3)]
    eq('shapes',[(10,3),(10,3),(10,3)],[(len(d),len(d[0])) for d in examples])
    eq('fixed remains negative',[-144000.,-143000.,-136000.],examples[0][8][0]['actions'][128][2])
    with (D/'expected.json').open('x',encoding='utf8',newline='\n') as f:
        json.dump(dict(menus=menus,selectors=SELS,examples=examples),f,allow_nan=False,separators=(',',':'))
    print('RESULT: PASS',file=out)


if __name__=='__main__':
    with (D/'reference.txt').open('x',encoding='utf8',newline='\n') as out:
        run()

"""28J one new connector, fixed synthetic input. No historical fixture or stored windows."""
from intake_j import checked, eq, receipt, t5, here
from pathlib import Path
import hashlib, sys, types
import numpy as np

BOUND = {
1: ["cl_mainline_coord_resume_20261226\\takeover\\DISPATCH_PARALLEL_28J.md","50e2011539102ad3d02f1ae22912b78db26aff5102c9eaee505d04de375160b8"],
2: ["cl_mainline_coord_resume_20261226\\takeover\\CLAIMS_DISPATCH_PARALLEL_28J.txt","e697e81efcf715ab1a7f1d2e26cc32142fbba352ae413940c068ae0fe7ba2408"],
10: ["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\aux_28i_recheck\\HANDOFF_MTR_A17_A18_28I_R2.md","946045f829f49837d0f47d577c3f5bf8e6e8fae09a57616c5f66bc61dcb039b0"],
15: ["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\aux_mt_28j\\intake_j.py","2d192b68ab37e231638a0a2ae24cf326d8ff8575282b6cf8bdd47b54a3f7f4d7"],
34: ["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\speed_remaining_pc_1228\\peer28.py","64a23dca0689fd55fc846e026f7b925a698304ed2e13acfaec9cfc1337cc768d"],
41: ["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\speed_remaining_pc_1228\\reduce_remaining28.py","c7b5cc5f4b7a903a50a5fe1253dfb35de147ffa85f0494c533e436b0166c06f5"],
42: ["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\postjoint_pc_1227\\post27.py","527b28de253313a97affcde67e4e8575cd7d6acb9db1a188dca83164409b27af"],
43: ["cl1329_keyan11\\b2_1226\\pc_fallback_folds_1226\\fallback.py","409c80c2bed8eb4f3b515158e57a6a420f689c0f1e2babeda045c7b583dbc046"],
45: ["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\aux_28i\\paired_i.py","573e4591ced867284b1486d092a7858f6310aa55bc5e148de96e20ecefd40ad4"],
82: ["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\aux_mt_28j\\a18_j.py","a1d60572020ecd4c3a5c60e56321d0997c716e95e97758a0ed76a15cd720b008"],
}
# Independent hand table in (n_O,n_U,signed C_O,signed C_U) order, seed-major.
BOOK = (
 ((2,1,-1,1),(3,2,-5,-3),(3,1,-5,3),(2,1,2,4),(3,2,-5,-3)),
 ((3,2,-7,-3),(3,1,-7,2),(2,1,-1,3),(3,2,-7,-3),(3,1,-7,5)),
 ((3,1,-9,1),(2,1,-4,2),(3,2,-9,-3),(3,1,-9,4),(0,0,0,0)))
FIELDS=('n_O','n_U','sum_C_F0_O_mm','sum_C_F0_U_mm')


def pin(i):
    path,h=BOUND[i]
    return checked(t5/path,h)


def local(i):
    p=t5/BOUND[i][0]
    b=pin(i)
    m=types.ModuleType('only_j_'+p.stem)
    sys.modules[m.__name__]=m
    m.__file__=str(p)
    exec(compile(b,str(p),'exec'),m.__dict__)
    return m


def ident(tag):
    return hashlib.sha256(('invented-j-'+str(tag)).encode()).hexdigest()


def sample(p):
    # Five positions per registered fold, interleaved by position. No speed field.
    names=tuple('paper-j-'+str(j) for j in range(2048))
    f=p.folds_of(names)
    groups=[[name for name,k in zip(names,f) if k==i][:5] for i in range(5)]
    ids=tuple(name for stripe in zip(*groups) for name in stripe)
    fold=np.tile(np.arange(5),5)
    eq('synthetic order to folds',p.folds_of(ids).tolist(),fold.tolist())
    own=np.repeat([True,True,True,False,True],5)
    axis=dict(ids=ids,folds=fold,own=own,index=ident('index'),order_sha256=p.ids_digest(ids))
    papers={s:ident(s) for s in p.SEEDS}
    items={}
    for z,seed in enumerate(p.SEEDS):
        # t0: S true with zero increment. t1: gate varies. t2: CG true.
        # t3: not replaceable. t4: S false. Last seed final fold has empty O.
        pos=np.repeat(np.arange(5),5)
        q=(z+fold)%3
        g=(pos==2) | ((pos==1)&(q==0)) | ((z==2)&(fold==4)&own)
        s=(pos==0) | ((pos==1)&(q==1)) | ((pos==2)&(q==2))
        d=(pos==4) | (pos==1)
        b=(pos==0) | (pos==2) | (pos==4)
        flags={p.C:own,p.G:g,p.S:s,p.D:d,p.N:b}
        v={k:x.astype('<f8') for k,x in dict(flags,replaceable=own).items()}
        base=np.arange(25,dtype='<f8')+80+z
        c=np.select([pos==0,pos==1,pos==2,pos==4],[fold+1,-fold-4,9,-2*(z+1)],default=0)
        t={'baseline':base,p.C:base+c,p.G:base+g*(z+2),
           p.S:base+s*np.where(pos==0,0,fold+1),
           p.D:base+d*(fold-3),p.N:base-b*(z+1),
           'S_choice':np.where(s,0.,-1.),'Sdonor_choice':np.where(d,0.,-1.)}
        counts={k:dict(acted=int(x.sum()),abstained=int((own&~x).sum()),
                       not_replaceable=int((~own).sum())) for k,x in flags.items()}
        h=dict(seed=seed,index=axis['index'],source=papers[seed],gate={'pass':True})
        items[seed]=((dict(h,unit='mm'),t),(dict(h,order_sha256=axis['order_sha256'],counts=counts),v))
    return axis,papers,items


def main():
    me,plan,proof=sys.argv[1:]
    def frozen():
        checked(Path(__file__),me)
        checked(here/'PLAN_A18_J.md',plan)
        receipt(checked(here/'CLAIMS_PLAN_A18_J.txt',proof),plan)
        for i in BOUND: pin(i)
    frozen()
    p,w,j=local(42),local(45),local(82)
    cases=[]
    def negative(label,fn,exc,reason):
        try:
            fn()
        except exc as bad:
            seen=str(bad)
        else:
            seen='accepted'
        eq(label,seen,reason)
        cases.append(label)
    axis,papers,items=sample(p)
    review=j.A18(p,w,**axis)
    # Complete all stand-alone comparisons before requesting the toy draw stream.
    book={}
    for z,seed in enumerate(p.SEEDS):
        (h,t),(head,v)=items[seed]
        pair=((h,{k:t[k] for k in ('baseline',p.C)}),
              (head,{k:v[k] for k in ('replaceable',p.C,p.G,p.S)}))
        cells={}
        for k,line in enumerate(BOOK[z]):
            n,u,co,cu=line
            expected=dict(zip(FIELDS,(n,u,float(co),float(cu))))
            value=review.one_fold(seed,k,papers[seed],pair)
            name='J1.%d.%d'%(z,k)
            eq(name,value,expected)
            w.reconcile(expected,value)
            key=FIELDS[(5*z+k)%4]
            wrong={**value,key:value[key]+1}
            negative(name+'.'+key,lambda:w.reconcile(expected,wrong),w.Mismatch,'review-values')
            cells[str(k)]=expected
        book[str(seed)]=cells

    # Only the new two-pair input adapter is exercised. One draw matrix, same object on both sides.
    draws=p.matrix(len(axis['ids']))
    kernel=p.shared()
    fb=kernel.mtr_fallback(records=items,passers=p.SEEDS,ids=axis['ids'],folds=axis['folds'],
                           order_sha256=axis['order_sha256'],index=axis['index'],receipts=papers,draws=draws)
    table=fb['table']
    reported=dict(fallback={k:table[k] for k in ('all','own')},
                  folds={k:r['fold_totals'] for k,r in table['seeds'].items()})
    ref=review.project(records=items,receipts=papers,draws=draws)
    eq('J2.all+own',ref['fallback'],reported['fallback'])
    eq('J2.full signed wire',w.reconcile(ref,reported),True)
    changed=draws.copy()
    changed[0,0]=(int(changed[0,0])+1)%changed.shape[1]
    negative('J2.draw',lambda:review.project(records=items,receipts=papers,draws=changed),
             p.Stop,'matrix-order')
    eq('J3.all-folds',ref['folds'],book)
    eq('J3.retained empty O',w.reconcile(book,reported['folds']),True)
    first=p.SEEDS[0]
    bad=dict(items)
    first_pair,(head,flags)=items[first]
    bad[first]=(first_pair,(dict(head,order_sha256=ident('other order')),flags))
    negative('J3.order',lambda:review.project(records=bad,receipts=papers,draws=draws),
             p.Stop,'unit-order')
    eq('single-field rejections',len(cases),17)
    frozen()
    print('A18 J END PASS',flush=True)


if __name__=='__main__':
    main()

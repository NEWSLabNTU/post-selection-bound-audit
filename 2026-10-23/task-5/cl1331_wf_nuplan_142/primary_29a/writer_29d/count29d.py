"""One new mixed-shape fixture and arithmetic on approved public counts only."""
import contextlib
from hashlib import sha256
import json
from pathlib import Path
import re
import sys
from types import ModuleType, SimpleNamespace as NS
import traceback
import numpy as np

D=Path(__file__).resolve().parent
R=D/'records'
WF=D.parents[1]
T=WF.parent
SEEDS=(20261006,20261007,20261008)


def check(label,got,want):
    print(label,'observed',got,'expected',want,flush=True)
    if got!=want:
        raise AssertionError(label)


def pin(p,h):
    raw=p.read_bytes()
    check(str(p.relative_to(T)),sha256(raw).hexdigest(),h)
    return raw


def load(name,p,raw):
    mod=sys.modules[name]=ModuleType(name)
    mod.__file__=str(p)
    exec(compile(raw,str(p),'exec'),mod.__dict__)
    return mod


def reject(label,fn,reason):
    try:
        fn()
    except ValueError as e:
        check(label,str(e),reason)
    else:
        raise AssertionError(label)


def constructed(b,post,six,transfer):
    # One short native window, one full native, one and two replacement columns.
    # Count from explicit arrays rather than the budget constants.
    rows=((2,0,1),(32,0,1),(63,1,2),(94,2,4))
    shape=b.dimensions(rows)
    check('mixed dimensions', (shape.windows,shape.actions,shape.replacements,shape.mask_total,
          shape.largest,shape.largest_r),(4,191,93,240,94,62))
    reject('single changed action count',lambda:b.dimensions(rows[:-1]+((93,2,4),)),'menu')
    reject('single changed mask width',lambda:b.dimensions(rows[:-1]+((94,2,3),)),'width')
    reject('single excessive credit',lambda:b.capture(shape,tp_credited=574,p7_credited=0),'credit')
    n=len(rows)
    h=NS(main=NS(keys=list(range(n)),issues={s:[None]*n for s in SEEDS}),s3=NS())
    parts={}
    def inc(k,x):
        parts[k]=parts.get(k,0)+x.nbytes
    for i,((count,l,_),typ) in enumerate(zip(rows,(bool,np.uint8,np.int16,np.int32))):
        h.main.next=i+1
        pred={s:(np.zeros((count,6,30,2),np.float32),np.zeros((count,6),np.float32),
                 np.zeros(count,np.int16)) for s in SEEDS}
        row=post.Capture._inputs(h,i,i,pred,np.zeros((30,2),np.float64),True,np.ones(30,typ),None)
        inc('target',row['target_xy'])
        inc('mask',row['mask30'])
        for s,(t,p,k) in row['predictions_by_seed'].items():
            m=np.zeros((count,3),np.float64)
            inc('trajectory',t)
            inc('probability',p)
            inc('winner',k)
            inc('metrics',m)
            choices=t[np.arange(32,count),k[32:]]
            inc('donor_swaps',choices)
            rc,_,arms,fde=six.empty(len(choices))
            inc('R_calibrated',rc)
            inc('R_fde',fde[1:])
            inc('S0_fde',fde[:1])
            inc('arms',arms)
            entry=transfer.extract(dict(key=i),dict(window_id=i,actions=range(count)),m)
            inc('native_R_copy',entry[3])
    cap=b.capture(shape,tp_credited=2,p7_credited=63)
    check('credited unique bytes',cap['total']-cap['net'],
          sum(x.nbytes for x in (np.empty((2,6,30,2),np.float32),np.empty((2,6),np.float32),
                                  np.empty((63,3),np.float64))))
    check('no assumed sharing',b.capture(shape)['net'],None)
    inc('donor_target',np.empty((n,30,2),np.float64))
    for s in SEEDS:
        inc('donor_six',np.empty((n,6,30,2),np.float32))
        inc('donor_top',np.empty(n,np.int16))
        inc('donor_eligible',np.empty(n,bool))
        for typ in (np.float64,np.float64,bool):
            inc('observer_true_prime_empty',np.empty(n,typ))
        for typ in (np.float64,)*4+(bool,):
            inc('donor_original',np.empty(n,typ))
        inc('donor_extra',np.empty(n,np.float64))
        for typ in (np.float64,bool,np.uint8):
            inc('donor_extra',np.empty((n,3),typ))
        inc('outcomes',np.empty((3,4,n),np.float64))
        inc('calibrated_H',np.empty(n,np.float64))
        inc('acted',np.empty(n,bool))
        inc('gain_and_H',np.empty(n,np.float64))
    for _ in transfer.DIRS:
        inc('gain_and_H',np.empty(n,np.float64))
        inc('transfer_parts',np.empty((5,n),np.float64))
    for _ in transfer.PAIRS:
        inc('pair_rho',np.empty(n,np.float64))
        inc('groups',np.empty((2,n),np.int8))
    inc('transfer_mask',np.ones(n,bool))
    inc('pair_targets',np.empty((n,30,2),np.float64))
    # One separate choice population, two old signatures, one genuinely new.
    for k,lens in [('choice_draws',(3,)),('old_draws',(4,2)),('new_draws',(1,))]:
        for days in lens:
            inc(k,np.empty((10000,days),np.int32))
    for name,copies in [('held_entries',1),('before_now',2),('parent_held',1)]:
        inc(name,np.empty((copies,n,14),np.uintp))
    parts['meter']=len(bytearray(64))
    prof=b.profile(shape,signatures={'D0':3,'D1':6,'D2':1},ptr=np.dtype(np.uintp).itemsize)
    for name,nbytes in parts.items():
        check(name,prof['parts'][name]['bytes'],nbytes)
    check('all non-body items',set(parts)=={k for k,v in prof['parts'].items()
          if not v['unit'].startswith('B_')},True)
    capkeys=('trajectory','probability','winner','metrics','target','mask')
    check('unique capture',cap['total'],sum(parts[k] for k in capkeys))
    def total(keys):
        return sum(parts[k] for k in keys.split())
    shared=cap['total']+total('held_entries before_now parent_held meter')
    six_out=total('R_calibrated R_fde S0_fde arms')
    donor=total('donor_target donor_six donor_top donor_eligible donor_swaps observer_true_prime_empty')
    transfers=total('native_R_copy gain_and_H transfer_mask')
    profiles=total('donor_original donor_extra outcomes')
    expected={'choice':shared+parts['choice_draws'],
              'donor_gather':shared+six_out+donor,
              'transfer_build':shared+six_out+profiles+transfers+total('acted pair_rho transfer_parts'),
              'extra_draws':shared+six_out+profiles+transfers+total('calibrated_H groups old_draws new_draws'),
              'bilateral_reduce':shared+transfers+total('old_draws groups pair_targets'),
              'prior':shared}
    for stage,value in expected.items():
        check('coexist '+stage,prof['stages'][stage]['known'],value)
    check('missing body kept symbolic',prof['stages']['prior']['symbols'],{'B_prior':2})
    q=b.local_terms(shape,days=4,city=2)
    for k,test in [('six_raw64',np.empty((94,30,2),np.float64)),
                   ('bilateral_two_current_menus64',np.empty((2,62,30,2),np.float64)),
                   ('band_selected_pair',np.empty((2,10000,4),np.float64)),
                   ('band_one_residual',np.empty((10000,2),np.float64)),
                   ('donor_one_choice_block_with_pool',np.empty((21,62,30,2),np.float64))]:
        check(k,q[k],test.nbytes)
    # Enumerate feasible menus independently in the tiny case. Short windows
    # contribute up to 32 native actions, large windows have 31*l extra.
    possible={(0,0)}
    options=[(x,0) for x in range(1,33)]+[(32+31*j,31*j) for j in range(1,7)]
    for _ in range(4):
        possible={(x+a,y+r) for x,y in possible for a,r in options if x+a<=191}
    allowed=sorted(y for x,y in possible if x==191)
    check('mixed bounds',prof['limits'],(allowed[0],allowed[-1]))
    reject('non-menu total',lambda:b.Shape(4,191,92),'replacement support')
    return cap


def main():
    src=D/'budget29d_py39.py'
    b=load('budget29d_py39',src,pin(src,'6d1ecf5474cf1f77145e2670c9839ace08a583064b5101cf7a390f7b2ce6d4fa'))
    manifest=json.loads(pin(WF/'evidence_link_pc_1228/VERSIONS.json',
        '4bd34c2bff0507e7db8269e95d2fd37143c29796345fc0769465a900887969b8'))
    check('pinned group',len(manifest),23)
    mods={}
    for name,item in manifest.items():
        p=T/item['path']
        raw=pin(p,item['sha256'])
        if name in ('post','six','transfer_join'):
            mods[name]=load('pc29d_'+name,p,raw)
    constructed(b,mods['post'],mods['six'],mods['transfer_join'])
    text=pin(WF/'exec/REPORT_WF_NUPLAN_142_20261225.md',
             '39c07f8c25881fa5c70d2f232b4733930af3eacb32e8ff38b1db67c7860aa012').decode('utf-8-sig')
    w,a=(int(x.replace(',','')) for x in re.search(r'每颗 ([\d,]+) 窗、([\d,]+) 个动作',text.splitlines()[9]).groups())
    check('public count',(w,a),(4817,4975485))
    shape=b.Shape(w,a)
    lo,hi=b.limits(w,a)
    check('first possible replacement multiple', (lo%31, a-lo<=32*w<a-lo+31),(0,True))
    check('last possible replacement multiple', (hi%31,a-hi>=w+31>a-hi-31),(0,True))
    check('unobserved mask and R', (b.capture(shape)['total'],shape.replacements),(None,None))
    check('parent one-byte mask scenario',b.capture(b.Shape(w,a,mask_total=w*30))['total'],22242874620)
    check('coarse old action envelope',3*a*240,3582349200)
    model=b.profile(shape)
    check('unknown terms: primary',model['stages']['primary']['symbols'],
          {'M':1,'ptr':56*w,'B_primary':2})
    check('R coefficient during gather',model['stages']['donor_gather']['symbols']['R'],768)
    check('R coefficient after transfer',model['stages']['extra_draws']['symbols']['R'],72)
    check('R coefficient during final split',model['stages']['bilateral_reduce']['symbols']['R'],24)
    check('no production storage estimate',model['storage'],None)
    print('conditional capture without masks',b.capture(shape)['without_mask'])
    print('R interval and corresponding swap payload B per batch',lo,hi,lo*720,hi*720)
    for k,d in model['stages'].items():
        print('conditional subtotal',k,d['known'],'plus',d['symbols'],'plus residuals')
    model.update(local_terms=b.local_terms(shape),capture=b.capture(shape),per_seed_actions=a,windows=w,
                 mode='Arithmetic on published dimensions only. No measured RSS or admission decision.')
    with (R/'dimensions29d.json').open('x',encoding='utf8') as out:
        json.dump(model,out,ensure_ascii=True,indent=2)
        out.write('\n')
    print('RESULT: PASS')


if __name__=='__main__':
    with (R/'count29d.txt').open('x',encoding='utf8') as out,contextlib.redirect_stdout(out),contextlib.redirect_stderr(out):
        try:
            main()
        except BaseException:
            traceback.print_exc()
            raise

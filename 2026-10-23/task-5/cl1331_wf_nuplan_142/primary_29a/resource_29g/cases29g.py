"""New scalar hand examples only. No process, record, site, or array fixture."""
import contextlib
from copy import deepcopy
from hashlib import sha256
from pathlib import Path
import sys
from types import ModuleType
import traceback

D=Path(__file__).resolve().parent


def check(name, observed, expected):
    print(name,'observed',observed,'expected',expected,flush=True)
    if observed!=expected:
        raise AssertionError(name)


def pinned(path, module, expected):
    data=path.read_bytes()
    check(path.name,sha256(data).hexdigest(),expected)
    m=sys.modules[module]=ModuleType(module)
    m.__file__=str(path)
    exec(compile(data,str(path),'exec'),m.__dict__)
    return m


def hand():
    # Two artificial windows (63,1). Synthetic labels identify one cut only.
    def series(default=0,**values):
        return {s:values.get(s,default) for s in PHASES}
    m={'base':10000,'free':450000,
       'charged':[dict(source='pred',kind='tp',first=0,count=2),
                  dict(source='loss',kind='p7',first=3,count=3),
                  dict(source='running',kind='other',bytes=1000),
                  dict(source='settled',kind='other',bytes=700)],
       'promises':[dict(source='running',total=3000),dict(source='settled',total=700)]}
    v={'base':5000,'free':6000,
       'charged':[dict(source='scratch',kind='other',bytes=2500)],
       'promises':[dict(source='scratch',total=6500,during=['primary'],timing_scope='cut1')]}
    host=dict(scope='cut1',operator='left',ram='M',disk='V',pools={'M':m,'V':v},
              reuse=[dict(source='pred',kind='tp',first=0,count=2),
                     dict(source='loss',kind='p7',first=3,count=3)],
              ptr=8,unit=256,days={'D0':1,'D1':1,'D2':1},
              lengths={'primary':101,'prior':517,'forced':793,'bilateral':203},
              workspace=series(primary=120000,forced=5000),
              ram_extra=series(500),disk_extra=series(10))
    reader=dict(scope='cut1',operator='right',ram='M',disk='V',
                ram_extra=series(primary=2000,prior=5,forced=94000,bilateral=11),
                disk_extra=series(forced=5))
    return host,reader


PHASES=('capture_end','handoff','primary','choice','six_done','donor_gather',
        'outcomes','transfer_build','old_draws','calibration','extra_draws',
        'bilateral_reduce','prior','forced','bilateral')


def main():
    old=pinned(D.parent/'writer_29d'/'budget29d_py39.py','budget29d_py39',
               '6d1ecf5474cf1f77145e2670c9839ace08a583064b5101cf7a390f7b2ce6d4fa')
    g=pinned(D/'resource29g.py','resource29g',
             '5a200bfd044055cb382b8ca0497634c81e1d0b4a62ba526a903f37efa67d37f5')
    shape=old.Shape(2,64,31,60,63,31)

    def run(pair):
        h,r=pair
        result=g.estimate('cut1',shape,host=h,reader=r)
        check('issuance',result['issuance'],'NOT_ISSUED')
        return result

    def fault(title,edit,why):
        pair=hand()
        edit(*pair)
        try:
            run(pair)
        except ValueError as e:
            check(title,str(e),why)
        else:
            raise AssertionError(title)

    def gap(title,edit,where,pool='M'):
        pair=hand()
        edit(*pair)
        t=run(pair)
        x=t['pools'][pool]
        check(title,(where in t['missing'],x['peak_added'],x['peak_with_base'],x['margin']),
              (True,None,None,None))
        return t

    pair=hand()
    initial=deepcopy(pair)
    t=run(pair)
    check('unchanged input',pair==initial,True)
    check('all arithmetic inputs',t['missing'],[])
    m,v=t['pools']['M'],t['pools']['V']
    check('phase order',tuple(m['stages']),PHASES)
    p=m['stages']['primary']
    # 192*1490 + (480+30)*2 + 64 + 2*56*8 + two 101-byte bodies = 288262.
    check('primary terms',(p['original'],p['credit'],p['new_listed'],p['pending'],p['extra']),
          (288262,3000,285262,2000,{'host':500,'reader':2000,'workspace':120000}))
    check('primary co-resident',(p['subtotal'],p['with_base']),(409762,419762))
    check('forced second maximum candidate',m['stages']['forced']['subtotal'],388146)
    check('dedicated draw window',m['stages']['extra_draws']['subtotal'],372248)
    check('shared RAM top',(m['subtotal_stage'],m['peak_added'],m['peak_with_base'],m['margin']),
          ('primary',409762,419762,40238))
    check('persistent volume',tuple(v['stages'][s]['original'] for s in
          ('capture_end','primary','donor_gather','prior','forced','bilateral')),
          (256,768,768,1792,3072,3584))
    check('final bytes and file count',(t['writer']['bilateral']['logical'],
          t['writer']['bilateral']['files']),(2273,9))
    check('shared volume top',(v['subtotal_stage'],v['peak_added'],v['peak_with_base'],v['margin']),
          ('primary',4778,9778,1222))
    check('reader volume',v['stages']['forced']['subtotal'],3087)

    h,r=hand()
    r['ram']='secondary'
    r['pools']={'secondary':dict(base=1000,free=90000,charged=[],promises=[])}
    separate=run((h,r))['pools']
    check('separate RAM budgets',(separate['M']['peak_added'],separate['secondary']['peak_added'],
          separate['secondary']['subtotal_stage'],separate['secondary']['margin']),
          (407762,94000,'forced',-4000))
    h,r=hand()
    del h['pools']['V']['promises'][0]['during']
    conservative=run((h,r))['pools']['V']
    check('no interval uses every phase',(conservative['subtotal_stage'],conservative['peak_added'],
          conservative['margin']),('bilateral',7594,-1594))

    fault('duplicate pool',lambda h,r:r.update(pools={'M':h['pools']['M']}),'duplicate pool')
    fault('duplicate promise',lambda h,r:h['pools']['M']['promises'][1].update(source='running'),
          'duplicate demand')
    fault('self promise',lambda h,r:h['pools']['M']['promises'][0].update(source='cut1'),
          'duplicate demand')
    fault('unrelated same bytes',lambda h,r:h['reuse'][0].update(source='renamed'),'not same array')
    fault('wrong range',lambda h,r:h['reuse'][0].update(first=1),'not same array')
    fault('reused twice',lambda h,r:h['reuse'].append(h['reuse'][0]),'duplicate reuse')
    fault('excess credit',lambda h,r:h['pools']['V']['charged'][0].update(bytes=4500+3000),
          'base exceeded')
    fault('timing not bound',lambda h,r:h['pools']['V']['promises'][0].pop('timing_scope'),'timing')
    fault('wrong reader cut',lambda h,r:r.update(scope='cut2'),'snapshot')
    fault('one operator',lambda h,r:r.update(operator='left'),'same operator')

    q=gap('workspace lower',lambda h,r:h['workspace'].update(primary={'lower':20000}),
          'M.primary.workspace.lower_only')
    check('lower subtotal kept',q['pools']['M']['stages']['primary']['subtotal'],309762)
    gap('no workspace',lambda h,r:h['workspace'].pop('primary'),'M.primary.workspace')
    gap('missing reader increment',lambda h,r:r['ram_extra'].pop('forced'),'M.forced.reader.ram_extra')
    gap('no role identifier',lambda h,r:r.pop('operator'),'reader.binding')
    gap('missing resident coverage',lambda h,r:h.pop('reuse'),'M.primary.reuse')
    gap('open promises',lambda h,r:h['pools']['M'].pop('promises'),'M.primary.promises')
    gap('no volume budget',lambda h,r:h['pools']['V'].pop('free'),'V.primary.free','V')
    gap('no unit',lambda h,r:h.pop('unit'),'V.primary.unit','V')
    q=gap('one body open',lambda h,r:h['lengths'].pop('prior'),'M.prior.B_prior')
    check('unpriced file persists',('V.bilateral.B_prior' in q['missing'],
          q['writer']['prior']['symbols'],q['pools']['V']['margin']),(True,{'B_prior':2},None))
    h,_=hand()
    q=run((h,None))
    check('no reader evidence',('reader.binding' in q['missing'],q['pools']['M']['peak_added'],
          q['pools']['V']['margin']),(True,None,None))
    q=run((None,None))
    check('neither role',(q['pools'],q['missing'],q['writer']['primary']['symbols']),
          ({},['host.binding','reader.binding'],{'ptr':112,'B_primary':2}))
    print('RESULT: PASS')


if __name__=='__main__':
    with (D/'records'/'cases29g.txt').open('x',encoding='utf-8') as out:
        with contextlib.redirect_stdout(out),contextlib.redirect_stderr(out):
            try:
                main()
            except Exception:
                traceback.print_exc()
                raise

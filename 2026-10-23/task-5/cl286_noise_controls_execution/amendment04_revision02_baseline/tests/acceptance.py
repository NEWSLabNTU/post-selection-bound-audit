"""Run registered synthetic acceptance cases and retain only assertion/coverage evidence."""
import test_support
import argparse
from collections import Counter
import contextlib
import io
import json
import math
import os
from pathlib import Path
import sys
import tempfile
from unittest.mock import patch

from fixture import A, T, HERE, TASK, WORKSPACE, MemoryRoles, make_inputs
import cl286_constructed as CC
from cl286_runtime import csv_rows, digest, load, write_json
import numpy as np


def whole(C, base, name):
    os.environ['CL286_CASE']=name
    base.mkdir()
    auth,cfg,binding=make_inputs(base,name)
    package=Path(auth[-1])
    if name=='manifest':
        (package/'manifest.json').write_text('{}')
    if name=='config':
        (package/'config.json').write_text('{}')
    if name=='import':
        # Fail an actual resolved helper binding when its expected digest is changed inside a valid config/manifest.
        from fixture import dump
        cfg['dependencies'][cfg['paths']['stat']]='0'*64
        dump(package/'config.json',cfg)
        manifest=load(package/'manifest.json')
        manifest['config.json']=digest(package/'config.json')
        dump(package/'manifest.json',manifest)
        Path(auth[0]).write_text('fixture\n\u0060\u0060\u0060json\n'+json.dumps({'manifest_sha256':digest(package/'manifest.json'),'package_sha256':digest(base/'amendment04_deploy.tar')})+'\n\u0060\u0060\u0060\n',encoding='utf-8')
        binding['freeze_sha256']=digest(auth[0])
        dump(Path(auth[2]),binding)
        auth=(auth[0],digest(auth[0]),auth[2],digest(auth[2]),auth[4])
    receipts=[]
    def journal(r):
        receipts.append(r.copy())
        return {'role':r['role'],'number':len(receipts),'after_sha256':'fixture'}
    run=base/'run'
    try:
        report=T.run_truth_stage(auth,run,journal,create_roles=MemoryRoles)
    except Exception as e:
        if name=='success':
            raise
        stop=(run/'STOP_REPORT_CL286.md').read_text(encoding='utf-8')
        expect={'manifest':'identity mismatch','config':'identity mismatch','import':'identity mismatch','shadow import':'resolved import differs',
                'h5 identity':'first-open H5 identity mismatch','four':'switching=4','three':'switching=3',
                'cross barred':'CL168 pre-write stop','cross unknown':'CL168 pre-write permission unresolved',
                'wrapper rc':'CL168 return 3','reconcile':'CL168 return 3','boundary four':'boundary=4',
                'm mismatch':'CL168 return 5'}[name]
        C.true(name+' exact stop',expect in str(e) and expect in stop,str(e))
        C.true(name+' no final report',not (run/'REPORT_CL286.md').exists())
        events=(base/'events.txt').read_text().splitlines() if (base/'events.txt').exists() else []
        if name in ('manifest','config','import','shadow import','cross unknown'):
            C.eq(name+' zero factory calls and access entries',(events,len(receipts)),([],0))
        elif name=='h5 identity':
            C.eq('same-handle identity stop without score',(events,receipts[0]['gets'],len(receipts)),(['open','identity','close'],0,1))
        elif name in ('four','three','boundary four'):
            C.eq(name+' no C writer or C open',('description writer' in events,events.count('open')),(False,4))
            C.true(name+' no CL152/staging/output files',all(not (base/'data/N2'/A.SEEDS[0]/'0'/k).exists() for k in ('desc','staging','out')))
        elif name.startswith('cross'):
            C.eq(name+' before cross writer',events.count('cross writer'),0)
            C.true(name+' no cross staging',not (base/'data/N2'/A.SEEDS[0]/'0/staging').exists())
        else:
            d=base/'data/N2'/A.SEEDS[0]/'0'
            C.true(name+' permitted staging retained',(d/'staging/window_cross.csv').is_file())
            C.true(name+' no official promotion',not (d/'out').exists())
            if name=='reconcile':
                C.eq('actual CL168 reconciliation failed',load(d/'staging/RUN_CHECKS.json')['reconcile']['ok'],False)
        return
    if name!='success':
        raise AssertionError('injected fault passed: '+name)
    C.eq('actual role counts',dict(Counter(r['role'][0] for r in receipts)),{'A':3,'B':6,'C':6})
    C.eq('each role opened, closed, logged once',[(r['opens'],r['closes'],r['status']) for r in receipts],[(1,1,'completed')]*15)
    for r in receipts:
        n=6 if r['role'][0]=='A' else 7
        C.eq(r['role']+' actual unique calls',(r['gets'],r['unique_windows']),(n,n))
    events=(base/'events.txt').read_text().splitlines()
    C.eq('first handle only and no postprocess access',(events.count('open'),events.count('identity'),events.count('close')),(15,1,15))
    C.eq('A eight draws per positive window, L0 no A get',Counter(x for x in events if x.startswith('draw')),Counter({'draw w'+str(i):24 for i in range(6)}))
    C.eq('B/C all windows once; A skips L0',Counter(x for x in events if x.startswith('get')),Counter({'get w'+str(i):15 if i<6 else 12 for i in range(7)}))
    C.eq('postprocessing zero gets after final close',[x for x in events[1+max(i for i,e in enumerate(events) if e=='close'):] if x.startswith(('open','get'))],[])
    C.eq('expected search rule and paper text',report['search_rule'],('N1-1',['N1']))
    C.eq('expected retest rule',report['retest_rule'],('N2-3',None))
    published=(HERE/'authority/SPEC_CL286_AMENDMENT_01_v1_0.md').read_text(encoding='utf-8')
    literals=[l[2:] for l in published.splitlines() if l.startswith('> ')]
    C.eq('approved paper literal identities',[A.HIGH,A.QUALIFICATION,A.LOW,A.NEG_S,A.NEG_PRIME,A.RETAIN_80,A.RETAIN_HALF,A.NEAR_ZERO],literals)
    body=(run/'REPORT_CL286.md').read_text(encoding='utf-8')
    C.true('exact paper sentences each occur once',body.count(literals[0].replace('[single-object / all-object]','single-object'))==1 and body.count(literals[6])==1)
    for s in A.SEEDS:
        C.eq('companion N1b point/band '+s,(report['search'][s]['N1b']['0.1']['rho']['point'],report['search'][s]['N1b']['0.1']['rho']['band']),(.125,(.125,.125)))
        for e in A.EPS:
            entry=report['retest'][s][str(e)]
            for field,value in [('T′',.25),('R',.75),('S′',2/3),('H̄′/H̄',.5)]+([('T',.375),('S',.6)] if e==.1 else []):
                C.true(f'{s}/{e}/{field} hand oracle',abs(entry[field]['point']-value)<1e-12,str(entry[field]))
                if field!='H̄′/H̄':
                    C.true(f'{s}/{e}/{field} endpoints',np.allclose(entry[field]['band'],[value,value],rtol=0,atol=1e-12))
            d=base/'data/N2'/s/str(A.EPS.index(e))
            C.true('successful wrapper promotion '+str(d.name),(d/'out/WRAPPER_VALUES.json').is_file() and (d/'out/window_cross.csv').read_bytes()==(d/'staging/window_cross.csv').read_bytes())
    C.eq('aggregate report has no star arrays','"star"' in body,False)


def run_suite(dest, cases):
    C=CC.Checks()
    errors=[]
    for name in cases:
        first=len(C.items)
        try:
            with tempfile.TemporaryDirectory(prefix='fixture_',dir=dest) as tmp:
                if name=='constructed':
                    constructed(C,Path(tmp))
                else:
                    whole(C,Path(tmp)/'case',name)
        except BaseException as e:
            import traceback
            errors.append({'case':name,'error':traceback.format_exc()})
        for assertion in C.items[first:]:
            assertion['case']=name
        print(name, len(C.items), 'assertions,', sum(not x['ok'] for x in C.items), 'failed,',len(errors),'exceptions',flush=True)
        if errors:
            print(errors[-1]['error'],flush=True)
            break
    result={'passed':not errors and all(x['ok'] for x in C.items),'checks':C.items,'exceptions':errors}
    write_json(dest/'results.json',result)
    return int(not result['passed'])


def constructed(C, base):
    os.environ['CL286_CASE']='constructed'
    os.environ['CL286_TMP']=str(base)
    _,cfg,binding=make_inputs(base)
    r=MemoryRoles(cfg,binding)
    gate=CC.run_all(r.paths['scorer'],r.paths['desc'],r.paths['stat'],r.paths['city'],r.paths['cross'],
                    fixture_city_sha=cfg['city_sha256'])
    C.items.extend(gate['checks'])
    C.eq('constructed seventh gate errors',gate['errors'],[])
    C.true('constructed seventh gate overall',gate['passed'])
    from matrix import join_cases, draw_cases
    join_cases(C,r,binding)
    draw_cases(C,r)


if __name__=='__main__':
    parser=argparse.ArgumentParser()
    parser.add_argument('dest',type=Path)
    parser.add_argument('cases',nargs='*')
    args=parser.parse_args()
    args.dest.mkdir(parents=True,exist_ok=True)
    raise SystemExit(run_suite(args.dest,args.cases or ['constructed','success','manifest','config','import','shadow import','h5 identity','four','three','boundary four','cross barred','cross unknown','wrapper rc','reconcile','m mismatch']))

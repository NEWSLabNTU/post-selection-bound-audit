"""Read-only checks inside the authenticated 241 compare service. No CLI.
The issuer verifies the exact order, real build acceptance and both software
identities. The launcher owns the slot, locks, clock, child wait and retention.
Never open a roster, row file, H5, scene, fit object or the build private done.
"""
import hashlib, os, stat, types
from pathlib import Path

R=Path('/home/thsxw/wf_nuplan_7b_241_a01')
A=R/'authority'
ISSUE='WF7B241_COMPARE_A01'
FIRST='WF7B241_BUILD_A01'
FIN='bde3a2f0596d85d278faaaca0f44857c170cd07b2c3719b12ccd32b2c10039f3'
LAUNCH='7d1c64d82a21978010efbd3d00cfc181077e5034358565207bcecac885017d98'
METER='37dc2f12b1f0b501e32a6efeb82cb0e9d94de8a2d49c48a4d744af871844cda5'
PAIR='7a2944fd888369564a3039cf5a87bed516287a9ec2a4e266c3ebe57a973e2502'
ORDER='26ffa7bcb4ad0206b18ed043b24a0584a491353e0baa33f6cc928c65cc2bddd8'
PERMIT='e83cacbd0a0cb378673be1d2a42d21e010434223df92b1b9dd82f3f8cd1b40d6'
GRANT='4cd02008691ef2d46a1876ef294adbe225c770734daad3a790a0df12ef6ae642'
META='8580eee5f21dfec1c1c14f374abc4398f6a8ab96e3b4f73042528e872c7fc9f4'
START='55abf5c9cb1c2813cd92fb9b71f13c6ec9b9461de310d4bbe0907f88347d2ad0'
REQUEST='8086a89552b27407d380b09d5cb88cf9d9a58bb56dfd52005e3ba8494a4df1ae'
STATUS='3ad6a7ab4475450b1cc433379916f5df2f9b722e6ff5a64af2b0beca9f8d7e2a'
IDENTITY='5446e1797a46957934186659670aeba45cef8e6c184bb8a1b9d6d3c8c8fc7346'
N=4817
CAP=137438953472

def need(ok):
    if not ok:raise ValueError('COMPARE HOLD')

def first():
    need(Path(__file__)==R/'finish_compare.py')
    p=R/'finish_first.py'
    s=p.lstat()
    need(p.resolve(strict=True)==p and stat.S_ISREG(s.st_mode) and s.st_uid==1000090 and s.st_nlink==1)
    b=p.read_bytes()
    need(hashlib.sha256(b).hexdigest()==FIN)
    f=types.ModuleType('finish_first')
    f.__file__=str(p)
    exec(compile(b,str(p),'exec'),vars(f))
    return f

def no_stop(m):
    for p in (A/'build01.hold',A/'compare01.hold',m.record('compare','hold'),
              R/'compare.stop.json',R/'compare.rejected.json'):
        m.absent(p)

def context(raw,pin):
    f=first()
    m=f.site()
    no_stop(m)
    g=m.parse(m.check(raw,pin))
    need(m.pack(g)==raw and g['phase']=='compare' and g['issue']==ISSUE and g['root']==str(R))
    need(g['truth_join'] is False and m.pack(g['attempt'])==b'1' and g['item13_sha256']==m.ITEM)
    need(g['inventory']==PAIR and g['accepted']==f.ACCEPT and g['installation']==f.INSTALL)
    need(g['prior_launcher']==LAUNCH and g['prior_finish']==FIN and g['parent_sha256']==f.PARENT)
    need(g['meter_sha256']==METER and g['s05_limit_bytes']==CAP and m.pin(g['grant_sha256'])!=GRANT)
    for k in ('build_accepted_sha256','build_exit_sha256','build_done_sha256','s05_sha256','permit'):
        m.pin(g[k])
    m.read(R/'launch241.py',LAUNCH)
    m.read(R/'meter241.py',METER)
    m.read(R/'finish_compare.py',m.pin(g['finish']))
    return f,m,g

def before(build_accepted_bytes,authenticated_order,verified_sha256):
    f,m,g=context(authenticated_order,verified_sha256)
    x=m.parse(m.check(build_accepted_bytes,g['build_accepted_sha256']))
    need(m.pack(x)==build_accepted_bytes and x['order']==ORDER)
    need(x['compare_permit'] is False and x['truth_join'] is False)
    b,r,t=x['begin'],x['ready'],x['terminal']
    need(b['n']==10448 and b['meta']==META and b['stdout']==START and b['request']==REQUEST)
    need(b['n']<r['n']<t['n'] and r['request']==STATUS)
    for a in (b,r,t):
        need(type(a['n']) is int and m.pack(a['rc'])==b'0')
        for k in ('request','meta','stdout'):m.pin(a[k])
    y=x['receipt']
    need(m.H(m.pack(y)+b'\n')==t['stdout'])
    h=m.pin(y['receipt_sha256'])
    need(m.parse(m.read(A/'build01.ready'))==dict(exit=h,order=ORDER))
    need(m.read(A/'build01.exit',h)==m.pack({k:v for k,v in y.items() if k!='receipt_sha256'}))
    need(y['issue']==FIRST and y['order']==ORDER and y['status']=='COMPLETE' and m.pack(y['wait_rc'])==b'0')
    need(y['checked']['types'] is True and y['checked']['visualization'] is True)
    m.pin(y['checked']['gate_sha256'])
    need(y['exit_sha256']==g['build_exit_sha256'] and y['done']==g['build_done_sha256'])
    prior=m.parse(m.read(m.record('build','exit'),y['exit_sha256']))
    need(prior['phase']=='build' and prior['issue']==FIRST and prior['grant']==GRANT and prior['permit']==PERMIT)
    need(prior['accepted']==f.ACCEPT and prior['inventory']==PAIR and prior['status']=='EXIT_ZERO'
         and m.pack(prior['rc'])==b'0' and prior['s05_limit_bytes']==CAP)
    for k in ('access','done','spent','pending'):need(m.pin(y[k])==prior[k])
    need(f.before(m.read(A/'build01.own',f.ACCEPT),m.read(A/'build01.install',f.INSTALL),PAIR) is True)
    no_stop(m)
    return True

def comparison(m,private):
    need(private['windows']==N and private['bits_checked']==N*30)
    pin=private['comparison']
    need(pin['path']==str(R/'comparison.json'))
    c=m.parse(m.read(R/'comparison.json',m.pin(pin['sha256'])))
    for key,name in (('left','expected'),('right','actual')):
        need(c[key]['path']==str(R/(name+'.json')))
        m.pin(c[key]['sha256'])
    z=c['checks']
    need(z['pass'] is True and z['identity_sha256']==IDENTITY)
    need(z['expected']==z['built']==z['autobot_keys_checked']==N and z['bits_checked']==N*30)
    need(z['source_rows_sha256']==m.pin(c['origin']['rows']) and z['reference_sha256']==m.pin(c['origin']['safe']))
    for k in ('duplicate_expected','duplicate_built','expected_only','built_only','identity_mismatch',
              'bit_differences','unmatched_scene_count','scene_bit_differences','ineligible'):
        need(m.pack(z[k])==b'0')
    cities=c['cities']
    need(m.pack(cities)==m.pack(private['coverage']))
    for city,v in cities.items():
        need(city and v['reasons']=={} and all(type(n) is int and n>=0 for k,n in v.items() if k!='reasons'))
        need(v['requested']==v['built']==v['active_days']>0 and v['failed']==v['partial']==v['no_eval_days']==0)
        need(v['candidate']==v['qualified']>=v['replaceable'])
    need(sum(v['requested'] for v in cities.values())==243 and sum(v['qualified'] for v in cities.values())==N)
    return {'comparison_sha256':pin['sha256'],'windows':N,'bits_checked':N*30,
            'pass':True,'coverage_sha256':m.H(m.pack(cities))}

def after(stage,result,authenticated_order,verified_sha256):
    need(stage==result['stage']=='compare')
    f,m,g=context(authenticated_order,verified_sha256)
    def rec(k):return m.record(stage,k)
    def doc(p,h):return m.parse(m.read(p,m.pin(h)))
    e=result['parent']
    need(e['phase']==stage and e['issue']==ISSUE and e['accepted']==f.ACCEPT and e['inventory']==PAIR)
    need(e['status']=='EXIT_ZERO' and m.pack(e['rc'])==b'0' and e['s05_limit_bytes']==CAP)
    need(e['grant']==g['grant_sha256'] and e['permit']==g['permit'] and e['s05']==g['s05_sha256'])
    need(m.read(rec('exit'),m.pin(e['exit_sha256']))==m.pack({k:v for k,v in e.items() if k!='exit_sha256'}))
    submit=doc(rec('submit'),e['submit'])
    need(submit['order']==verified_sha256 and submit['phase']==stage and submit['accepted']==f.ACCEPT)
    spent=doc(rec('spent'),e['spent'])
    need(all(spent[k]==e[k] for k in ('submit','grant','permit','inventory','s05')) and spent['limit']==CAP)
    need(doc(rec('pending'),e['pending'])==dict(spent=e['spent'],access=e['access'],done=e['done']))
    close=doc(rec('s05_close'),result['summary_sha256'])
    need(close['stage']==stage and close['status']=='EXIT_ZERO' and close['parent_exit']==e['exit_sha256'])
    need(close['order']==verified_sha256 and close['trace_sha256']==result['trace_sha256'])
    trace=m.read(rec('s05').with_suffix('.jsonl'),m.pin(result['trace_sha256']))
    need(len(trace)==close['trace_bytes']==result['trace_bytes'])
    rows=[m.parse(line) for line in trace.splitlines()]
    need(len(rows)==result['samples']>=2 and rows[-1]['outcome']=='EXIT_ZERO')
    need(rows[0]['order']==verified_sha256 and m.H(m.pack(rows[0]['budget']))==e['s05'])
    meter=f.load('meter241.py',METER)
    meter.limits(stage,rows[0]['budget'],g)
    for k,v in meter.statistics(rows).items():need(m.pack(v)==m.pack(close[k]))
    need(all(m.pack(result[k])==m.pack(close[k]) for k in ('sampled_max','max_increase')))
    ac=doc(R/'compare.access.json',e['access'])
    need(ac==dict(phase=stage,permit=e['permit'],inventory=PAIR))
    done=doc(R/'compare.done.json',e['done'])
    need(all(done[k]==v for k,v in ac.items()) and done['item13']==m.ITEM and done['status']=='PASS')
    checked=comparison(m,done['private'])
    no_stop(f.site())
    return checked

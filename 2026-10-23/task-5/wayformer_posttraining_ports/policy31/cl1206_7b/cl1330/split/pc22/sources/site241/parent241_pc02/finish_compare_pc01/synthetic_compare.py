"""PC only. No site, credentials, tickets or input data. In-memory control records."""
from pathlib import Path, PurePosixPath as V
from types import ModuleType
from hashlib import sha256
import sys
D=Path(__file__).resolve().parent
H=lambda b:sha256(b).hexdigest()
def check(x):
    if not x:raise AssertionError('fixture')
def load(path,pin):
    raw=path.read_bytes()
    check(H(raw)==pin)
    mod=ModuleType(path.stem)
    exec(compile(raw,path.name,'exec'),vars(mod))
    return mod
check(sys.flags.isolated and sys.flags.no_site and sys.dont_write_bytecode and not sys.flags.optimize)
PIN='d5c36fe67840b87fcb15d2b9e8dada0fd62afe9b1fc46f87f2bb9f50214a6dac'
c=load(D/'finish_compare.py',PIN)
f=load(D.parent/'finish_pc01/finish_first.py',c.FIN)
m=load(D.parent/'r2/parent241.py',f.PARENT)
meter=load(D.parent/'s05_pc01/meter241.py',c.METER)
# All paths and identity pins below are virtual. Retain actual schemas and serializers.
R=c.R=m.ROOT=V('/synthetic')
A=c.A=m.A=R/'authority'
pack=m.pack
p=lambda s:H(('fixture '+s).encode())
c.LAUNCH=p('launch')
c.METER=p('meter')
f.ACCEPT=p('own')
f.INSTALL=p('install')
c.first=lambda:f
f.site=lambda:m
def fake_load(name,h):
    check((name,h)==('meter241.py',c.METER))
    return meter
f.load=fake_load
def run(bad):
    store={}
    seen=[]
    def save(k,x):
        store[k]=pack(x)
        return H(store[k])
    def read(k,h=None):
        seen.append(k)
        check(k not in (R/'expected.json',R/'actual.json',R/'build.done.json',R/'roster.json'))
        if k not in store:raise FileNotFoundError('absent')
        return store[k] if h is None else m.check(store[k],h)
    m.read=read
    m.absent=lambda path:m.need(path not in store)
    f.before=lambda own,ins,pair:own==b'fixture own' and ins==b'fixture install' and pair==c.PAIR
    store[R/'launch241.py']=b'fixture launch'
    store[R/'meter241.py']=b'fixture meter'
    store[R/'finish_compare.py']=b'fixture finish'
    store[A/'build01.own']=b'fixture own'
    store[A/'build01.install']=b'fixture install'
    prior=dict(phase='build',issue=c.FIRST,grant=c.GRANT,permit=c.PERMIT,inventory=c.PAIR,accepted=f.ACCEPT,
        rc=0,status='EXIT_ZERO',s05_limit_bytes=c.CAP,access=p('ac'),done=p('done'),spent=p('spent'),pending=p('pending'))
    exit_h=save(m.record('build','exit'),prior)
    y=dict(issue=c.FIRST,order=c.ORDER,status='COMPLETE',wait_rc=0,exit_sha256=exit_h,
           checked=dict(types=True,visualization=True,gate_sha256=p('gate')),
           **{n:prior[n] for n in ('access','done','spent','pending')})
    if bad=='gate':y['checked']['types']=False
    if bad=='nonzero_build':y['wait_rc']=3
    y['receipt_sha256']=save(A/'build01.exit',y)
    save(A/'build01.ready',dict(exit=y['receipt_sha256'],order=c.ORDER))
    start=dict(n=10448,meta=c.META,request=c.REQUEST,stdout=c.START,rc=0)
    ready=dict(n=20001,meta=p('r'),request=c.STATUS,stdout=p('rs'),rc=0)
    terminal=dict(n=20002,meta=p('t'),request=p('ct'),stdout=H(pack(y)+b'\n'),rc=0)
    if bad=='stale':ready['n']=10448
    if bad=='wrong_start':start['meta']=p('other')
    if bad=='terminal':terminal['stdout']=p('different')
    raw=pack(dict(order=c.ORDER,begin=start,ready=ready,terminal=terminal,receipt=y,
                  compare_permit=False,truth_join=False))
    budget=dict(stage='compare',dev=2065,interval_ms=10000,limit_bytes=c.CAP,added_bytes=67108864,
                added_inodes=64,unreflected_bytes=0,unreflected_inodes=0)
    g=dict(phase='compare',issue=c.ISSUE,root=str(R),item13_sha256=m.ITEM,truth_join=False,attempt=1,
           inventory=c.PAIR,accepted=f.ACCEPT,installation=f.INSTALL,prior_launcher=c.LAUNCH,
           prior_finish=c.FIN,parent_sha256=f.PARENT,meter_sha256=c.METER,s05_limit_bytes=c.CAP,
           build_accepted_sha256=H(raw),build_exit_sha256=exit_h,build_done_sha256=prior['done'],
           grant_sha256=p('grant'),permit=p('permit'),finish=p('finish'),s05_sha256=H(pack(budget)),
           required_free_bytes=67108864,required_inodes=64)
    if bad=='hash':raw+=b' '
    if bad=='missing_accept':raw=b''
    if bad=='missing_ready':del store[A/'build01.ready']
    if bad=='build_hold':store[A/'build01.hold']=b''
    if bad=='install':store[A/'build01.install']+=b' '
    if bad=='prior':g['build_done_sha256']=p('other')
    if bad=='old_grant':g['grant_sha256']=c.GRANT
    if bad=='old_issue':g['issue']=c.FIRST
    if bad=='prior_launcher':g['prior_launcher']=p('other')
    if bad=='finish':g['finish']=p('other')
    if bad=='truth':g['truth_join']=True
    if bad=='budget':g['required_inodes']=1
    order=pack(g)
    pin=H(order)
    check(c.before(raw,order,pin) is True)
    def rec(k):return m.record('compare',k)
    e=dict(phase='compare',issue=c.ISSUE,rc=0,status='EXIT_ZERO',inventory=c.PAIR,accepted=f.ACCEPT,
           s05=g['s05_sha256'],s05_limit_bytes=c.CAP,grant=g['grant_sha256'],permit=g['permit'])
    e['submit']=save(rec('submit'),dict(order=pin,phase='compare',accepted=f.ACCEPT))
    e['spent']=save(rec('spent'),dict(limit=c.CAP,**{k:e[k] for k in ('submit','grant','inventory','s05','permit')}))
    ac=dict(phase='compare',permit=g['permit'],inventory=c.PAIR)
    e['access']=save(R/'compare.access.json',ac)
    checks=dict(expected=4817,built=4817,autobot_keys_checked=4817,identity_sha256=c.IDENTITY,
       bits_checked=144510,duplicate_expected=0,duplicate_built=0,expected_only=0,built_only=0,
       identity_mismatch=0,bit_differences=0,unmatched_scene_count=0,scene_bit_differences=0,
       ineligible=0,source_rows_sha256=p('rows'),reference_sha256=p('safe'))
    checks['pass']=True
    if bad in checks:checks[bad]=1
    city=dict(requested=243,built=243,failed=0,reasons={},candidate=4817,partial=0,qualified=4817,
              replaceable=21,active_days=243,no_eval_days=0)
    if bad=='partial':city['partial']=1
    cities={'test':city}
    def ref(name):return dict(path=str(R/(name+'.json')),sha256=p(name))
    comp=dict(checks=checks,cities=cities,left=ref('expected'),right=ref('actual'),
              origin=dict(rows=p('rows'),safe=p('safe')))
    if bad=='side':comp['right']=comp['left']
    h=save(R/'comparison.json',comp)
    proof=dict(comparison=dict(path=str(R/'comparison.json'),sha256=h),
               coverage=cities,windows=4817,bits_checked=144510)
    if bad=='coverage':proof['coverage']={}
    if bad=='redirect':proof['comparison']['path']=str(R/'actual.json')
    e['done']=save(R/'compare.done.json',dict(ac,status='PASS',item13=m.ITEM,private=proof))
    e['pending']=save(rec('pending'),dict(spent=e['spent'],access=e['access'],done=e['done']))
    if bad=='nonzero':e['rc']=2
    e['exit_sha256']=save(rec('exit'),e)
    metrics=dict.fromkeys(meter.METRICS+('free','free_inodes','other_net_allocated','other_net_inodes','churn'),0)
    rows=[dict(metrics,event='initial',mono_ns=1,order=pin,budget=budget),dict(metrics,event='sample',mono_ns=2),
          dict(metrics,event='final',mono_ns=3,outcome='EXIT_ZERO')]
    trace=rec('s05').with_suffix('.jsonl')
    store[trace]=b''.join(pack(row)+b'\n' for row in rows)
    close=dict(meter.statistics(rows),stage='compare',parent_exit=e['exit_sha256'],order=pin,
               trace_sha256=H(store[trace]),trace_bytes=len(store[trace]),status='EXIT_ZERO')
    if bad=='stats':close['max_gap_ns']=999
    if bad=='s05':close['status']='HOLD'
    result=dict(parent=e,summary_sha256=save(rec('s05_close'),close),**{k:close[k] for k in
             ('trace_sha256','trace_bytes','samples','stage','sampled_max','max_increase')})
    if bad=='trace':store[trace]+=b' '
    if bad=='pending':del store[rec('pending')]
    if bad=='hold':store[rec('hold')]=b''
    if bad=='stop':store[R/'compare.stop.json']=b''
    if bad=='rejected':store[R/'compare.rejected.json']=b''
    if bad=='comparison':store[R/'comparison.json']+=b' '
    got=c.after('build' if bad=='stage' else 'compare',result,order,pin)
    check(got=={'comparison_sha256':h,'coverage_sha256':H(pack(cities)),'pass':True,'windows':4817,'bits_checked':144510})
    check(set(seen)==set(store))
run(None)
cases=('hash missing_accept missing_ready stale wrong_start terminal gate nonzero_build build_hold install prior '
       'old_grant old_issue prior_launcher finish truth budget stage nonzero pending hold stop rejected trace stats '
       's05 comparison side redirect coverage partial duplicate_expected duplicate_built expected_only built_only '
       'identity_mismatch bit_differences unmatched_scene_count scene_bit_differences ineligible '
       'autobot_keys_checked source_rows_sha256 identity_sha256 bits_checked pass').split()
for case in cases:
    try:run(case)
    except (ValueError,FileNotFoundError):continue
    raise AssertionError(case)
print('PC SYNTHETIC ONLY',PIN)
print('control chain pass 1, expected rejections',len(cases))
print(' '.join(cases))
print('Virtual files. Software, host, issuance, start, exit and result are simulated. No study rows or SSH.')

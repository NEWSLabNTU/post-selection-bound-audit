"""Three PC-only administrative examples. No old code, template or deployed material."""
import contextlib, copy, hashlib, json, sys, traceback
from pathlib import Path
from importlib.util import spec_from_file_location, module_from_spec

BASE = Path(__file__).resolve().parent
EXPECTED = '0732e2979b63a59401441b77d971ed1c6f2417dd5493e6fb6579787f5f6ef649'

def check(label, actual, expected):
    print(label, 'observed', actual, 'expected', expected, flush=True)
    if actual != expected:
        raise ValueError(label)

def canonical(obj):
    data = json.dumps(obj,ensure_ascii=False,separators=(',',':'),sort_keys=True)
    return hashlib.sha256((data+'\n').encode('utf8')).hexdigest()

def mock_source(name):
    return dict(path='fake/'+name,real='fake/'+name,sha256=canonical(name))

def mock_runtime():
    # Names only, no package imports or machine queries.
    modules = ('numpy h5py scoring_entries access_io f3_inputs mtr_binding preconditions order_gate '
               'packing_gate registered_scores wfledger cl149_gate cl131 cl131.common cl131.scoring '
               'wfledger.scoring wfledger.storage wfledger.history wfledger.ledger wfledger.radii wfledger.packing')
    return dict(host='mock',versions=dict(python='mock-p',numpy='mock-n',h5py='mock-h'),
                python=mock_source('bin'),modules={m:mock_source(m) for m in modules.split()})

def fixtures():
    row=dict(step='mock-first',seed=101,mode='mock',purpose='mock-gate',previous='mock-head')
    scope=dict(step='mock-first',seed=101,purpose='mock-gate',issue='dummy-A',lease='fake-slot')
    head=dict(last=4,length=101,prefix=canonical('mock-bytes'))
    log=dict(real='fake-log',dev=11,inode=51,length=101,writable=True)
    source=dict(scope=scope.copy(),origin='mock-inventory',runtime=mock_runtime())
    debit=dict(obligation='fake-A',dev=11,kind='promise',total=40,reflected=12)
    charges=[debit,debit.copy(),dict(obligation='fake-B',dev=22,kind='shared',total=12,reflected=2),
             dict(obligation='fake-log',dev=11,kind='log',total=3,reflected=0)]
    keeper=dict(scope=scope.copy(),custodian='mock-holder',pc_log_id='mock-PC',pc_head=head.copy(),
                station_head=head.copy(),station_log=log.copy(),exclusive=True,unused=True,in_flight=False,
                womd_clear=True,charges_complete=True,charges=charges)
    reviewed=dict(row_pin=canonical(row),scope=scope.copy(),env_pin=canonical(source),keeper_pin=canonical(keeper),
                  owner_pin=canonical('not authority'),request=canonical('mock-request'),previous='mock-head',
                  previous_pin=canonical('mock-init'),fresh_at_handoff=True,host='mock',python='fake/bin',
                  parents=dict(home='fake-a',evo='fake-b'),log='fake-log')
    actual=dict(origin='mock-observation',time_ns=1001,scope=scope.copy(),request=canonical('mock-request'),
                control_dev=11,station_log=log.copy(),runtime=mock_runtime(),
                parents=dict(home=dict(resolved='fake-a',dev=11,device_id='first',writable=True,free=600,writes=7),
                             evo=dict(resolved='fake-b',dev=22,device_id='second',writable=True,free=800,writes=9)))
    return row,reviewed,source,keeper,actual

def run():
    p=BASE/'admin_link.py'
    check('adapter',hashlib.sha256(p.read_bytes()).hexdigest(),EXPECTED)
    spec=spec_from_file_location('review_admin',p)
    link=module_from_spec(spec)
    spec.loader.exec_module(link)
    x=fixtures()
    joined=link.project(*x)
    check('same.scope',(joined['kind'],joined['step'],joined['issue'],joined['request']),
          ('PC_PARTIAL_ONLY','mock-first','dummy-A',canonical('mock-request')))
    check('same.independent_runtime',canonical(joined['expected_runtime']),canonical(mock_runtime()))
    check('same.head',(joined['log'],joined['prior_head'],joined['observed_ns']),
          ('fake-log',dict(last=4,length=101,prefix=canonical('mock-bytes')),1001))
    check('same.volumes',[(k,joined['volumes'][k]['pending'],joined['volumes'][k]['extra']) for k in ('home','evo')],
          [('home',28,3),('evo',0,10)])
    for why in ('issue','environment_source'):
        bad=list(copy.deepcopy(x))
        if why=='issue':
            bad[4]['scope']['issue']='dummy-B'
        else:
            bad[2]=None
        try:
            link.project(*bad)
        except link.Missing as e:
            got=str(e)
        else:
            got='unexpected acceptance'
        check('reject.'+why,got,why)
    print('PC synthetic only. No authority or site call.')

if __name__=='__main__':
    with (BASE/'records/single_admin.txt').open('x',encoding='utf8') as out:
        with contextlib.redirect_stdout(out),contextlib.redirect_stderr(out):
            try:run()
            except Exception:
                traceback.print_exc()
                sys.exit(1)

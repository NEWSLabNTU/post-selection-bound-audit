"""Only startup evidence. Never invoke the adapter, real environment sampler or any command."""
from pathlib import Path
import os,sys,json,traceback
from contextlib import redirect_stdout,redirect_stderr
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
from witness import sha,encode,Stop,attest,publish
from compose import TAGS
def equal(label,value,expected):
    print(label,'observed',value,'expected',expected,flush=True)
    if value!=expected:raise AssertionError(label)
def test():
    envelope=(HERE/'outer.in').read_bytes()
    source=json.loads(envelope)['UNISSUED_ADAPTER'].encode()
    equal('adapter source before call',source.split(b'\n\nif __name__==')[0]==(HERE/'witness.py').read_bytes().rstrip(),True)
    for tag in TAGS:
        e=json.loads((HERE/(tag+'.in')).read_bytes())
        previous=json.loads((HERE.parent/'review'/(tag+'.worker.in')).read_bytes())['UNISSUED_SCRIPT']
        left,right=previous.split('set +e\n')
        w=e['worker_template']
        equal(tag+' adapter hash',e['outer'],sha(envelope))
        equal(tag+' old call and tail unchanged',w.startswith(left) and w.endswith('set +e\n'+right),True)
        pre=w[len(left):w.index('set +e\n')]
        equal(tag+' pre-entry splice',all(k in pre for k in [sha(source),'@SPEC_SHA@','@ISSUE@','@REQUEST_SHA@',tag,'attempt/START.json','sha256sum -c --quiet']) and 'set +e' not in pre,True)
        equal(tag+' count',len(e['spec_template']['members']),24)
        equal(tag+' old call count',w.count('/scoring_entries.py '),1)
    # Tiny invented package and abstract environment. No original config, real path or input.
    deployed={'scoring_entries.py':b'mock original','mtr_binding.py':b'mock binding'}
    members={n:sha(b) for n,b in deployed.items()}
    deployed['candidate_manifest.json']=encode(members)
    runtime={'host':'mock','versions':dict(python='mock-p',numpy='mock-n',h5py='mock-h'),
             'python':{'path':'/mock/bin','real':'/mock/bin','sha256':sha(b'mock')},
             'modules':{'scoring_entries':{'real':'/mock/scoring_entries.py','sha256':members['scoring_entries.py']}}}
    formal={'sha256':sha(b'fixture')}
    q=encode(dict(formal=formal,split='fixture'))
    step='MOCK_STEP'
    spec=encode(dict(issue='MOCK_A',step=step,request=sha(q),mode='fixture',formal=formal,split='fixture',
                seed=-1,members=members,manifest=sha(deployed['candidate_manifest.json']),bundle='/mock',expected_runtime=runtime))
    good=HERE/'records'/'mock_start.json'
    def attempt(label,expected,files=deployed,store=None,issue='MOCK_A'):
        transitions=[]
        try:
            h=attest(spec,sha(spec),issue,step,sha(q),os.getppid(),q,files.__getitem__,
                     lambda _:runtime,store or (lambda data:publish(good,data)),sha(b'fixed mock worker'))
            transitions.append('would_enter')
            result='saved' if h==sha(good.read_bytes()) else 'wrong'
        except Stop as exc:result=str(exc)
        except OSError as exc:
            if exc.args!=('mock no space',):raise
            result='no_write'
        equal(label,(result,len(transitions)),(expected,int(expected=='saved')))
    attempt('own fresh record','saved')
    record=good.read_bytes()
    equal('own record complete',set(json.loads(record)),set('schema issue step seed mode request worker spec formal bundle manifest members runtime launcher_pid probe_pid time_ns'.split()))
    attempt('only entry byte changed','member:scoring_entries.py',files={**deployed,'scoring_entries.py':deployed['scoring_entries.py']+b'x'})
    attempt('other issue with same preflight','scope',issue='MOCK_B')
    other=encode({**json.loads(record),'issue':'MOCK_B'})
    attempt('other receipt in place of current','readback',store=lambda _:other)
    def failed(data):raise OSError('mock no space')
    attempt('cannot persist','no_write',store=failed)
    print('PASS startup evidence only; no entry or site')
if __name__=='__main__':
    with (HERE/'records'/'single01.txt').open('x',encoding='utf8') as f,redirect_stdout(f),redirect_stderr(f):
        try:test()
        except Exception:
            traceback.print_exc()
            raise SystemExit(1)

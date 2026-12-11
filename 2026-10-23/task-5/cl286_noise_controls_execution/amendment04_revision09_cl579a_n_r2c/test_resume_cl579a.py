"""Fixed CL578 section 4 substitute expectations; no network or N execution."""
from pathlib import Path
import copy,hashlib,json,sys,types,traceback
import p14_native_driver as D
import p14_resume_transport as T
from p14_resume_state import Journal,StopResume,execute_step,write_new
C=Path(__file__).resolve().parent;R=C/'records'/'resume_tests';R.mkdir()
sha=lambda p:hashlib.sha256(Path(p).read_bytes()).hexdigest()
FILES=[Path(__file__),C/'p14_native_driver.py',C/'p14_resume_state.py',C/'p14_resume_transport.py',C/'p14_retry.py'];BEFORE={str(p):sha(p) for p in FILES};write_new(R/'before.json',BEFORE)
# These expected actions are fixed before the first run; no generated oracle.
CASES=[
 ('a',dict(prepare='running',generation=0),[],['prepare_poll']),
 ('b',dict(generation=0),[],['prepare_fetch_local_case']),
 ('c',dict(generation=0),['local_ready'],['first_launch']),
 ('d',dict(generation=1),['local_ready'],['attach_hold_c1']),
 ('e',dict(generation=1,terminal='ack_timeout'),['local_ready'],['capture_before','continue_once']),
 ('f',dict(generation=1,terminal='ack_timeout'),['local_ready','raw_before'],['continue_once']),
 ('g',dict(generation=2),['local_ready','raw_before'],['attach_second']),
 ('h',dict(generation=2,terminal='completed'),['local_ready','raw_before'],['validate_completed','negative1','negative2','compare_launch']),
 ('i',dict(generation=2,terminal='completed',compare='running'),['local_ready','raw_before','validated','negative1','negative2'],['compare_poll']),
 ('j',dict(generation=2,terminal='completed',compare='completed'),['local_ready','raw_before','validated','negative1','negative2'],['compare_fetch_finalize'])]
NEGATIVES=[
 ('generation2_without_before',dict(generation=2),['local_ready']),
 ('comparison_missing_process',dict(generation=2,terminal='completed',compare='failed'),['local_ready','raw_before','validated','negative1','negative2']),
 ('phase_remote_conflict',dict(generation=1,terminal='ack_timeout'),['local_ready','raw_before','validated'])]
write_new(R/'EXPECTED.json',dict(cases=CASES,negative_cases=NEGATIVES,one_shot_max=1,negative_actions=0,c1_ack_sequences=[1,2,3,4],resume_expired_first_launch='stop before controller'))
results=[];originals={k:getattr(D,k) for k in ('gate','query','collect','launch_once')};old_sleep=D.time.sleep
def base_remote(changes):
    r=dict(uploaded=True,prepare='completed',compare='absent',generation=0,terminal=None);r.update(changes);return r
class Harness:
    def __init__(self,name,remote,phases):
        self.root=R/name;self.root.mkdir();self.disk=self.root/'remote.json';write_new(self.disk,remote);self.calls=[];self.expired=False
        self.j=Journal(self.root/'stages')
        for phase in phases:self.j.put(phase,dict(session='substitute-session') if phase=='validated' else dict(value='fixed raw identity') if phase=='raw_before' else {})
        self.counts=dict(prepare=int(remote['prepare']!='absent'),first=int(remote['generation']>=1),continuation=int(remote['generation']>=2),negative1=int('negative1' in phases),negative2=int('negative2' in phases),compare=int(remote['compare']!='absent'))
        self.remote=remote;self.formal=self.root/'synthetic_formal.txt';self.formal.write_bytes(b'substitute journal, no real access')
    def driver(self):
        driver=object.__new__(D.Driver);driver.j=Journal(self.root/'stages');driver.rec=D.unique(self.root,'reboot');driver.approval=self.root/'not-a-real-approval';driver.a={'formal_log_sha256':sha(self.formal)};driver.plan={'formal_log':str(self.formal)};driver.root=self.root;driver.info={'case':'N'}
        driver.remote_snapshot=lambda:copy.deepcopy(self.remote)
        driver.control=lambda comparison=False:lambda op:('compare' if comparison else 'prepare',op)
        driver.materialize=lambda info:self.calls.append(('local_case',info['case']))
        driver.timeout_snapshot=lambda:self.calls.append(('timeout_snapshot',))
        driver.raw_capture=lambda label:dict(value='fixed raw identity')
        def controller(action,hold):
            self.calls.append(('controller',action,hold))
            if action=='launch':self.once('first');self.remote['generation']=1
            elif action=='continue':self.once('continuation');self.remote.update(generation=2,terminal=None)
            elif self.remote['generation']==1:self.remote['terminal']='ack_timeout'
            else:self.remote['terminal']='completed'
            return 1 if hold else 0
        driver.controller=controller
        def validate():self.calls.append(('validate_completed',));driver.j.put('validated',dict(session='substitute-session'))
        driver.validate=validate
        def negative(number):
            name='negative'+str(number);self.once(name);self.calls.append((name,));driver.j.put(name,dict(passed=True))
        driver.negative=negative
        return driver
    def once(self,name):self.counts[name]+=1;assert self.counts[name]<=1,('duplicate',name)
    def gate(self,path,starting=False):
        self.calls.append(('gate',starting))
        if starting and self.expired:raise StopResume('expired new-work window')
    def query(self,argv,*args):self.calls.append(('poll',argv[0]));return {'state':self.remote[argv[0]]}
    def collect(self,command,*args):
        kind=command('fetch')[0];self.calls.append(('fetch_verify',kind))
        return ([dict(case='N')] if kind=='prepare' else [dict(passed=True)]),self.root
    def launch(self,argv,*args):self.once(argv[0]);self.calls.append(('launch',argv[0]));self.remote[argv[0]]='running'
    def bind(self):D.gate=self.gate;D.query=self.query;D.collect=self.collect;D.launch_once=self.launch;D.time.sleep=lambda seconds:self.calls.append(('wait',seconds))
try:
    for name,changes,phases,expected in CASES:
        h=Harness(name,base_remote(changes),phases);h.bind();observed=[]
        for step in range(len(expected)):
            driver=h.driver()  # new object, reread fsynced journal after every simulated restart
            observed.append(execute_step(copy.deepcopy(h.remote),driver.local_state(),driver))
            write_new(h.root/('remote_after_%02d.json'%step),h.remote)
        assert observed==expected and all(n<=1 for n in h.counts.values())
        if name=='a':assert not any(c[:1]==('launch',) for c in h.calls)
        if name=='b':assert ('fetch_verify','prepare') in h.calls and ('local_case','N') in h.calls
        if name=='c':assert ('gate',True) in h.calls
        if name=='d':assert ('controller','attach',True) in h.calls
        if name=='g':assert ('controller','attach',False) in h.calls and h.counts['continuation']==1
        if name=='i':assert not any(c[:1]==('launch',) for c in h.calls)
        if name=='j':assert list(h.root.glob('reboot_*/NATIVE_RESULT.json'))
        row=dict(case=name,expected=expected,observed=observed,calls=h.calls,one_shot_counts=h.counts);results.append(row);print(json.dumps(row),flush=True)
    for name,changes,phases in NEGATIVES:
        h=Harness(name,base_remote(changes),phases);h.bind();stopped=False;reason=None
        try:execute_step(h.remote,h.driver().local_state(),h.driver())
        except StopResume as exc:stopped=True;reason=str(exc)
        assert stopped and h.calls==[]
        row=dict(case=name,expected='stop before action',observed=reason,actions=len(h.calls));results.append(row);print(json.dumps(row),flush=True)
    h=Harness('expired_first',base_remote({}),['local_ready']);h.expired=True;h.bind();stopped=False
    try:execute_step(h.remote,h.driver().local_state(),h.driver())
    except StopResume:stopped=True
    assert stopped and h.counts['first']==0 and not any(c[0]=='controller' for c in h.calls)
    # Directly exercise the actual C1 patch with a substitute production controller.
    d=object.__new__(D.Driver);d.rec=R/'c1_patch';d.rec.mkdir();d.info=dict(root='/own/substitute',freeze_sha256='a'*64,bindings_sha256='b'*64,bindings_path='/own/substitute/binding');d.remote='/own/substitute';d.approval=R/'not-executed';seen=[];argvs=[]
    class Connections:
        def call(self,*args):raise AssertionError('no remote calls permitted')
    def ack(snapshot,*args,**kwargs):seen.append([r['receipt']['sequence'] for r in snapshot['receipts']])
    fake=types.SimpleNamespace(ShortConnections=Connections,acknowledge_snapshot=ack)
    def main(args):argvs.append(args);fake.acknowledge_snapshot(dict(receipts=[dict(receipt=dict(sequence=i)) for i in range(1,6)]));return 1 if len(argvs)==1 else 0
    fake.main=main;d.context=lambda:fake
    d.remote_snapshot=lambda:dict(generation=1,terminal='ack_timeout')
    d.controller('attach',True)
    d.remote_snapshot=lambda:dict(generation=2,terminal='completed')
    d.controller('attach',False)
    assert seen==[[1,2,3,4],[1,2,3,4,5]] and all(args[-2:]==['--attach','truth_run_01'] for args in argvs)
    results.append(dict(case='actual_C1_patch',expected=[[1,2,3,4],[1,2,3,4,5]],observed=seen))
    # Actual fetch verifier: file SHA and final marker bind the same result bytes.
    folder=R/'fetch_verify';folder.mkdir();raw=json.dumps(dict(infos=[dict(passed=True)])).encode();done=dict(result_sha256=hashlib.sha256(raw).hexdigest());files={'result.json':raw,'done.json':json.dumps(done).encode()}
    import base64
    fetch=dict(state=dict(state='completed',done=done),files={n:dict(base64=base64.b64encode(v).decode(),sha256=hashlib.sha256(v).hexdigest()) for n,v in files.items()})
    old_query=T.query;T.query=lambda *args,**kwargs:fetch
    try:infos,path=T.collect(lambda op:[],folder)
    finally:T.query=old_query
    assert infos==[dict(passed=True)] and (path/'result.json').read_bytes()==raw
    # Partial stage JSON is retained byte-for-byte and a new diagnostic is saved.
    broken=R/'partial_stage';broken.mkdir();stages=broken/'stages';stages.mkdir();bad=stages/'0001.json';bad.write_bytes(b'{"event":');before_bad=sha(bad);stopped=False
    try:Journal(stages)
    except StopResume:stopped=True
    assert stopped and sha(bad)==before_bad and len(list(broken.glob('incomplete_records_*.json')))==1
    # CL579 fixed additional expectations: constant clock, absent/failed attach, sequence negatives.
    import p14_resume_state as S
    saved_clock=S.time.time_ns;S.time.time_ns=lambda:7
    try:
        j=Journal(R/'constant_clock')
        for i in range(12):j.put('event_%02d'%i,dict(index=i))
        reopened=Journal(R/'constant_clock')
        assert [row['data']['index'] for row,h in reopened.events]==list(range(12))
    finally:S.time.time_ns=saved_clock
    results.append(dict(case='k',expected=list(range(12)),observed=[row['data']['index'] for row,h in reopened.events]))
    for name,remote in [('l',dict(generation=0,terminal=None)),('m',dict(generation=1,terminal='failed'))]:
        calls=[]
        fake.main=lambda args:(calls.append(args) or 1)
        d.remote_snapshot=lambda:remote
        stopped=False
        try:d.controller('attach',True)
        except StopResume:stopped=True
        assert stopped and len(calls)==1 and calls[0][-2:]==['--attach','truth_run_01']
        results.append(dict(case=name,expected='StopResume, one attach, zero launch/capture',observed=dict(stopped=stopped,attaches=len(calls))))
    for name,names in [('gap',['000001_a.json','000002_b.json','000004_c.json']),('duplicate',['000001_a.json','000001_b.json'])]:
        folder=R/name;folder.mkdir()
        for filename in names:write_new(folder/filename,dict(event='fixture',data={},at=0,previous=None))
        fixture_hashes={str(p):sha(p) for p in folder.glob('*.json')}
        prior_diagnostics=set(R.glob('incomplete_records_*.json'))
        stopped=False
        try:Journal(folder)
        except StopResume:stopped=True
        assert stopped
        assert {str(p):sha(p) for p in folder.glob('*.json')}==fixture_hashes
        assert len(set(R.glob('incomplete_records_*.json'))-prior_diagnostics)==1
        results.append(dict(case=name,expected='stop before action',observed=stopped))
    folder=R/'n';folder.mkdir();stages=folder/'stages';stages.mkdir()
    bad=stages/'000001_local_ready.json';bad.write_bytes(b'{"event":');original_hash=sha(bad);stopped=False
    try:Journal(stages)
    except StopResume:stopped=True
    diagnostics=list(folder.glob('incomplete_records_*.json'))
    assert stopped and sha(bad)==original_hash and len(diagnostics)==1
    diagnostic=json.loads(diagnostics[0].read_bytes());assert diagnostic['category']=='incomplete_json'
    results.append(dict(case='n',expected='stop; unchanged bytes; one incomplete_json diagnostic',observed=diagnostic))
    write_new(R/'RESULT.json',dict(passed=True,required_cases=10,required_negatives=3,observations=results,extra_checks=['expired first launch stops','actual C1 attach patch','actual SHA-verified fetch','partial JSON retained with new diagnostic'],scope='actual dispatcher and Driver.perform with substituted transport/controller/materializer/negative body; real production entry never executed'))
except BaseException:
    with (R/'FIRST_ERROR.txt').open('x',encoding='utf-8') as f:traceback.print_exc(file=f)
    raise
finally:
    for k,v in originals.items():setattr(D,k,v)
    D.time.sleep=old_sleep;after={str(p):sha(p) for p in FILES};write_new(R/'after.json',dict(scripts=after,unchanged=after==BEFORE));assert after==BEFORE
print('RESUME_TESTS_PASSED',flush=True)

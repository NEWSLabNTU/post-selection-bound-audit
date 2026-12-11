"""CL578 N-only shell with explicit --resume. Candidate/scientific code unchanged."""
from pathlib import Path
import argparse,base64,copy,datetime,hashlib,io,json,os,re,shlex,shutil,subprocess,sys,tarfile,time,uuid,contextlib
from p14_resume_state import Journal,StopResume,write_new,sha,execute_step
from p14_resume_transport import query,collect,launch_once,unique,parse
from p14_retry import run_retry
C=Path(__file__).resolve().parent;B=C.parent
def load(p):return json.loads(Path(p).read_bytes())
def gate(path,starting=False):
    a=load(path);plan=load(C/'n_payload/PLAN.json');cfg=load(C/'n_payload/production_config.json')
    assert os.name=='nt' and a.get('approved') is True and a.get('cl308_window_released') is True
    assert plan['cases']==['N'] and a['training_watch']==cfg['training_watch']
    assert re.fullmatch('[0-9a-f]{64}',a['launch_ruling_sha256'])
    for key,name in (('driver_sha256','p14_native_driver.py'),('uploader_sha256','p14_upload_n.py'),('lock_holder_sha256','p14_lock_holder.py'),('payload_manifest_sha256','n_payload/PAYLOAD_MANIFEST.json')):assert a[key]==sha(C/name)
    assert a['local_helpers_manifest_sha256']==sha(C/'LOCAL_HELPERS.json')
    required=load(C/'LOCAL_HELPERS.json');assert set(a['local_helpers'])==set(required)
    for name,h in required.items():assert sha(C/name)==h==a['local_helpers'][name]
    for name,h in load(C/'n_payload/PAYLOAD_MANIFEST.json').items():assert sha(C/'n_payload'/name)==h
    if starting:
        now=datetime.datetime.now(datetime.timezone.utc);assert datetime.datetime.fromisoformat(a['not_before_utc'])<=now<datetime.datetime.fromisoformat(a['expires_at_utc'])
    assert not (C/'STOP_AFTER_CURRENT').exists() and shutil.disk_usage(B).free>=80000000000
    return a,plan
@contextlib.contextmanager
def desktop_owner():
    import ctypes
    kernel=ctypes.WinDLL('kernel32',use_last_error=True);kernel.CreateMutexW.restype=ctypes.c_void_p
    kernel.CreateMutexW.argtypes=[ctypes.c_void_p,ctypes.c_int,ctypes.c_wchar_p];kernel.CloseHandle.argtypes=[ctypes.c_void_p]
    handle=kernel.CreateMutexW(None,False,'Local\\CL578_'+hashlib.sha256(str(C).encode()).hexdigest())
    if not handle:raise ctypes.WinError(ctypes.get_last_error())
    try:
        if ctypes.get_last_error()==183:raise StopResume('another r2 desktop driver owns this package')
        yield
    finally:kernel.CloseHandle(handle)
class Driver:
    def __init__(self,approval,resume):
        self.approval=Path(approval).resolve();self.a,self.plan=gate(self.approval)
        self.state=C/'n_resume_records_cl579a'
        if not resume and self.state.exists():raise StopResume('use --resume for existing disk state')
        self.state.mkdir(exist_ok=True);self.j=Journal(self.state/'stages');self.rec=unique(self.state,'invocation')
        self.root=Path(self.plan['local_roots']['N']);self.task=self.root/'task';self.remote=self.plan['remote_root'];self.remote_state=None
        self.ssh=[self.plan['desktop_ssh'],'-T','-o','BatchMode=yes','-o','StrictHostKeyChecking=yes','-o','ConnectTimeout=30',self.plan['target']]
        self.info=self.j.get('prepared_info');self.CT=None
    def cmd(self,path,args=()):
        return self.ssh+[shlex.join(['nice','-n','19','ionice','-c2','-n7','env','OMP_NUM_THREADS=1','OPENBLAS_NUM_THREADS=1','MKL_NUM_THREADS=1','CL286_P14_BUNDLE='+self.remote,'CL286_P14_APPROVAL_SHA='+sha(self.approval),self.plan['server_python'],'-B',path]+list(args))]
    def stdin(self,source,args=()):return [sys.executable,'-B',str(C/'p14_stdin_ssh.py'),str(C/source)]+self.cmd('-',args)
    def control(self,comparison=False):
        path=self.remote+('/comparison' if comparison else '')+'/p14_prepare_control.py'
        return lambda op:self.cmd(path,[op,'N']+(['N'] if op=='launch' else []))
    def remote_snapshot(self):
        return query(self.stdin('p14_inventory_remote.py'),self.rec,'inventory','P14_INVENTORY ')
    def local_state(self):return {name:self.j.has(name) for name in ('upload_intent','prepare_intent','local_ready','first_intent','continue_intent','raw_before','validated','negative1_intent','negative1','negative2_intent','negative2','compare_intent')}
    def context(self):
        if self.CT is None:
            sys.path.insert(0,str(self.task/'amendment04'));import cl286_controller as CT
            assert Path(CT.__file__).resolve()==(self.task/'amendment04/cl286_controller.py').resolve();self.CT=CT
        return self.CT
    def remember(self,event,value):
        if self.j.has(event):
            if self.j.get(event)!=value:raise StopResume('stage value conflicts: '+event)
            return value
        return self.j.put(event,value)
    def recover_through47(self):
        CT=self.context();log=self.root/'cl149_seed2_usability_gate/DEV_TRUTH_ACCESS_LOG.md'
        CT.inspect_journal(log,recover=True)  # production recovery only, never reimplemented
        raw=log.read_bytes();starts=list(re.finditer(r'\n##[ \t]*第[ \t]*([0-9]+)[ \t]*条'.encode('utf-8'),raw))
        following=[m.start() for m in starts if int(m[1])==48]
        if len(following)>1:raise StopResume('ambiguous entry 48')
        end=following[0] if following else len(raw);prefix=raw[:end];tail=raw[end:]
        assert CT.last_number(prefix)==47
        timeout=self.j.get('timeout');receipt=timeout['receipts'][0]['receipt']['payload'];ack=CT.existing_receipt(prefix,receipt)
        assert ack['number']==47 and ack['before_sha256']==self.a['formal_log_sha256'] and ack['after_sha256']==hashlib.sha256(prefix).hexdigest()
        data=dict(entry48_offset=following[0] if following else None,prefix_sha256=hashlib.sha256(prefix).hexdigest(),tail_sha256=hashlib.sha256(tail).hexdigest(),prefix_bytes=len(prefix),journal_sha256=hashlib.sha256(raw).hexdigest())
        print('P14_THROUGH47 '+json.dumps(data),flush=True)
        old=self.j.get('through47')
        if old:
            assert sha(old['path'])==data['prefix_sha256'];return Path(old['path'])
        dest=self.rec/('through47_'+uuid.uuid4().hex+'.bin')
        with dest.open('xb') as f:f.write(prefix);f.flush();os.fsync(f.fileno())
        self.j.put('through47',dict(data,path=str(dest)));return dest
    def materialize(self,info):
        raw=base64.b64decode(info['archive_base64'],validate=True);assert hashlib.sha256(raw).hexdigest()==info['archive_sha256']
        if self.root.exists():
            # Directory publication happens only after every initial file is fsynced.
            assert load(self.root/'PREPARED.json')==info
            for name,h in info['members'].items():
                if name!='REPORT_CL286.md':assert sha(self.task/name)==h
            return
        staging=self.root.with_name(self.root.name+'_stage_'+uuid.uuid4().hex);staging.mkdir();task=staging/'task';task.mkdir()
        write_new(self.rec/('materialize_'+uuid.uuid4().hex+'.json'),dict(staging=str(staging),destination=str(self.root),policy='preserve abandoned staging; never reuse partial files'))
        with tarfile.open(fileobj=io.BytesIO(raw),mode='r:') as tar:
            assert {m.name for m in tar.getmembers()}==set(info['members'])
            for m in tar.getmembers():
                dest=task/m.name;assert m.isfile() and dest.resolve().is_relative_to(task.resolve());body=tar.extractfile(m).read();assert hashlib.sha256(body).hexdigest()==info['members'][m.name]
                dest.parent.mkdir(parents=True,exist_ok=True)
                with dest.open('xb') as f:f.write(body);f.flush();os.fsync(f.fileno())
        formal=Path(self.plan['formal_log']);assert sha(formal)==self.a['formal_log_sha256'];log=staging/'cl149_seed2_usability_gate/DEV_TRUTH_ACCESS_LOG.md';log.parent.mkdir()
        with log.open('xb') as f:f.write(formal.read_bytes());f.flush();os.fsync(f.fileno())
        write_new(staging/'PREPARED.json',info)
        import ctypes
        move=ctypes.WinDLL('kernel32',use_last_error=True).MoveFileExW;move.argtypes=[ctypes.c_wchar_p,ctypes.c_wchar_p,ctypes.c_uint32]
        assert staging.resolve().parent==self.root.resolve().parent==B.resolve()
        if not move(str(staging),str(self.root),8):raise ctypes.WinError(ctypes.get_last_error())  # WRITE_THROUGH, no replace
    def controller(self,action,hold):
        CT=self.context();original=CT.ShortConnections.call;ack=CT.acknowledge_snapshot
        calls=[];self.controller_calls=calls;info=self.info
        def call(conn,argv,label):
            argv=list(argv)
            if label in ('launch','poll','reconcile','ack'):
                parts=shlex.split(argv[-1]);assert parts[2]==conn.package+'/cl286_truth.py';parts[2]=info['root']+'/p14_entry.py'
                argv[-1]=shlex.join(['nice','-n','19','ionice','-c2','-n7','env','OMP_NUM_THREADS=1','OPENBLAS_NUM_THREADS=1','MKL_NUM_THREADS=1','CL286_P14_BUNDLE='+self.remote,'CL286_P14_APPROVAL_SHA='+sha(self.approval)]+parts)
            calls.append(dict(label=label,argv=argv,at=time.time()));return original(conn,argv,label)
        def observed(snapshot,*args,**kwargs):
            write_new(self.rec/('snapshot_'+uuid.uuid4().hex+'.json'),snapshot)
            value=copy.deepcopy(snapshot)
            if hold:value['receipts']=[r for r in value['receipts'] if r['receipt']['sequence']<5]
            return ack(value,*args,**kwargs)
        CT.ShortConnections.call=call;CT.acknowledge_snapshot=observed
        args=['--freeze-sha',info['freeze_sha256'],'--bindings-sha',info['bindings_sha256'],'--remote-bindings',info['bindings_path']]
        if action!='launch':args+=['--'+action,'truth_run_01']
        try:rc=CT.main(args)
        finally:
            CT.ShortConnections.call=original;CT.acknowledge_snapshot=ack;write_new(self.rec/('controller_calls_'+uuid.uuid4().hex+'.json'),calls)
        if rc!=(1 if hold else 0):raise StopResume('controller rc differs: '+str(rc))
        remote=self.remote_snapshot()
        expected=(1,'ack_timeout') if action=='launch' or hold else (2,'completed')
        observed=(remote.get('generation'),remote.get('terminal'))
        write_new(self.rec/('controller_post_'+uuid.uuid4().hex+'.json'),dict(action=action,hold=hold,expected=expected,observed=observed))
        if observed!=expected:raise StopResume('controller post-state differs: '+str(observed)+' expected '+str(expected))
        return rc
    def rpc_snapshot(self):
        CT=self.context();cfg=load(self.task/'amendment04/config.json');info=self.info
        conn=CT.ShortConnections(CT.desktop_environment(cfg),cfg['launch']['python'],info['root']+'/amendment04',(info['root']+'/CODE_FREEZE_CL286_AMENDMENT_04.md',info['freeze_sha256'],info['bindings_path'],info['bindings_sha256']),unique(self.rec,'read_connection'),cfg['transport'])
        # Build the production poll request and route it through the same external entry.
        identity=dict(run_id='truth_run_01',freeze_sha256=info['freeze_sha256'],bindings_sha256=info['bindings_sha256'],mode='truth')
        args=[]
        for k,v in zip(('freeze','freeze-sha','bindings','bindings-sha'),conn.auth):args+=['--'+k,v]
        args+=['--transport-op','poll','--request-json',base64.b64encode(json.dumps(identity).encode()).decode()]
        return query(self.cmd(info['root']+'/p14_entry.py',args),self.rec,'truth_poll','CL286_RPC ')
    def timeout_snapshot(self):
        if self.j.has('timeout'):return self.j.get('timeout')
        snap=self.rpc_snapshot();assert snap['launch']['generation']==1 and snap['terminal']['status']=='ack_timeout'
        assert [r['receipt']['role'] for r in snap['receipts']]==['A1','A2','A3','B1','C1'] and snap['receipts'][-1]['ack'] is None
        return self.j.put('timeout',snap)
    def raw_capture(self,label):
        return query(self.cmd(self.info['root']+'/p14_capture.py'),self.rec,label,'P14_RAW_IDENTITY ')
    def selected_session(self):
        base=self.task/'truth_run_01';folders=[base]+sorted((base/'controller_sessions').glob('*'));valid=[];pubs=[]
        for p in folders:
            publication=p/'publication.json'
            if publication.exists():pubs.append(p)
            paths=[p/'controller_session.json',p/'remote_final_status.json']
            if not all(q.exists() for q in paths):continue
            try:session,final=[load(q) for q in paths]
            except (ValueError,UnicodeError) as exc:
                write_new(self.rec/('incomplete_session_'+uuid.uuid4().hex+'.json'),dict(paths=[str(q) for q in paths],error=str(exc),policy='preserved; fresh controller session required'));continue
            if session['action'] not in ('launch','attach','continue'):raise StopResume('unknown controller action')
            if final.get('launch',{}).get('generation')==2 and final.get('terminal',{}).get('status')=='completed' and len(final.get('receipts',[]))==15 and final['receipts'][4]['ack'] is not None:valid.append((p,session,final))
        if not pubs:return None
        if len(pubs)!=1:raise StopResume('publication must exist in exactly one session')
        matches=[r for r in valid if r[0]==pubs[0]]
        if len(matches)!=1:raise StopResume('publication is not in C1-acknowledged completed generation 2 session')
        p,session,final=matches[0];publication=load(p/'publication.json')
        assert publication['appended'] in (True,False) and publication['sha256']==sha(p/'REPORT_CL286.md')
        marker=('\n<!-- CL286 amendment04 report '+publication['sha256']+' -->\n').encode();section=marker+(p/'REPORT_CL286.md').read_bytes()+b'\n<!-- /CL286 amendment04 report -->\n'
        taskbody=(self.task/'REPORT_CL286.md').read_bytes();assert taskbody.count(b'<!-- CL286 amendment04 report ')==1 and taskbody.count(section)==1
        return p,session,final
    def validate(self):
        CT=self.context();selected=self.selected_session()
        if selected is None:
            self.controller('attach',False);selected=self.selected_session()
        if selected is None:raise StopResume('completed session has no publication')
        p,session,final=selected;initial=self.j.get('timeout');assert initial
        assert final['run_id']==initial['run_id']=='truth_run_01' and final['launch']['generation']==2
        assert [r['receipt']['payload'] for r in final['receipts'][:5]]==[r['receipt']['payload'] for r in initial['receipts']]
        assert final['terminal']['status']=='completed' and len(final['receipts'])==15
        log=self.root/'cl149_seed2_usability_gate/DEV_TRUTH_ACCESS_LOG.md';CT.inspect_journal(log,recover=True)
        assert CT.last_number(log.read_bytes())==61 and [r['ack']['acknowledgement']['number'] for r in final['receipts']]==list(range(47,62))
        after=self.raw_capture('raw_after');assert after==self.j.get('raw_before')
        self.remember('raw_after',after);self.recover_through47()
        self.j.put('validated',dict(session=str(p),action=session['action'],final=final,publication=load(p/'publication.json')))
    def negative(self,number):
        CT=self.context();cfg=load(self.task/'amendment04/config.json');info=self.info;final=self.j.get('validated')['final'];name='negative'+str(number)
        folder=self.root/name;folder.mkdir();log=folder/'log.md';identity={k:final[k] for k in ('run_id','freeze_sha256','bindings_sha256','mode')};one=copy.deepcopy(final);one['receipts']=one['receipts'][:1]
        conn=CT.ShortConnections(CT.desktop_environment(cfg),cfg['launch']['python'],info['root']+'/amendment04',(info['root']+'/CODE_FREEZE_CL286_AMENDMENT_04.md',info['freeze_sha256'],info['bindings_path'],info['bindings_sha256']),folder/'connections',cfg['transport'])
        # An unexpected RPC is itself a failed negative; never send it to the server.
        rpc_calls=[]
        def forbidden(*args,**kwargs):rpc_calls.append(args);raise AssertionError('negative unexpectedly attempted acknowledgement RPC')
        conn.rpc=forbidden;before=self.a['formal_log_sha256'];desktop=Path(self.j.get('validated')['session'])/'desktop.json'
        if number==1:
            with log.open('xb') as f:f.write(Path(self.j.get('through47')['path']).read_bytes()+b'\nP14 foreign bytes\n');f.flush();os.fsync(f.fileno())
            caught=None
            try:CT.acknowledge_snapshot(one,conn,identity,log,before,desktop,folder)
            except ValueError as exc:caught=str(exc)
            assert caught=='same receipt key has different authoritative content' and not rpc_calls
            result=dict(foreign_error=caught,ack_rpcs=0)
        else:
            formal=Path(self.plan['formal_log']);assert sha(formal)==before;body=formal.read_bytes()
            with log.open('xb') as f:f.write(body);f.flush();os.fsync(f.fileno())
            ready=folder/'locked.json';one['receipts'][0]['ack']=None
            with (folder/'lock.stdout.txt').open('xb') as out,(folder/'lock.stderr.txt').open('xb') as err:
                child=subprocess.Popen([sys.executable,'-B',str(C/'p14_lock_holder.py'),str(self.root),str(log),str(ready)],stdout=out,stderr=err,creationflags=subprocess.CREATE_NO_WINDOW)
                deadline=time.monotonic()+15
                while not ready.exists() and child.poll() is None and time.monotonic()<deadline:time.sleep(.05)
                assert ready.exists();caught=None;start=time.monotonic()
                try:CT.acknowledge_snapshot(one,conn,identity,log,before,desktop,folder)
                except OSError as exc:caught=dict(winerror=exc.winerror,message=str(exc))
                elapsed=time.monotonic()-start;rc=child.wait(timeout=10)
            assert caught and caught['winerror']==32 and not rpc_calls and rc==0 and log.read_bytes()==body
            result=dict(lock_error=caught,wait_seconds=elapsed,holder_seconds=4,ack_rpcs=0)
        self.j.put(name,result)
    def perform(self,action):
        gate(self.approval,starting=action in ('upload','prepare_launch','first_launch'))
        if action=='upload':
            self.j.put('upload_intent',{});launch_once(self.stdin('p14_upload_n.py',[base64.b64encode(self.approval.read_bytes()).decode()]),self.rec)
        elif action=='prepare_launch':self.j.put('prepare_intent',{});launch_once(self.control()('launch'),self.rec)
        elif action in ('prepare_poll','compare_poll'):
            state=query(self.control(action=='compare_poll')('poll'),self.rec,action)
            if state['state']=='failed':raise StopResume(str(state))
            time.sleep(30)
        elif action=='prepare_fetch_local_case':
            infos,where=collect(self.control(),self.rec);assert len(infos)==1 and infos[0]['case']=='N';self.info=self.remember('prepared_info',infos[0]);self.materialize(self.info);self.j.put('local_ready',dict(root=str(self.root)))
        elif action=='first_launch':self.j.put('first_intent',{});self.controller('launch',True)
        elif action in ('attach_first_pending','attach_hold_c1'):self.controller('attach',True)
        elif action=='capture_before':
            self.timeout_snapshot();before=self.raw_capture('raw_before')
            # Read again after capture: generation 2 must still be absent before commit.
            assert self.remote_snapshot()['generation']==1;self.j.put('raw_before',before)
        elif action=='continue_once':self.timeout_snapshot();self.j.put('continue_intent',{});self.controller('continue',False)
        elif action=='attach_continue_pending':
            # Do not attach with normal acknowledgements to an unresolved gen-1 launch.
            for unused in range(10):
                if self.remote_snapshot()['generation']==2:return
                time.sleep(30)
            raise StopResume('continue intent exists but generation 2 is unconfirmed; no resend')
        elif action=='attach_second':self.controller('attach',False)
        elif action=='validate_completed':self.validate()
        elif action in ('negative1','negative2'):self.j.put(action+'_intent',{});self.negative(int(action[-1]))
        elif action=='compare_launch':self.j.put('compare_intent',{});launch_once(self.control(True)('launch'),self.rec)
        elif action=='compare_fetch_finalize':
            infos,where=collect(self.control(True),self.rec);assert len(infos)==1 and infos[0]['passed'] is True
            formal=Path(self.plan['formal_log']);assert sha(formal)==self.a['formal_log_sha256']
            result=dict(passed=True,case='N',result=infos[0],formal_unchanged=True,comparison_evidence=str(where),session=self.j.get('validated')['session'])
            self.j.put('completed',result);write_new(self.rec/'NATIVE_RESULT.json',result)
        else:raise StopResume('unknown next action')
    def run(self):
        run_retry(self.ssh+['nvidia-smi'],'00_nvidia_smi',self.rec,60,10)
        for unused in range(100000):
            gate(self.approval)
            if self.j.has('completed'):
                # If power failed after stage fsync, publish a new result, never overwrite.
                if not (self.rec/'NATIVE_RESULT.json').exists():write_new(self.rec/'NATIVE_RESULT.json',self.j.get('completed'))
                return
            remote=self.remote_snapshot();self.remote_state=remote;local=self.local_state()
            write_new(self.rec/('decision_'+uuid.uuid4().hex+'.json'),dict(remote=remote,local=local))
            execute_step(remote,local,self)
        raise StopResume('bounded stage loop exhausted; remote left untouched')
def main():
    p=argparse.ArgumentParser();p.add_argument('--approval',required=True);p.add_argument('--resume',action='store_true');a=p.parse_args()
    with desktop_owner():
        driver=Driver(a.approval,a.resume)
        try:driver.run()
        except BaseException as exc:write_new(driver.rec/('STOP_'+uuid.uuid4().hex+'.json'),dict(error=repr(exc),remote_untouched=True));raise
if __name__=='__main__':main()

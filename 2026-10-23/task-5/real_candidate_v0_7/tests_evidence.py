"""Actual relay/receiver functions; child/kernel boundaries are explicit local mocks.
Only the two named local Python pipe fixtures start a process. No Linux or SSH.
"""
import ast
import base64
from contextlib import ExitStack
import hashlib
import json
from pathlib import Path
import sys
import tempfile
import types
import unittest
from unittest.mock import Mock, patch

import contract
import linux_kernel as kernel
import protocol as p
import remote
import validation_entry as entry

ROOT=Path(__file__).parent
TERMINAL={'exit_code':0,'stdout':'LoadState=not-found\nActiveState=inactive\nSubState=dead\nControlGroup=\n','stderr':''}


def wire(files=None, observation=None):
    return b''.join(p.encode(r) for r in p.frames(files or {},observation or {}))


def row(raw=b'', err=b'', code=7, capture_error=None):
    return {'pid':1729,'identity':{'pid':1729,'start_ticks':321,'ppid':11,'sid':11,'pgid':11},
            'exit_code':code,'stdout':raw,'stderr':err,'started_ns':100,'finished_ns':200,'seconds':.1,
            'streams':{'stdout':p.byte_facts(raw,True),'stderr':p.byte_facts(err,True)},
            'capture_error':capture_error}


def evidence(files): return json.loads(files['result.json'])


def parts(fragment): return b''.join(base64.b64decode(r['base64']) for r in fragment['parts'])


class RelayTests(unittest.TestCase):
    def scope(self, child, case='V5', emit_failure=False):
        calls=[];unit=contract.UNITS[case];cg='/mock/'+unit
        def required(path):
            name=str(path)
            if name=='/proc/self/cgroup':return '0::'+cg
            return {'memory.max':'8589934592','memory.swap.max':'0','pids.max':'64'}[Path(name).name]
        props='ControlGroup='+cg+'\nRuntimeMaxUSec=45s\nTimeoutStopUSec=5s\nKillMode=control-group\nSendSIGKILL=yes\n'
        def emit(files,obs,seconds=5):
            if emit_failure and not calls:
                calls.append({'pre_emit_refusal':True});raise ValueError('final observation line cap')
            raw=wire(files,obs);receiver=p.Receiver();receiver.feed(raw);receiver.finish()
            calls.append({'files':files,'observation':obs,'wire':raw,'receiver':receiver})
        with ExitStack() as s:
            s.enter_context(patch.object(remote.signal,'SIGALRM',14,create=True))
            s.enter_context(patch.object(remote.signal,'SIGHUP',1,create=True))
            s.enter_context(patch.object(remote.signal,'alarm',create=True))
            s.enter_context(patch.object(remote.signal,'signal'))
            s.enter_context(patch.object(remote.os,'sched_getaffinity',return_value={3},create=True))
            s.enter_context(patch.object(remote,'required_text',side_effect=required))
            s.enter_context(patch.object(remote,'read_text',return_value={'status':'ABSENT'}))
            s.enter_context(patch.object(remote,'checked',return_value={'stdout':props,'exit_code':0}))
            s.enter_context(patch.object(remote,'bounded_child',return_value=child))
            s.enter_context(patch.object(remote,'emit_reports',side_effect=emit))
            code=remote.scope_stage({},case,3)
        return code,calls[-1]

    def parent(self, child):
        calls=[]
        def emit(files,obs,seconds=5):
            raw=wire(files,obs);receiver=p.Receiver();receiver.feed(raw);receiver.finish()
            calls.append({'files':files,'observation':obs,'receiver':receiver,'wire':raw})
        with ExitStack() as s:
            s.enter_context(patch.object(remote.sys,'platform','linux'))
            s.enter_context(patch.object(remote.signal,'SIGALRM',14,create=True))
            s.enter_context(patch.object(remote.signal,'SIGHUP',1,create=True))
            s.enter_context(patch.object(remote.signal,'alarm',create=True))
            s.enter_context(patch.object(remote.signal,'signal'))
            s.enter_context(patch.object(remote,'preflight',return_value=({'fixture':'NOT_NATIVE'},3)))
            s.enter_context(patch.object(remote,'bounded_child',return_value=child))
            s.enter_context(patch.object(remote,'command',return_value=TERMINAL))
            s.enter_context(patch.object(remote,'emit_reports',side_effect=emit))
            code=remote.remote_case({},'V5')
        return code,calls[-1]

    def native(self):
        return {'result.json':json.dumps({'worker':{'exit_code':0},'cleanup':{'after':[]}}).encode(),
                'checks.json':b'{"status":"OBSERVED"}','native.log':b'original worker log'}

    def test_complete_success_unchanged_native_files_through_actual_layers(self):
        native=self.native();a,s=self.scope(row(wire(native),code=0));b,r=self.parent(row(s['wire'],code=a))
        self.assertEqual((a,b),(0,0));self.assertEqual(r['files'],native)
        entry.validate_result('V5',r['receiver'])
        print(json.dumps({'test':'ACTUAL_RELAY_SUCCESS','child_boundary':'mock','namespace_exit':a,
              'parent_exit':b,'original_files_unchanged':r['files']==native,'observation':r['observation']}))

    def test_nonzero_complete_report_preserved_but_rejected(self):
        native=self.native();a,s=self.scope(row(wire(native),b'PRIMARY_FAILURE',7));b,r=self.parent(row(s['wire'],code=a))
        self.assertEqual((a,b),(7,1));self.assertEqual(r['files'],native)
        self.assertEqual(r['observation']['scope_final']['observation']['stderr'],'PRIMARY_FAILURE')
        with self.assertRaises(RuntimeError):entry.validate_result('V5',r['receiver'])

    def test_no_report_primary_stderr_survives_scope_and_parent(self):
        child=row(b'',b'OSError EAGAIN FIRST_CAUSE',7)
        a,s=self.scope(child);b,r=self.parent(row(s['wire'],code=a))
        self.assertEqual((a,b),(1,1));d=evidence(r['files'])
        self.assertEqual(d['child']['exit_code'],7);self.assertIn('incomplete',d['protocol_error']['error'])
        self.assertEqual(parts(json.loads(r['files']['native.log'])['streams']['stderr']),child['stderr'])
        self.assertEqual(d['report_origin'],'outer_failure_diagnostic')
        print(json.dumps({'test':'ACTUAL_TWO_LAYER_FAILURE','mock_child':True,'diagnostic':d,
                          'raw_fragments':json.loads(r['files']['native.log']),'outer':r['observation']}))

    def test_half_and_bad_frame_remain_failure_with_distinct_protocol_error(self):
        for raw in (b'CL52K {"kind":"final"',b'CL52K not-json\n',b'bad\n'):
            with self.subTest(raw=raw):
                code,s=self.scope(row(raw,b'FIRST',-9))
                d=evidence(s['files']);self.assertEqual(code,1);self.assertEqual(d['child']['exit_code'],-9)
                self.assertIsNotNone(d['protocol_error']);self.assertEqual(parts(json.loads(s['files']['native.log'])['streams']['stdout']),raw)

    def test_first_layer_facts_survive_second_finish_failure(self):
        a,s=self.scope(row(b'',b'PRIMARY',7))
        # Valid diagnostic files received, but outer scope final is cut off.
        raw=b''.join(p.encode(x) for x in list(p.frames(s['files'],s['observation']))[:-1])
        b,r=self.parent(row(raw,b'OUTER_SECONDARY',1))
        d=evidence(r['files']);self.assertEqual(b,1)
        self.assertEqual(d['upstream_diagnostic']['child']['exit_code'],7)
        self.assertEqual(d['child']['exit_code'],1)
        self.assertEqual(d['upstream_diagnostic']['child']['streams']['stderr']['received_sha256'],hashlib.sha256(b'PRIMARY').hexdigest())
        self.assertIn('incomplete',d['protocol_error']['error'])
        print(json.dumps({'test':'SECOND_PARSE_FAILURE_RETAINS_FIRST','child_boundary':'mock','diagnostic':d}))

    def test_bounded_child_capture_error_and_parse_error_both_survive(self):
        e=kernel.error_record(TimeoutError('deadline'),'BOUNDED_CHILD_IO')
        _,s=self.scope(row(b'partial',b'PRIMARY',None,e));d=evidence(s['files'])
        self.assertIsNone(d['child']['exit_code']);self.assertTrue(d['child']['exit_code_unknown'])
        self.assertEqual(d['execution_error']['error_type'],'TimeoutError');self.assertIsNotNone(d['protocol_error'])

    def test_emission_precheck_failure_keeps_completed_child_reports(self):
        _,s=self.scope(row(wire(self.native()),b'X'*140000,0),emit_failure=True)
        d=evidence(s['files']);self.assertEqual(d['child']['exit_code'],0)
        self.assertIn('line cap',d['execution_error']['error']);self.assertEqual(d['status'],'FAILED_DIAGNOSTIC')
        self.assertIn('checks.json',json.loads(s['files']['native.log'])['complete_received_files'])

    def test_large_diagnostic_files_are_framed_under_unchanged_limits(self):
        child=row(b'a'*(p.WIRE_LIMIT+17),b'Z'*300000,None)
        files=p.failure_files('SCOPE',child,execution_error=kernel.error_record(RuntimeError('cap'),'BOUNDED_CHILD_IO'))
        raw=wire(files,{'status':'STOPPED','report_origin':'outer_failure_diagnostic'})
        self.assertLess(max(map(len,raw.splitlines())),p.LINE_LIMIT)
        self.assertTrue(all(len(v)<=p.FILE_LIMIT for v in files.values()));self.assertLess(len(raw),p.WIRE_LIMIT)
        r=p.Receiver();r.feed(raw);r.finish()
        diagnostic=json.loads(files['native.log'])['streams']['stdout']
        self.assertTrue(diagnostic['fragment_truncated']);self.assertEqual(diagnostic['available_bytes'],len(child['stdout']))
        self.assertEqual(diagnostic['available_sha256'],hashlib.sha256(child['stdout']).hexdigest())
        print(json.dumps({'test':'LARGE_DIAGNOSTIC_BOUNDED','files':{n:len(v) for n,v in files.items()},
            'wire_bytes':len(raw),'largest_frame':max(map(len,raw.splitlines())),
            'stdout_observed_bytes':len(child['stdout']),'stdout_fragment_truncated':True,'scientific_success':False}))

    def test_failure_serialization_no_process_file_or_sdk_dependency(self):
        with patch.object(remote.subprocess,'Popen',side_effect=AssertionError('no new process')), \
             patch.object(kernel.os,'fork',create=True,side_effect=AssertionError('no fork')), \
             patch('builtins.open',side_effect=AssertionError('no file open')):
            f=p.failure_files('RESOURCE_EXHAUSTED',row(b'',b'ENOMEM',None),
                              execution_error=kernel.error_record(MemoryError('mock exhaustion'),'REPORT'))
            r=p.Receiver();r.feed(wire(f,{'status':'STOPPED'}));r.finish()
        self.assertEqual(evidence(f)['status'],'FAILED_DIAGNOSTIC')

    def test_diagnostic_preserves_whole_buffers_when_existing_file_cap_allows(self):
        raw=b'A'*1048576;err=b'E'*262144
        f=p.failure_files('SCOPE',row(raw,err,1));d=json.loads(f['native.log'])
        self.assertFalse(d['streams']['stdout']['fragment_truncated'])
        self.assertFalse(d['streams']['stderr']['fragment_truncated'])
        self.assertEqual(parts(d['streams']['stdout']),raw);self.assertEqual(parts(d['streams']['stderr']),err)


class Pipe:
    def __init__(self,fd):self.fd=fd;self.closed=False
    def fileno(self):return self.fd
    def close(self):self.closed=True


class Selector:
    def __init__(self,batches,fail=False):self.items={};self.batches=list(batches);self.fail=fail
    def __enter__(self):return self
    def __exit__(self,*args):pass
    def register(self,obj,event,data):self.items[obj.fd]=types.SimpleNamespace(fd=obj.fd,fileobj=obj,data=data)
    def unregister(self,obj):del self.items[obj.fd]
    def get_map(self):return self.items
    def select(self,timeout):
        if self.batches:return [(self.items[n],1) for n in self.batches.pop(0)]
        if self.fail:raise TimeoutError('MOCK_SELECT_TIMEOUT')
        return [(r,1) for r in self.items.values()]


class BoundedChildTests(unittest.TestCase):
    def invoke(self,out,err,code=7,timeout=False,cap=None):
        child=Mock(pid=712,stdin=Pipe(10),stdout=Pipe(11),stderr=Pipe(12))
        child.wait.return_value=code;child.poll.return_value=None if timeout else code
        reads={11:iter([out,b'']),12:iter([err,b''])}
        sel=Selector([[10],[12],[11]],timeout)
        if not timeout:sel.batches.extend([[11],[12]])
        with ExitStack() as s:
            s.enter_context(patch.object(remote.subprocess,'Popen',return_value=child))
            s.enter_context(patch.object(remote.selectors,'DefaultSelector',return_value=sel))
            s.enter_context(patch.object(remote.os,'set_blocking',create=True))
            s.enter_context(patch.object(remote.os,'read',side_effect=lambda fd,n:next(reads[fd])))
            s.enter_context(patch.object(remote.os,'write',side_effect=lambda fd,b:len(b)))
            s.enter_context(patch.object(remote,'identity',return_value={'pid':712,'start_ticks':123}))
            if cap is not None:s.enter_context(patch.object(remote,'WIRE_LIMIT',cap))
            result=remote.bounded_child(['MOCK_NO_EXEC'],b'payload',1)
        child.kill.assert_not_called();child.terminate.assert_not_called();child.send_signal.assert_not_called()
        return result

    def test_actual_bounded_child_complete(self):
        r=self.invoke(wire(),b'ERR',code=0)
        self.assertEqual(r['exit_code'],0);self.assertNotIn('capture_error',r)
        self.assertTrue(r['streams']['stderr']['eof_observed']);self.assertEqual(r['identity']['start_ticks'],123)

    def test_actual_bounded_child_timeout_keeps_bytes_unknown_exit(self):
        r=self.invoke(b'CL52K {',b'FIRST_CAUSE',timeout=True)
        self.assertEqual(r['stderr'],b'FIRST_CAUSE');self.assertIsNone(r['exit_code'])
        self.assertEqual(r['capture_error']['error_type'],'TimeoutError')
        self.assertFalse(r['streams']['stdout']['eof_observed'])
        print(json.dumps({'test':'ACTUAL_BOUNDED_CHILD_TIMEOUT','all_os_child_io':'mock',
                          'facts':p.child_facts(r),'stderr':r['stderr'].decode()}))

    def test_actual_bounded_child_capacity_hashes_entire_read(self):
        r=self.invoke(b'A'*100,b'FIRST',cap=32)
        self.assertEqual(len(r['stdout']),32);facts=r['streams']['stdout']
        self.assertEqual(facts['received_bytes'],100);self.assertEqual(facts['received_sha256'],hashlib.sha256(b'A'*100).hexdigest())
        self.assertTrue(facts['retention_truncated']);self.assertIsNone(facts['total_child_output_bytes'])

    def test_actual_bounded_child_malformed_observation_keeps_original(self):
        r=self.invoke(b'CL52K invalid\n',b'FIRST')
        self.assertIn('capture_error',r);self.assertEqual(r['stdout'],b'CL52K invalid\n')
        self.assertEqual(r['stderr'],b'FIRST')


class LocalArchiveTests(unittest.TestCase):
    def test_actual_namespace_finally_cleanup_failure_preserves_wait_without_extra_fork(self):
        captures=[]
        def emit(files,obs,seconds=5):
            receiver=p.Receiver();receiver.feed(wire(files,obs));receiver.finish()
            captures.append((files,obs))
        with tempfile.TemporaryDirectory(prefix='mock-private-namespace-') as tmp, ExitStack() as s:
            # Path/mount/fork/wait/resource are explicit kernel boundaries. No namespace.
            realpath=Path
            s.enter_context(patch.object(kernel,'Path',side_effect=lambda x:realpath(tmp)/str(x).lstrip('/')))
            s.enter_context(patch.dict(sys.modules,{'resource':types.SimpleNamespace(RLIMIT_FSIZE=1,RLIMIT_AS=2,setrlimit=Mock())}))
            for name,value in (('SIGALRM',14),('SIGCHLD',17),('SIGHUP',1)):
                s.enter_context(patch.object(kernel.signal,name,value,create=True))
            s.enter_context(patch.object(kernel.signal,'signal'));s.enter_context(patch.object(kernel.signal,'alarm',create=True))
            s.enter_context(patch.object(kernel.os,'getpid',return_value=1))
            s.enter_context(patch.object(kernel.os,'sched_getaffinity',return_value={3},create=True))
            s.enter_context(patch.object(kernel.os,'chdir'));s.enter_context(patch.dict(kernel.os.environ,{}))
            fork=s.enter_context(patch.object(kernel.os,'fork',return_value=123,create=True))
            s.enter_context(patch.object(kernel.os,'WNOHANG',1,create=True))
            s.enter_context(patch.object(kernel.os,'waitpid',return_value=(123,0)))
            s.enter_context(patch.object(kernel.os,'waitstatus_to_exitcode',return_value=0,create=True))
            s.enter_context(patch.object(kernel,'private_mounts',side_effect=lambda: (realpath(tmp)/'tmp').mkdir()))
            s.enter_context(patch.object(kernel,'close_inherited',return_value=[]))
            s.enter_context(patch.object(kernel,'landlock',return_value={'fixture':'mock'}))
            s.enter_context(patch.object(kernel,'identity',side_effect=lambda pid:{'pid':pid,'start_ticks':321}))
            reap=s.enter_context(patch.object(kernel,'reap_namespace',side_effect=OSError(11,'MOCK_CLEANUP_FAILURE')))
            stable=s.enter_context(patch.object(kernel,'stable_reports',side_effect=AssertionError('no unstable read')))
            s.enter_context(patch.object(kernel,'emit_reports',side_effect=emit))
            code=kernel.run_namespace({'sources':{},'science':{},'scope_observation':{}},'V5',3)
            self.assertEqual(fork.call_count,1);reap.assert_called_once();stable.assert_not_called()
        self.assertEqual(code,1);d=evidence(captures[0][0])
        self.assertEqual(d['context']['worker'].get('exit_code'),0,d['context']['worker'])
        self.assertFalse(d['context']['cleanup_complete_observed']);self.assertIsNone(d['context']['cleanup'])
        self.assertEqual(d['execution_error']['stage'],'NAMESPACE_REAP')
        print(json.dumps({'test':'ACTUAL_NAMESPACE_FINALLY_MOCK_KERNEL','return':code,'original_fork_count':1,'diagnostic':d}))

    def test_real_local_pipe_finish_error_retains_actual_exit_and_stderr(self):
        code="import sys;sys.stdin.buffer.read();sys.stderr.buffer.write(b'FIRST_CAUSE_LOCAL_PIPE\\n');sys.stderr.flush();sys.stdout.write('CL52K {');sys.stdout.flush();sys.exit(7)"
        with self.assertRaises(entry.TransportFailure) as caught:
            entry.transport([sys.executable,'-B','-I','-S','-c',code],b'',case='V1')
        state=caught.exception.state
        self.assertEqual(state['exit_code'],7);self.assertEqual(state['stderr'],b'FIRST_CAUSE_LOCAL_PIPE\n')
        self.assertEqual(state['protocol_error']['stage'],'LOCAL_PROTOCOL_FINISH')
        self.assertEqual(state['streams']['stderr']['received_sha256'],hashlib.sha256(state['stderr']).hexdigest())
        print(json.dumps({'test':'REAL_LOCAL_PIPE_FAILURE','SSH_Linux_SDK':False,
            'exit_code':state['exit_code'],'protocol_error':state['protocol_error'],
            'stdout':state['stdout'].decode(),'stderr':state['stderr'].decode(),'streams':state['streams']}))

    def test_actual_main_archives_failure_not_as_science(self):
        from tests_real import fixture
        child=row(b'partial',b'FIRST',7)
        child.update(error_record=kernel.error_record(ValueError('finish'),'LOCAL_TRANSPORT'),
                     protocol_error=kernel.error_record(ValueError('finish'),'LOCAL_PROTOCOL_FINISH'))
        def boundary(*args,**kwargs):raise entry.TransportFailure('mock failed transport',child)
        boundary.local_fixture_boundary=True
        with tempfile.TemporaryDirectory(prefix='local-evidence-archive-') as tmp:
            root=Path(tmp);ap=root/'approval.json';ap.write_text(json.dumps(fixture('validation'),ensure_ascii=True),encoding='ascii')
            output=root/'out'
            argv=['entry','--mode','validation','--approval',str(ap),'--transport',str(ROOT/'TRANSPORT_ASCII.json'),'--output',str(output)]
            with patch.object(sys,'argv',argv),patch.object(entry,'transport',boundary),patch.object(entry,'ssh_argv',return_value=['MOCK_NEVER_EXEC']):
                with self.assertRaises(entry.TransportFailure):entry.main()
            files={p.name:p.read_bytes() for p in (output/'V1').iterdir()}
            self.assertEqual(files['stderr.bin'],b'FIRST');self.assertEqual(json.loads(files['result.json'])['status'],'FAILED_DIAGNOSTIC')
            self.assertEqual(json.loads(files['TRANSPORT_FAILURE.json'])['exit_code'],7)
            print(json.dumps({'test':'ACTUAL_MAIN_FAILURE_ARCHIVE','transport':'mock; no SSH',
                'files':{n:{'bytes':len(v),'sha256':hashlib.sha256(v).hexdigest()} for n,v in files.items()}}))

    def test_final_observation_cap_checked_before_any_write(self):
        with patch.object(kernel.os,'write') as write,patch.object(kernel.os,'set_blocking',create=True) as blocking:
            with self.assertRaises(ValueError):kernel.emit_reports({}, {'stderr':'x'*(p.LINE_LIMIT+1)})
        write.assert_not_called();blocking.assert_not_called()

    def test_archive_diagnostic_exception_cannot_hide_saved_raw_first_cause(self):
        state=row(b'partial',b'PRIMARY_STDERR',7)
        state.update(protocol_error=kernel.error_record(ValueError('missing final'),'LOCAL_PROTOCOL_FINISH'))
        exc=entry.TransportFailure('original transport failure',state)
        with tempfile.TemporaryDirectory(prefix='raw-before-diagnostic-') as tmp:
            root=Path(tmp)
            def fail(*args,**kwargs):
                self.assertEqual((root/'stdout.bin').read_bytes(),b'partial')
                self.assertEqual((root/'stderr.bin').read_bytes(),b'PRIMARY_STDERR')
                self.assertEqual(json.loads((root/'TRANSPORT_FAILURE.json').read_text())['exit_code'],7)
                raise MemoryError('SYNTHETIC_DIAGNOSTIC_BUILD_FAILURE')
            with patch.object(entry,'failure_files',side_effect=fail):entry.archive_transport_failure(root,exc,'V5')
            saved=json.loads((root/'TRANSPORT_FAILURE.json').read_text())
            self.assertEqual(saved['error'],'original transport failure')
            self.assertEqual(saved['protocol_error']['stage'],'LOCAL_PROTOCOL_FINISH')
            self.assertEqual(saved['diagnostic_archive_error']['error_type'],'MemoryError')
            print(json.dumps({'test':'RAW_ARCHIVE_BEFORE_DIAGNOSTIC_FAILURE','mock_diagnostic_error':True,'record':saved}))

    def test_actual_sender_normal_report_wire_unchanged(self):
        files={'result.json':b'{"worker":{"exit_code":0}}','checks.json':b'complete'}
        obs={'stage':'mock complete'};written=[]
        sel=Mock();sel.__enter__=Mock(return_value=sel);sel.__exit__=Mock(return_value=False)
        sel.select.return_value=[(1,1)]
        def write(fd,raw):written.append(raw);return len(raw)
        with patch.object(kernel.os,'write',side_effect=write),patch.object(kernel.os,'set_blocking',create=True), \
             patch.object(kernel.selectors,'DefaultSelector',return_value=sel):
            kernel.emit_reports(files,obs)
        self.assertEqual(b''.join(written),wire(files,obs))
        r=p.Receiver();r.feed(b''.join(written));r.finish()
        self.assertEqual({n:v['bytes'] for n,v in r.files.items()},files)

    def test_stimuli_lifecycle_limits_science_unchanged(self):
        old=ROOT.parent/'real_candidate_v0_2'
        self.assertEqual((old/'cases.py').read_bytes(),(ROOT/'cases.py').read_bytes())
        def fn(path,name):
            return ast.dump(next(n for n in ast.parse(path.read_text(encoding='utf-8')).body
                                 if isinstance(n,ast.FunctionDef) and n.name==name),include_attributes=False)
        for name in ('landlock','private_mounts','close_inherited','identity','namespace_tasks','reap_namespace','stop_signal'):
            self.assertEqual(fn(old/'linux_kernel.py',name),fn(ROOT/'linux_kernel.py',name),name)
        for name in ('profile','scope_argv','check_limits','check_scope','check_terminal_scope','check_sigkill_evidence','approval'):
            self.assertEqual(fn(old/'contract.py',name),fn(ROOT/'contract.py',name),name)
        for f in (old/'comparison').iterdir():
            if f.is_file():self.assertEqual(f.read_bytes(),(ROOT/'comparison'/f.name).read_bytes(),f.name)


if __name__=='__main__':unittest.main(verbosity=2)

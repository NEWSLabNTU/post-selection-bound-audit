"""Local real pipe + pure fixture verification. No Linux probe, SSH or SDK."""
import ast
import copy
import errno
import json
from pathlib import Path
import subprocess
import sys
import tempfile
import time
import types
import unittest
from unittest.mock import patch

import cases
import contract
import protocol
import validation_entry

ROOT=Path(__file__).parent


class TransportTests(unittest.TestCase):
    def test_real_short_frame_arrives_before_eof(self):
        ready=protocol.encode({'kind':'observation','name':'namespace_ready','case':'V7_DISCONNECT',
                               'controlled_tasks':[{'pid':17}],'fixture':'LOCAL_PIPE_ONLY'})
        final=b''.join(map(protocol.encode,protocol.frames({}, {'fixture':'local-final'})))
        code=("import sys,time;sys.stdout.buffer.write("+repr(ready)+
              ");sys.stdout.buffer.flush();time.sleep(2);sys.stdout.buffer.write("+repr(final)+
              ");sys.stdout.buffer.flush()")
        state={};observations=[];feed=protocol.Receiver.feed
        def observing_feed(receiver,data):
            feed(receiver,data)
            if any(m.get('name')=='namespace_ready' for m in receiver.metadata) and not observations:
                observations.append({'received_ns':time.time_ns(),'child_poll':state['handle'].poll(),
                                     'bytes_at_ready':receiver.wire_bytes,'final_seen':receiver.final is not None})
        with patch.object(protocol.Receiver,'feed',observing_feed):
            result=validation_entry._transport([sys.executable,'-B','-I','-S','-c',code],b'',False,state)
        print(json.dumps({'test':'real_transport_short_frame','argv':[sys.executable,'-B','-I','-S','-c',code],
                          'ready_bytes':len(ready),'observations':observations,
                          'exit_code':result['exit_code'],'seconds':result['seconds'],
                          'stdout':result['stdout'].decode(),'stderr':result['stderr'].decode(),
                          'linux_ssh_sdk_executed':False}))
        self.assertEqual(result['exit_code'],0);self.assertEqual(len(observations),1)
        self.assertIsNone(observations[0]['child_poll']);self.assertFalse(observations[0]['final_seen'])
        self.assertEqual(observations[0]['bytes_at_ready'],len(ready));self.assertLess(len(ready),32768)
        for stream in (state['handle'].stdout,state['handle'].stderr):stream.close()


class TerminalTests(unittest.TestCase):
    def row(self,**changes):
        r={'exit_code':0,'stdout':'LoadState=not-found\nActiveState=inactive\nSubState=dead\nControlGroup=\n'}
        r.update(changes);return r
    def test_absent_success(self):contract.check_terminal_scope(self.row(),contract.UNITS['V7_DISCONNECT'])
    def test_failed_query_rejects_even_with_good_stdout(self):
        for code in (1,255,None,False):
            with self.assertRaises(RuntimeError):contract.check_terminal_scope(self.row(exit_code=code),contract.UNITS['V7_DISCONNECT'])
    def test_all_missing_fields_reject(self):
        lines=self.row()['stdout'].splitlines()
        for line in lines:
            with self.assertRaises(RuntimeError):contract.check_terminal_scope(self.row(stdout='\n'.join(x for x in lines if x!=line)),contract.UNITS['V7_DISCONNECT'])
    def test_wrong_terminal_values_reject(self):
        for a,b in [('inactive','active'),('dead','running'),('ControlGroup=','ControlGroup=/foreign'),('not-found','error')]:
            with self.assertRaises(RuntimeError):contract.check_terminal_scope(self.row(stdout=self.row()['stdout'].replace(a,b)),contract.UNITS['V7_DISCONNECT'])
    def test_loaded_inactive_exact_unit(self):
        unit=contract.UNITS['V7_DISCONNECT']
        row=self.row(stdout='LoadState=loaded\nActiveState=inactive\nSubState=dead\nControlGroup=/user/'+unit+'\n')
        contract.check_terminal_scope(row,unit)
        with self.assertRaises(RuntimeError):contract.check_terminal_scope(row,contract.UNITS['V1'])


class AbruptExitTests(unittest.TestCase):
    def markers(self):
        return [{'name':'namespace_ready','case':'V7_SUPERVISOR','pid1':{'pid':1,'start_ticks':17},
                 'observed_ns':1,'controlled_tasks':[{'pid':3,'ppid':1,'start_ticks':18}],
                 'checks':{'status':'CONTROLLED_ORPHAN_CREATED','orphan':{'pid':3,'ppid':1,'start_ticks':18}}},
                {'name':'before_abrupt_exit','case':'V7_SUPERVISOR','pid1':{'pid':1,'start_ticks':17},
                 'observed_ns':2,'exit_code':97,'operation':'os._exit'}]
    def call(self,code=97,markers=None,before='oom 0\noom_kill 0\n',after='oom 0\noom_kill 0\n',namespace_final=None):
        try:result=contract.check_abrupt_exit_evidence(code,self.markers() if markers is None else markers,before,after,namespace_final)
        except (RuntimeError,ValueError) as exc:
            print(json.dumps({'test':'ABRUPT_EXIT_PURE_PARSER','code':code,'markers':self.markers() if markers is None else markers,
                              'before':before,'after':after,'namespace_final':namespace_final,'rejected':str(exc),
                              'native_process_executed':False}))
            raise
        print(json.dumps({'test':'ABRUPT_EXIT_PURE_PARSER','code':code,'markers':self.markers() if markers is None else markers,
                          'before':before,'after':after,'namespace_final':namespace_final,'accepted':result,
                          'native_process_executed':False}))
        return result
    def test_exact_97_markers_and_no_oom(self):self.assertEqual(self.call()['expected_direct_popen_exit'],97)
    def test_exit1_timeout_shell137_and_other_signals_reject(self):
        for code in (0,1,124,137,-9,-15,None):
            with self.assertRaises(RuntimeError):self.call(code)
    def test_missing_duplicate_and_reordered_marker_reject(self):
        m=self.markers()
        for rows in ([],m[:1],m[1:],m+[m[1]],list(reversed(m))):
            with self.assertRaises(RuntimeError):self.call(markers=rows)
    def test_wrong_stimulus_identity_code_time_reject(self):
        for key,value in [('exit_code',0),('pid1',{'pid':1,'start_ticks':18}),
                          ('observed_ns',0),('case','V6'),('operation','other')]:
            m=self.markers();m[1][key]=value
            with self.assertRaises(RuntimeError):self.call(markers=m)
    def test_oom_or_unknown_counters_reject(self):
        for after in ('oom 1\noom_kill 1\n','oom 0\n','oom_kill x\n',''):
            with self.assertRaises((RuntimeError,ValueError)):self.call(after=after)
    def test_namespace_final_or_wrong_orphan_rejects(self):
        with self.assertRaises(RuntimeError):self.call(namespace_final={'kind':'final','observation':{'cleanup_empty':True}})
        m=self.markers();m[0]['controlled_tasks'][0]['start_ticks']=19
        with self.assertRaises(RuntimeError):self.call(markers=m)
    def test_local_receiver_rechecks_abrupt_exit_proof(self):
        def receive(code):
            obs={'status':'OBSERVED_NOT_FULL_ISOLATION_PROOF',
                 'scope_after':{'exit_code':0,'stdout':'LoadState=not-found\nActiveState=inactive\nSubState=dead\nControlGroup=\n'},
                 'scope_final':{'observation':{'namespace_exit':code,'markers':self.markers(),
                      'memory_events_before':'oom_kill 0\n','memory_events_after':'oom_kill 0\n','namespace_final':None}}}
            r=protocol.Receiver();r.feed(b''.join(map(protocol.encode,protocol.frames({},obs))));return r
        validation_entry.validate_result('V7_SUPERVISOR',receive(97))
        with self.assertRaises(RuntimeError):validation_entry.validate_result('V7_SUPERVISOR',receive(1))


class V2Tests(unittest.TestCase):
    def test_mkdir_in_real_operation_and_positive_path_result(self):
        with tempfile.TemporaryDirectory(prefix='cl52-local-v2-') as tmp:
            path=Path(tmp)/'fixture';cases.fixture(path)
            cases.operation(path,'mkdir')
            self.assertEqual(cases.path_result(path)['created_dir'],{'type':'directory'})
    def test_denial_requires_unchanged_paths(self):
        with patch.object(cases,'path_result',side_effect=[{'x':1},{'x':2}]),patch.object(cases,'operation',side_effect=OSError(errno.EACCES,'denied')):
            with self.assertRaises(RuntimeError):cases.denied_ops(Path('/synthetic'))
    def test_python_exec_actual_command_boundary_mocked(self):
        row=types.SimpleNamespace(returncode=0,stdout=b'{"first":[],"positive":[]}',stderr=b'')
        with patch.object(cases.subprocess,'run',return_value=row) as run,patch.object(cases,'path_result',return_value={}):
            result=cases.exec_python_ops(Path('/tmp/denied'),Path('/tmp/allowed'),True)
        argv=run.call_args.args[0];self.assertEqual(argv[:5],[sys.executable,'-B','-I','-S','-c'])
        self.assertEqual(argv[-3:],[str(Path('/tmp/denied')),str(Path('/tmp/allowed')),'restricted'])
        self.assertIn('exec_python_main()',argv[5]);self.assertEqual(result['exit_code'],0)
    def test_exec_failure_rejects(self):
        row=types.SimpleNamespace(returncode=1,stdout=b'',stderr=b'failure')
        with patch.object(cases.subprocess,'run',return_value=row),patch.object(cases,'path_result',return_value={}):
            with self.assertRaises(RuntimeError):cases.exec_python_ops(Path('/tmp/d'),Path('/tmp/a'),True)
    def test_shell_permission_rejection_actual_boundary_mocked(self):
        row=types.SimpleNamespace(returncode=2,stdout=b'',stderr=b'/bin/sh: cannot create: Permission denied\n')
        with patch.object(cases.subprocess,'run',return_value=row) as run,patch.object(cases,'path_result',return_value={'same':True}):
            result=cases.shell_write(Path('/tmp/denied'),True)
        self.assertEqual(run.call_args.args[0][:2],['/bin/sh','-c']);self.assertEqual(result['exit_code'],2)
    def test_shell_ordinary_error_or_change_rejects(self):
        for code,err,states in [(2,b'No such file or directory',[{},{}]),(0,b'', [{},{}]),
                                (2,b'Permission denied',[{}, {'created':True}])]:
            with patch.object(cases.subprocess,'run',return_value=types.SimpleNamespace(returncode=code,stdout=b'',stderr=err)),patch.object(cases,'path_result',side_effect=states):
                with self.assertRaises(RuntimeError):cases.shell_write(Path('/tmp/d'),True)
    def test_source_marker_immediately_precedes_abrupt_exit(self):
        tree=ast.parse((ROOT/'linux_kernel.py').read_text())
        abrupt=[n for n in ast.walk(tree) if isinstance(n,ast.Call) and isinstance(n.func,ast.Attribute)
                and n.func.attr=='_exit' and isinstance(n.args[0],ast.Constant) and n.args[0].value==97]
        self.assertEqual(len(abrupt),1)
        source=(ROOT/'linux_kernel.py').read_text()
        self.assertLess(source.index("'before_abrupt_exit'"),source.index('os._exit(97)'))
        block=next(n for n in ast.walk(tree) if isinstance(n,ast.If) and isinstance(n.test,ast.Compare)
                   and ast.dump(n.test)==ast.dump(ast.parse("case == 'V7_SUPERVISOR'",mode='eval').body))
        self.assertEqual(block.body[-2].value.func.id,'emit_observation')
        self.assertIs(block.body[-1].value,abrupt[0])


if __name__=='__main__':unittest.main(verbosity=2)

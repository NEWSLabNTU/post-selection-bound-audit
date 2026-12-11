"""Standard-library-only; NO actual Linux/namespace/SDK/stress actions."""
import ast
import base64
import contextlib
import errno
import hashlib
import io
import json
from pathlib import Path
import sys
import types
import tempfile
import shutil
import unittest
from unittest.mock import Mock, patch

import contract
import protocol
import linux_kernel
import cases
import prepare_stdin
import remote
import validation_entry
import real_comparison_entry
from comparison.single_directory import starting_frame

ROOT=Path(__file__).parent


class ProtocolTests(unittest.TestCase):
    def wire(self,files):return b''.join(protocol.encode(x) for x in protocol.frames(files,{'unknown':'retained'}))
    def test_fragmented_actual_lengths(self):
        wire=self.wire({'result.json':b'abc','events.jsonl':b'x'*100000});r=protocol.Receiver()
        for i in range(0,len(wire),137):r.feed(wire[i:i+137])
        f=r.finish();self.assertEqual(f['events.jsonl']['size'],100000)
        self.assertEqual(r.final['observation']['unknown'],'retained')
    def test_v8_three_exact_payloads(self):
        files={n:bytes([len(n)])*size for n,size in {'checks.json':1024,'events.jsonl':1048576,'native.log':8283750}.items()}
        r=protocol.Receiver();r.feed(self.wire(files));r.finish()
        self.assertEqual({n:v['bytes'] for n,v in r.files.items()},files)
    def test_traversal_rejected(self):
        with self.assertRaises(ValueError):protocol.Receiver().feed(protocol.encode({'kind':'begin','name':'../result.json'}))
    def test_duplicate_rejected(self):
        rows=list(protocol.frames({'result.json':b'a'},{}))[:-1]
        rows.append({'kind':'begin','name':'result.json'})
        with self.assertRaises(ValueError):protocol.Receiver().feed(b''.join(map(protocol.encode,rows)))
    def test_unknown_file_rejected(self):
        with self.assertRaises(ValueError):list(protocol.frames({'secret':b''},{}))
    def test_missing_final_rejected(self):
        r=protocol.Receiver();r.feed(protocol.encode({'kind':'begin','name':'result.json'}))
        with self.assertRaises(ValueError):r.finish()
    def test_wrong_end_sha_rejected(self):
        rows=list(protocol.frames({'result.json':b'a'},{}));rows[-2]['sha256']='0'*64
        with self.assertRaises(ValueError):protocol.Receiver().feed(b''.join(map(protocol.encode,rows)))
    def test_wrong_end_size_rejected(self):
        rows=list(protocol.frames({'result.json':b'a'},{}));rows[-2]['bytes']=999
        with self.assertRaises(ValueError):protocol.Receiver().feed(b''.join(map(protocol.encode,rows)))
    def test_actual_bytes_not_declared_cap(self):
        r=protocol.Receiver();r.feed(protocol.encode({'kind':'begin','name':'result.json','bytes':1}))
        with patch.object(protocol,'FILE_LIMIT',8),self.assertRaises(ValueError):
            r.feed(protocol.encode({'kind':'data','base64':base64.b64encode(b'x'*9).decode()}))
    def test_actual_aggregate_cap(self):
        with patch.object(protocol,'TOTAL_LIMIT',3),self.assertRaises(ValueError):
            protocol.Receiver().feed(self.wire({'result.json':b'abcd'}))
    def test_final_inventory_mismatch(self):
        rows=list(protocol.frames({'result.json':b'a'},{}));rows[-1]['total_bytes']=0
        with self.assertRaises(ValueError):protocol.Receiver().feed(b''.join(map(protocol.encode,rows)))
    def test_trailing_bytes_rejected(self):
        with self.assertRaises(ValueError):protocol.Receiver().feed(self.wire({})+protocol.encode({'kind':'observation'}))
    def test_observation_not_final(self):
        r=protocol.Receiver();r.feed(protocol.encode({'kind':'observation','new_field':17}))
        self.assertEqual(r.metadata[0]['new_field'],17)
        with self.assertRaises(ValueError):r.finish()
    def test_large_unterminated_line(self):
        with self.assertRaises(ValueError):protocol.Receiver().feed(b'x'*(protocol.LINE_LIMIT+1))
    def test_unknown_kind_rejected_retained(self):
        r=protocol.Receiver()
        with self.assertRaises(ValueError):r.feed(protocol.encode({'kind':'future','new':1}))
        self.assertEqual(r.metadata[0]['new'],1)


class ContractTests(unittest.TestCase):
    def test_cpu_min_actual(self):self.assertEqual(contract.choose_cpu([13,8,19]),8)
    def test_invalid_affinity(self):
        for value in ([],[False],[-1],['0']):
            with self.assertRaises(ValueError):contract.choose_cpu(value)
    def test_wrong_affinity(self):
        for actual in ([0,1],[],[1]):
            with self.assertRaises(ValueError):contract.check_affinity(actual,0)
    def test_scope_values_no_quota(self):
        argv=contract.scope_argv('V1','/bound/python','BODY',7)
        for value in ('MemoryMax=8589934592','MemorySwapMax=0','TasksMax=64','RuntimeMaxSec=45s','TimeoutStopSec=5s'):
            self.assertIn(value,argv)
        self.assertNotIn('CPUQuota=100%',argv);self.assertEqual(argv[-1],'7')
    def test_v4_512m(self):self.assertIn('MemoryMax=536870912',contract.scope_argv('V4','python','B',2))
    def test_nine_unique_fixed_scopes(self):
        self.assertEqual(len(contract.CASES),9)
        self.assertEqual(len({contract.UNITS[c] for c in contract.CASES}),9)
        self.assertNotIn(contract.UNITS['REAL'],[contract.UNITS[c] for c in contract.CASES])
        self.assertEqual(len(set(contract.UNITS.values())),10)
        self.assertTrue(all(contract.UNIT_RE.fullmatch(n) for n in contract.UNITS.values()))
    def test_limits_reject_all_three(self):
        values={'memory.max':'8589934592','memory.swap.max':'0','pids.max':'64'}
        contract.check_limits(values,'V1')
        for key in values:
            bad=dict(values);bad[key]='max'
            with self.assertRaises(ValueError):contract.check_limits(bad,'V1')
    def test_scope_exact_properties(self):
        unit=contract.UNITS['V1'];cg='/user/test/'+unit
        props={'ControlGroup':cg,'RuntimeMaxUSec':'45s','TimeoutStopUSec':'5s','KillMode':'control-group','SendSIGKILL':'yes'}
        contract.check_scope(unit,cg,props)
        for key in props:
            bad=dict(props);bad[key]='different'
            with self.assertRaises(ValueError):contract.check_scope(unit,cg,bad)
    def test_pending_refuses_before_execution(self):
        with self.assertRaises(PermissionError):contract.approval({'approved':False},'a','validation_v1_v8')
    def test_scope_or_hash_approval_mismatch(self):
        a={'approved':True,'server_execution_approved':True,'entry':'validation_v1_v8','manifest_sha256':'a','cases':list(contract.CASES)}
        contract.approval(a,'a','validation_v1_v8')
        with self.assertRaises(PermissionError):contract.approval(a,'b','validation_v1_v8')
        with self.assertRaises(PermissionError):contract.approval(a,'a','real_comparison')
    def test_duplicate_properties(self):
        with self.assertRaises(ValueError):contract.properties('A=1\nA=2')


class SyscallMockTests(unittest.TestCase):
    def api(self,abi=4):
        api=Mock();api.syscall=Mock(side_effect=[abi,40,0,0,0,0]);api.prctl.return_value=0
        return api
    def test_landlock_actual_function_calls(self):
        api=self.api()
        with patch.object(linux_kernel.os,'uname',create=True,return_value=types.SimpleNamespace(machine='x86_64')), \
             patch.object(linux_kernel.os,'O_PATH',0x200000,create=True), \
             patch.object(linux_kernel.os,'O_CLOEXEC',0x80000,create=True), \
             patch.object(linux_kernel.os,'O_NOFOLLOW',0x20000,create=True), \
             patch.object(linux_kernel.os,'open',side_effect=[41,42,43]) as opened, \
             patch.object(linux_kernel.os,'fstat',return_value=types.SimpleNamespace(st_mode=0o020666,st_rdev=259,st_dev=7,st_ino=8)), \
             patch.object(linux_kernel.os,'major',return_value=1,create=True), \
             patch.object(linux_kernel.os,'minor',return_value=3,create=True), \
             patch.object(linux_kernel.os,'close') as closed:
            out=linux_kernel.landlock(['/tmp','/dev/shm'],api)
        self.assertEqual([c.args[0] for c in api.syscall.call_args_list],[444,444,445,445,445,446])
        api.prctl.assert_called_once_with(38,1,0,0,0)
        self.assertEqual([c.args[0] for c in opened.call_args_list],['/tmp','/dev/shm','/dev/null'])
        self.assertEqual([c.args[0] for c in closed.call_args_list],[41,42,43,40])
        self.assertTrue(out['handled_access_fs'] & (1<<13));self.assertTrue(out['handled_access_fs'] & (1<<14))
    def test_landlock_old_abi_stops_before_create(self):
        api=self.api(2)
        with patch.object(linux_kernel.os,'uname',create=True,return_value=types.SimpleNamespace(machine='x86_64')):
            with self.assertRaises(RuntimeError):linux_kernel.landlock(['/tmp'],api)
        self.assertEqual(api.syscall.call_count,1)
    def test_mount_actual_function_fixed_targets(self):
        api=Mock();api.mount.return_value=0;calls=linux_kernel.private_mounts(api)
        self.assertEqual(api.mount.call_count,3)
        self.assertEqual([x[1] for x in calls],[b'/',b'/tmp',b'/dev/shm'])
        self.assertIn(b'size=268435456',calls[1][4]);self.assertIn(b'size=16777216',calls[2][4])
    def test_mount_failure_stops(self):
        api=Mock();api.mount.side_effect=[0,-1]
        with self.assertRaises(OSError):linux_kernel.private_mounts(api)
        self.assertEqual(api.mount.call_count,2)
    def test_native_denials_errno_not_substituted(self):
        with patch.object(cases,'path_result',return_value={'fixture':'unchanged'}), patch.object(cases,'operation',side_effect=OSError(errno.EACCES,'denied')) as op:
            out=cases.denied_ops(Path('/synthetic'))
        self.assertEqual(op.call_count,6);self.assertTrue(all(r['errno']==errno.EACCES for r in out))
        for wrong in (errno.ENOENT,errno.EXDEV,errno.EPERM):
            with patch.object(cases,'path_result',return_value={}),patch.object(cases,'operation',side_effect=OSError(wrong,'not evidence')),self.assertRaises(RuntimeError):
                cases.denied_ops(Path('/synthetic'))
    def test_native_denial_no_error_fails(self):
        with patch.object(cases,'path_result',return_value={}),patch.object(cases,'operation',return_value=None),self.assertRaises(RuntimeError):cases.denied_ops(Path('/synthetic'))


class WiringTests(unittest.TestCase):
    def test_all_sources_compile_no_execute(self):
        for p in ROOT.rglob('*.py'):compile(p.read_text(encoding='utf-8'),str(p),'exec')
    def test_generated_body_modules_and_sha(self):
        bound=prepare_stdin.bundle(ROOT)
        self.assertEqual(set(bound['sources']),set(remote.SOURCE_NAMES))
        for name,source in bound['sources'].items():
            self.assertEqual(hashlib.sha256(source.encode()).hexdigest(),bound['sha256'][name]);compile(source,name,'exec')
        compile(remote.BOOTSTRAP,'bootstrap','exec')
    def test_pending_payload_raise_before_loader(self):
        source=prepare_stdin.payload(ROOT,'V1').decode();tree=ast.parse(source)
        self.assertIsInstance(tree.body[1],ast.Raise)
        self.assertNotIn('CPUQuota',source.split('B=',1)[0])
    def test_scalar_zero_exact(self):self.assertEqual(starting_frame({'starting_frame':0},1),0)
    def test_scalar_positive_no_reinterpretation(self):self.assertEqual(starting_frame({'starting_frame':4},1),4)
    def test_scalar_reject_types(self):
        for value in ([0],[0,1],False,'0',0.,-1,None):
            with self.assertRaises(ValueError):starting_frame({'starting_frame':value},1)
    def test_multiple_directories_reject(self):
        for count in (0,2,True):
            with self.assertRaises(ValueError):starting_frame({'starting_frame':0},count)
    def test_actual_sceneview_consumes_helper(self):
        tree=ast.parse((ROOT/'comparison/native_memory.py').read_text())
        calls=[n for n in ast.walk(tree) if isinstance(n,ast.Call) and isinstance(n.func,ast.Name) and n.func.id=='starting_frame']
        self.assertEqual(len(calls),1);self.assertEqual(calls[0].keywords[0].value.value,1)
    def test_frozen_core_and_inputs_unchanged(self):
        hashes={'exact_inputs.py':'a57ce01327af32ee964603c24024d223e7011a94a56a8b31ed050cb79a6fa63e',
          'pairs.json':'4257fc06a7eeabd2d42f75abd4c1227bd5b07c2d4dcbcbeac1d24a4364362d31',
          'autobot_read_config.json':'c99862092c8ae3445968f6cdca3250eae4d524dc0efa6140584fb543fbdb4103',
          'wayformer_read_config.json':'48b71851d765b871d8501a55a8fd345ae85f3013861add3c2dd0fda6e75d1a97'}
        for name,want in hashes.items():self.assertEqual(hashlib.sha256((ROOT/'comparison'/name).read_bytes()).hexdigest(),want)
    def test_frozen_identity_counts_without_scene_access(self):
        pairs=json.loads((ROOT/'comparison/pairs.json').read_text())
        self.assertEqual(len(pairs),151);self.assertEqual(sum(len(p['targets']) for p in pairs),1463)
        self.assertTrue(all(len(set(p['targets']))==len(p['targets']) for p in pairs))
    def test_comparison_entry_uses_same_explicit_main_without_sdk(self):
        self.assertIs(real_comparison_entry.main,validation_entry.main)
        self.assertNotIn('torch',sys.modules);self.assertNotIn('numpy',sys.modules);self.assertNotIn('h5py',sys.modules)
    def test_no_validation_calls_comparison(self):
        text=(ROOT/'validation_entry.py').read_text()
        self.assertNotIn('capture_dataset_boundary(',text);self.assertNotIn('real_comparison_entry.main',text)
    def test_pid1_cleanup_precedes_reports(self):
        tree=ast.parse((ROOT/'linux_kernel.py').read_text())
        fn=next(n for n in tree.body if isinstance(n,ast.FunctionDef) and n.name=='run_namespace')
        calls={}
        for n in ast.walk(fn):
            if not isinstance(n,ast.Call) or not isinstance(n.func,ast.Name):continue
            target=n.args[1].id if n.func.id=='stage_call' and isinstance(n.args[1],ast.Name) else n.func.id
            if target in ('reap_namespace','stable_reports','emit_reports'):
                self.assertNotIn(target,calls);calls[target]=n.lineno
        self.assertEqual(set(calls),{'reap_namespace','stable_reports','emit_reports'})
        self.assertLess(calls['reap_namespace'],calls['stable_reports'])
        self.assertLess(calls['stable_reports'],calls['emit_reports'])
    def test_no_linux_calls_during_tests(self):
        self.assertEqual(sys.platform,'win32')
        self.assertNotIn('native_memory',sys.modules)


class EntryMockTests(unittest.TestCase):
    def receiver(self,case,stop=False):
        result={'worker':{'exit_code':0},'cleanup':{'after':[]}}
        files={'result.json':json.dumps(result).encode(),
               'checks.json':json.dumps({'status':'OBSERVED'}).encode()}
        if case=='V8':
            files.update({n:bytes([len(n)])*size for n,size in {'checks.json':1024,'events.jsonl':1048576,'native.log':8283750}.items()})
        observation={'status':'STOPPED' if stop else 'OBSERVED_NOT_FULL_ISOLATION_PROOF',
            'scope_after':{'exit_code':0,'stdout':'LoadState=not-found\nActiveState=inactive\nSubState=dead\nControlGroup=\n'},
            'scope_final':{'observation':{'namespace_exit':97,'namespace_final':None}}}
        if case=='V7_SUPERVISOR':
            observation['scope_final']['observation'].update(markers=[
                {'name':'namespace_ready','case':case,'pid1':{'pid':1,'start_ticks':10},'observed_ns':1,
                 'controlled_tasks':[{'pid':3,'ppid':1,'start_ticks':11}],
                 'checks':{'status':'CONTROLLED_ORPHAN_CREATED','orphan':{'pid':3,'ppid':1,'start_ticks':11}}},
                {'name':'before_abrupt_exit','case':case,'pid1':{'pid':1,'start_ticks':10},'observed_ns':2,
                 'exit_code':97,'operation':'os._exit'}],
                memory_events_before='oom 0\noom_kill 0\n',memory_events_after='oom 0\noom_kill 0\n')
        r=protocol.Receiver()
        for row in protocol.frames(files,observation):r.feed(protocol.encode(row))
        return r
    def run_main(self,stop=False):
        calls=[]
        with tempfile.TemporaryDirectory(prefix='cl52-local-mock-') as tmp:
            root=Path(tmp)
            for name in prepare_stdin.SOURCES:shutil.copyfile(ROOT/name,root/name)
            shutil.copytree(ROOT/'comparison',root/'comparison')
            listing={'files':{name:hashlib.sha256((root/name).read_bytes()).hexdigest() for name in prepare_stdin.SOURCES}}
            (root/'FILES.json').write_text(json.dumps(listing));digest=hashlib.sha256((root/'FILES.json').read_bytes()).hexdigest()
            approved={'approved':True,'server_execution_approved':True,'entry':'validation_v1_v8',
                      'cases':list(contract.CASES),'manifest_sha256':digest,'fixture_scope':'LOCAL_SYNTHETIC_NO_SERVER_AUTHORITY',
                      'comparison_plan_sha256':hashlib.sha256((root/'comparison/COMPARISON_PLAN.json').read_bytes()).hexdigest()}
            (root/'approval.json').write_text(json.dumps(approved));(root/'transport.json').write_text('{}')
            def transport(argv,data,disconnect=False,case='V1'):
                case=contract.CASES[len(calls)];calls.append({'case':case,'argv':argv,'stdin_sha256':hashlib.sha256(data).hexdigest(),'disconnect':disconnect})
                compile(data,'bound-payload','exec')
                self.assertIn(('remote_case(B,'+repr(case)+')').encode(),data)
                r=self.receiver(case,stop)
                return {'exit_code':255 if disconnect else 0,'stdout':b'fixture-raw','stderr':b'',
                        'receiver':r,'disconnect':{'local_ssh_pid':700} if disconnect else None,'seconds':.1,'local_ssh_pid':700}
            query=types.SimpleNamespace(returncode=0,stdout=b'LoadState=not-found\nActiveState=inactive\nSubState=dead\nControlGroup=\n',stderr=b'')
            transport.local_fixture_boundary=True
            argv=['entry','--mode','validation','--approval',str(root/'approval.json'),'--transport',str(root/'transport.json'),'--output',str(root/'out')]
            with patch.object(validation_entry,'__file__',str(root/'validation_entry.py')),patch.object(sys,'argv',argv), \
                 patch.object(validation_entry,'ssh_argv',side_effect=lambda c,cmd:['MOCK_SSH',cmd]), \
                 patch.object(validation_entry,'transport',transport), \
                 patch.object(validation_entry.subprocess,'run',return_value=query),patch.object(validation_entry.time,'sleep'):
                if stop:
                    with self.assertRaises(RuntimeError):validation_entry.main()
                else:validation_entry.main()
            print(json.dumps({'test':'actual_validation_entry_with_transport_stub','stop_case':stop,
                              'calls':calls,'real_linux_or_ssh':False}))
        return calls
    def test_actual_entry_nine_once_no_comparison(self):
        calls=self.run_main();self.assertEqual([r['case'] for r in calls],list(contract.CASES))
        self.assertEqual(sum(r['disconnect'] for r in calls),1)
    def test_actual_entry_first_rejection_stops(self):
        calls=self.run_main(True);self.assertEqual(len(calls),1)
    def test_transport_error_retains_partial_and_unknown_exit(self):
        def fail(argv,data,disconnect,state,case):
            state.update(stdout=bytearray(b'partial'),stderr=bytearray(b'err'));raise TimeoutError('fixture')
        with patch.object(validation_entry,'_transport',side_effect=fail):
            with self.assertRaises(validation_entry.TransportFailure) as context:
                validation_entry.transport(['NEVER_RUN'],b'')
        self.assertEqual(context.exception.state['stdout'],b'partial')
        self.assertTrue(context.exception.state['exit_code_unknown'])


if __name__=='__main__':unittest.main(verbosity=2)

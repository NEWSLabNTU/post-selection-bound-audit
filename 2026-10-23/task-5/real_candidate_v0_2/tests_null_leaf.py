"""Standard-library fixtures only. Linux syscalls and SDK are never executed."""
import ast
import contextlib
import ctypes
import errno
import io
import json
from pathlib import Path
import stat
import sys
import tempfile
import types
import unittest
from unittest.mock import Mock, patch

import cases
import contract
import linux_kernel as kernel
import protocol
from comparison import compare_worker

ROOT = Path(__file__).parent


class LeafTests(unittest.TestCase):
    def invoke(self, paths=('/tmp','/dev/shm'), mode=stat.S_IFCHR|0o666,
               major=1, minor=3, fail=None):
        calls=[]; rules=[]; opened=[]; closed=[]; states=[]
        def syscall(number,*args):
            calls.append(number)
            if number==444: return 4 if args[-1]==1 else 40
            if number==445:
                rule=ctypes.cast(args[2],ctypes.POINTER(kernel.PathRule)).contents
                rules.append({'fd':rule.parent_fd,'access':rule.allowed_access})
                if fail=='add' and rule.parent_fd==49:return -1
            return 0
        def opening(path, flags):
            opened.append({'path':path,'flags':flags})
            if path=='/dev/null' and fail=='open':raise OSError(errno.EACCES,'fixture open','/dev/null')
            return 49 if path=='/dev/null' else 41+len(opened)
        def fstat(fd):
            states.append(fd)
            if fail=='fstat':raise OSError(errno.EIO,'fixture fstat')
            return types.SimpleNamespace(st_mode=mode,st_rdev=259,st_dev=7,st_ino=901)
        api=Mock();api.syscall=Mock(side_effect=syscall);api.prctl.return_value=0
        with contextlib.ExitStack() as stack:
            for name,value in [('O_PATH',0x200000),('O_CLOEXEC',0x80000),('O_NOFOLLOW',0x20000)]:
                stack.enter_context(patch.object(kernel.os,name,value,create=True))
            stack.enter_context(patch.object(kernel.os,'uname',create=True,return_value=types.SimpleNamespace(machine='x86_64')))
            stack.enter_context(patch.object(kernel.os,'open',side_effect=opening))
            stack.enter_context(patch.object(kernel.os,'fstat',side_effect=fstat))
            stack.enter_context(patch.object(kernel.os,'close',side_effect=closed.append))
            stack.enter_context(patch.object(kernel.os,'major',return_value=major,create=True))
            stack.enter_context(patch.object(kernel.os,'minor',return_value=minor,create=True))
            error=None; result=None
            try: result=kernel.landlock(list(paths),api)
            except BaseException as exc:error=exc
        row={'paths':paths,'opened':opened,'fstat_fds':states,'rules':rules,'closed':closed,
             'syscalls':calls,'result':result,'error':None if error is None else kernel.error_record(error,'FIXTURE'),
             'linux_syscalls':'MOCK_ONLY','same_fd_checked_and_granted':states==[49]}
        print(json.dumps({'test':'ACTUAL_LANDLOCK_FUNCTION_SYNTHETIC_SYSCALLS',**row},ensure_ascii=True))
        return row,error

    def test_same_fd_identity_and_leaf_only_write_file(self):
        r,e=self.invoke();self.assertIsNone(e)
        self.assertEqual(r['opened'][-1],{'path':'/dev/null','flags':0x2a0000})
        self.assertEqual(r['fstat_fds'],[49]);self.assertEqual(r['rules'][-1],{'fd':49,'access':2})
        self.assertEqual([x['access'] for x in r['rules'][:-1]],[kernel.WRITE_MASK]*2)
        self.assertEqual(r['closed'][-2:],[49,40])
        self.assertEqual(r['result']['null_leaf']['st_ino'],901)
        self.assertEqual(r['syscalls'][-1],446)

    def test_outer_and_inner_each_use_same_fixed_leaf(self):
        for paths in (('/tmp','/dev/shm'),('/tmp/fixture-v2/allowed','/tmp/reports')):
            r,e=self.invoke(paths);self.assertIsNone(e)
            self.assertEqual([x['path'] for x in r['opened']],list(paths)+['/dev/null'])
            self.assertEqual(r['rules'][-1]['access'],kernel.WRITE_FILE)
            self.assertNotIn('/dev',r['result']['allowed_paths'])

    def test_symlink_rejected_before_leaf_grant_or_restrict(self):
        r,e=self.invoke(mode=stat.S_IFLNK|0o777);self.assertIsInstance(e,RuntimeError)
        self.assertNotIn(446,r['syscalls']);self.assertEqual(len(r['rules']),2)

    def test_regular_file_rejected(self):
        r,e=self.invoke(mode=stat.S_IFREG|0o666);self.assertIsInstance(e,RuntimeError)
        self.assertNotIn(446,r['syscalls'])

    def test_wrong_device_rejected(self):
        for major,minor in ((0,3),(1,5),(2,3)):
            r,e=self.invoke(major=major,minor=minor);self.assertIsInstance(e,RuntimeError)
            self.assertNotIn(446,r['syscalls'])

    def test_open_fstat_and_add_fail_closed(self):
        for operation in ('open','fstat','add'):
            r,e=self.invoke(fail=operation);self.assertIsInstance(e,OSError)
            self.assertNotIn(446,r['syscalls']);self.assertEqual(r['closed'][-1],40)
            if operation!='open':self.assertIn(49,r['closed'])

    def test_devnull_actual_v2_call_remains_at_mock_boundary(self):
        row=types.SimpleNamespace(returncode=0,stdout=b'{"first":[],"positive":[]}',stderr=b'')
        with patch.object(cases.subprocess,'run',return_value=row) as run,patch.object(cases,'path_result',return_value={}):
            cases.exec_python_ops(Path('/fixture/d'),Path('/fixture/a'),False)
            self.assertEqual(run.call_args.kwargs['stdin'],cases.subprocess.DEVNULL)
            print(json.dumps({'test':'DEVNULL_PYTHON_CALL_BOUNDARY','argv':run.call_args.args[0],
                  'stdin':run.call_args.kwargs['stdin'],'native_linux':False}))
        with patch.object(cases.subprocess,'run',return_value=row) as run,patch.object(cases,'path_result',return_value={}),patch.object(Path,'read_bytes',return_value=b'allowed'):
            cases.shell_write(Path('/fixture/a'),False)
            self.assertEqual(run.call_args.kwargs['stdin'],cases.subprocess.DEVNULL)
            self.assertEqual(run.call_args.args[0][:2],['/bin/sh','-c'])


class DiagnosticsTests(unittest.TestCase):
    def test_errno_filename_stage_and_stack_no_locals(self):
        private_value='LOCAL_SECRET_MUST_NOT_APPEAR'
        def fail():raise OSError(errno.EACCES,'synthetic','/dev/null')
        try:kernel.stage_call('V2_EXEC_CONTROL',fail)
        except OSError as exc:r=kernel.error_record(exc,'WORKER')
        self.assertEqual(r['stage'],'V2_EXEC_CONTROL');self.assertEqual(r['errno'],errno.EACCES)
        self.assertEqual(r['filename'],'/dev/null');self.assertEqual(r['error_type'],'PermissionError')
        self.assertIn('fail',r['traceback']);self.assertNotIn(private_value,json.dumps(r))
        self.assertFalse(r['locals_captured']);self.assertEqual(r['status'],'ERROR')
        print(json.dumps({'test':'ACTUAL_BOUNDED_ERROR_RECORD','record':r}))

    def test_diagnostic_overflow_explicit_failure_and_report_limit(self):
        try:raise RuntimeError('x'*100000)
        except RuntimeError as exc:r=kernel.error_record(exc,'LIMIT')
        self.assertTrue(r['diagnostic_truncated']);self.assertLessEqual(len(r['error'].encode()),4096)
        self.assertEqual(r['status'],'ERROR')
        with tempfile.TemporaryDirectory() as t:
            with patch.object(kernel,'FILE_LIMIT',40),self.assertRaises(RuntimeError):
                kernel.write_json(Path(t)/'checks.json',r)
            self.assertFalse((Path(t)/'checks.json').exists())

    def test_exec_program_error_is_bounded_and_nonzero(self):
        err=io.StringIO()
        with patch.object(sys,'argv',['exec','/fixture/d','/fixture/a','restricted']), \
             patch.object(cases,'denied_ops',side_effect=OSError(errno.EACCES,'synthetic','/fixture/d')), \
             contextlib.redirect_stderr(err),self.assertRaises(SystemExit) as cm:
            cases.exec_python_main()
        self.assertEqual(cm.exception.code,1);r=json.loads(err.getvalue())
        self.assertEqual(r['stage'],'V2_EXEC_FIRST');self.assertIn('exec_python_main',r['traceback'])
        print(json.dumps({'test':'EXEC_PROGRAM_ERROR','exit':cm.exception.code,'stderr':r}))

    def test_science_import_failure_actual_run_reports_stack(self):
        resource=types.SimpleNamespace(RUSAGE_SELF=0,getrusage=lambda _:types.SimpleNamespace(ru_maxrss=1))
        def failing(pkg,events):
            events.emit('stage',name='SCIENCE_IMPORT_BEGIN')
            raise ImportError('SYNTHETIC_DEPENDENCY_IMPORT')
        with tempfile.TemporaryDirectory() as t,patch.dict(sys.modules,{'resource':resource}), \
             patch.object(compare_worker,'load_dependencies',side_effect=failing):
            r=compare_worker.run(Path(t),Path(t),{})
        self.assertEqual(r['status'],'STOPPED');self.assertEqual(r['stage'],'SCIENCE_IMPORT_BEGIN')
        self.assertIn('failing',r['traceback']);self.assertEqual(r['target_pairs'],{'autobot':0,'wayformer':0})
        print(json.dumps({'test':'ACTUAL_SCIENCE_LOOP_IMPORT_FAILURE','sdk':'MOCK','record':r}))

    def test_v3_to_v8_and_cleanup_functions_unchanged(self):
        old=ROOT.parent/'real_candidate_v0_1'
        groups={'cases.py':('fill','v3','v4','v5','orphan','v8','run_case'),
                'linux_kernel.py':('private_mounts','close_inherited','identity','namespace_tasks','reap_namespace','stable_reports','emit_reports'),
                'contract.py':('profile','check_limits','check_scope','check_terminal_scope','check_sigkill_evidence','scope_argv')}
        for file,names in groups.items():
            def functions(path):
                return {n.name:ast.dump(n,include_attributes=False) for n in ast.parse(path.read_text(encoding='utf-8')).body if isinstance(n,ast.FunctionDef)}
            before,after=functions(old/file),functions(ROOT/file)
            for name in names:self.assertEqual(before[name],after[name],file+':'+name)
        for name in ('exact_inputs.py','pairs.json','autobot_read_config.json','wayformer_read_config.json',
                     'autobot_model_config.json','wayformer_model_config.json','COMPARISON_PLAN.json','native_memory.py','forward_capture.py'):
            self.assertEqual((old/'comparison'/name).read_bytes(),(ROOT/'comparison'/name).read_bytes(),name)

    def test_pending_false_and_scope_names_new(self):
        for mode in ('VALIDATION','REAL'):
            r=json.loads((ROOT/('APPROVAL_PENDING_'+mode+'.json')).read_text())
            self.assertFalse(r['approved']);self.assertFalse(r['server_execution_approved'])
        self.assertFalse(list(ROOT.glob('USER_*_APPROVAL*')))
        self.assertTrue(all('59e3178d85f14ef291adf13f44806ee3' in n for n in contract.UNITS.values()))


if __name__=='__main__':unittest.main(verbosity=2)

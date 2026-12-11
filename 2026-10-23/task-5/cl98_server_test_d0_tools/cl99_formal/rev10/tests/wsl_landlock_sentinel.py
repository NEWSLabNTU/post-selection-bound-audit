#!/usr/bin/env python3
"""WSL test of the CANDIDATE Landlock shell, with synthetic sentinels only.  No real dev data is read or named.

Linux only, stdlib only.  Prints a JSON report as its last line.  What the kernel reports here belongs to this WSL
kernel and says nothing about the server.  Writes only inside a fresh /tmp directory, removed at the end.

run: python3 -B tests/wsl_landlock_sentinel.py"""
import json
import os
import platform
import shutil
import subprocess
import sys
import tempfile
import threading
import unittest

HERE = os.path.dirname(os.path.abspath(__file__))
SHELL = os.path.join(os.path.dirname(HERE), 'src', 'landlock_shell_candidate.py')
PYTHON = os.path.realpath(sys.executable)
SYSTEM_READ = [p for p in ('/usr', '/lib', '/lib64', '/lib32', '/etc/ld.so.cache') if os.path.exists(p)]
REPORT = {}
PROBE = ('import json,sys\n'
         'out={}\n'
         'for name in sys.argv[1:]:\n'
         '    try:\n'
         '        open(name,"rb").read(); out[name]="readable"\n'
         '    except OSError as e:\n'
         '        out[name]="errno %d" % e.errno\n'
         'print(json.dumps(out))\n')


def run_shell(plan, argv, **kwargs):
    path = os.path.join(plan['_dir'], 'plan.json')
    with open(path, 'w', encoding='utf-8') as handle:
        json.dump({k: v for k, v in plan.items() if not k.startswith('_')}, handle)
    return subprocess.run([PYTHON, '-B', SHELL, path, '--'] + argv, capture_output=True, text=True, timeout=60, **kwargs)


class SentinelTests(unittest.TestCase):
    def setUp(self):
        self.top = tempfile.mkdtemp(prefix='cl89_ll_', dir='/tmp')
        self.allowed = os.path.join(self.top, 'allowed')
        self.outside = os.path.join(self.top, 'outside')
        self.out = os.path.join(self.top, 'out')
        for path in (self.allowed, self.outside, self.out):
            os.mkdir(path)
        self.allowed_file = os.path.join(self.allowed, 'control.txt')
        self.sentinel = os.path.join(self.outside, 'sentinel.txt')
        for path in (self.allowed_file, self.sentinel):
            with open(path, 'w', encoding='ascii') as handle:
                handle.write('synthetic\n')
        self.plan = {'_dir': self.top, 'read_paths': SYSTEM_READ + [self.allowed, os.path.dirname(SHELL)], 'write_paths': [self.out],
                     'forbidden_roots': [self.outside], 'project_root': self.top}

    def tearDown(self):
        shutil.rmtree(self.top, ignore_errors=True)

    def probe(self, *paths):
        done = run_shell(self.plan, [PYTHON, '-B', '-I', '-S', '-c', PROBE] + list(paths))
        self.assertEqual(done.returncode, 0, done.stdout + done.stderr)
        rows = [json.loads(x) for x in done.stdout.splitlines()]
        return rows[0], rows[-1]

    def test_sentinel_denied_after_readable(self):
        # Step 1: the file exists and this same user can read it, unrestricted.
        self.assertTrue(os.path.isfile(self.sentinel))
        self.assertEqual(open(self.sentinel, encoding='ascii').read(), 'synthetic\n')
        # Step 2: the restricted worker cannot open it.
        receipt, result = self.probe(self.sentinel)
        self.assertEqual(receipt['status'], 'CANDIDATE_RESTRICTED')
        self.assertEqual(result[self.sentinel], 'errno 13')
        # Step 3: still readable outside the restriction, so this was not an ordinary permission denial.
        self.assertEqual(open(self.sentinel, encoding='ascii').read(), 'synthetic\n')
        REPORT['sentinel'] = {'unrestricted': 'readable', 'restricted': result[self.sentinel], 'unrestricted_after': 'readable'}
        REPORT['abi'] = receipt['landlock']['abi']
        REPORT['kernel_release'] = receipt['kernel_release']
        REPORT['clean_start'] = receipt['clean_start']
        REPORT['rules'] = receipt['landlock']['rules']
        REPORT['handled_access_fs'] = receipt['landlock']['handled_access_fs']

    def test_allowed_control_readable(self):
        _receipt, result = self.probe(self.allowed_file)
        self.assertEqual(result[self.allowed_file], 'readable')
        REPORT['allowed_control'] = result[self.allowed_file]

    def test_abi_is_probed_at_runtime(self):
        receipt, _result = self.probe(self.allowed_file)
        self.assertGreaterEqual(receipt['landlock']['abi'], 1)
        with open(SHELL, encoding='utf-8') as handle:
            source = handle.read()
        self.assertNotIn('uname().version', source)
        self.assertEqual(source.count('platform.release'), 0)

    def test_inherited_fd_refused(self):
        fd = os.open(self.sentinel, os.O_RDONLY)
        try:
            done = run_shell(self.plan, ['/bin/true'], pass_fds=(fd,))
        finally:
            os.close(fd)
        self.assertEqual(done.returncode, 3, done.stdout + done.stderr)
        report = json.loads(done.stdout.splitlines()[-1])
        self.assertEqual(report['status'], 'REFUSED')
        self.assertTrue(report['clean_start']['inherited_fds'])
        REPORT['inherited_fd'] = 'refused, exit 3'

    def test_extra_thread_refused(self):
        code = ('import runpy,sys,threading,time\n'
                'threading.Thread(target=time.sleep,args=(30,),daemon=True).start()\n'
                'sys.path.insert(0,%r)\n'
                'import landlock_shell_candidate as ll\n'
                'print(ll.clean_start_report()["problems"])\n' % os.path.dirname(SHELL))
        done = subprocess.run([PYTHON, '-B', '-c', code], capture_output=True, text=True, timeout=60)
        self.assertIn('threads exist', done.stdout, done.stderr)
        REPORT['extra_thread'] = 'refused'
        self.assertEqual(threading.active_count(), 1)

    def test_whitelist_refused_before_any_rule(self):
        self.plan['read_paths'] = SYSTEM_READ + [self.top]
        done = run_shell(self.plan, ['/bin/true'])
        self.assertEqual(done.returncode, 2, done.stdout + done.stderr)
        self.assertIn('whitelist_problems', done.stdout)
        REPORT['common_parent'] = 'refused, exit 2'

    def test_preopened_fd_stays_usable_under_rules_is_why_shell_refuses(self):
        """The boundary the user named: rules do not reach a descriptor opened before they apply."""
        code = ('import os,sys\n'
                'sys.path.insert(0,%r)\n'
                'import landlock_shell_candidate as ll\n'
                'fd=os.open(%r,os.O_RDONLY)\n'
                'll.apply_rules(%r,[%r])\n'
                'print("preopened:",os.read(fd,9).decode())\n'
                'try:\n'
                '    os.open(%r,os.O_RDONLY); print("reopen: readable")\n'
                'except OSError as e:\n'
                '    print("reopen: errno",e.errno)\n' % (os.path.dirname(SHELL), self.sentinel, self.plan['read_paths'], self.out, self.sentinel))
        done = subprocess.run([PYTHON, '-B', '-c', code], capture_output=True, text=True, timeout=60)
        self.assertIn('preopened: synthetic', done.stdout, done.stderr)
        self.assertIn('reopen: errno 13', done.stdout, done.stderr)
        REPORT['preopened_fd_boundary'] = 'preopened descriptor still reads; reopening is denied'

    def test_denial_leaves_no_record_this_shell_can_claim(self):
        """Only the worker's errno exists at this layer.  Whether the kernel logs denials is not measured here."""
        receipt, _result = self.probe(self.sentinel)
        self.assertNotIn('audit', json.dumps(receipt).lower().replace('全程访问审计', ''))
        self.assertIn('不是全程访问审计', receipt['evidence_kind'])
        REPORT['denial_record'] = 'worker errno only; kernel audit logging not measured'


if __name__ == '__main__':
    if sys.platform != 'linux':
        print('linux only')
        sys.exit(2)
    suite = unittest.defaultTestLoader.loadTestsFromModule(sys.modules[__name__])
    outcome = unittest.TextTestRunner(stream=sys.stderr, verbosity=2).run(suite)
    REPORT.update({'platform': platform.platform(), 'python': sys.version.split()[0], 'tests_run': outcome.testsRun,
                   'failures': len(outcome.failures), 'errors': len(outcome.errors),
                   'scope': 'WSL 夹具：合成哨兵；本机 ABI 只属本机，不代表服务器'})
    print(json.dumps(REPORT, ensure_ascii=False, sort_keys=True))
    sys.exit(0 if outcome.wasSuccessful() else 1)

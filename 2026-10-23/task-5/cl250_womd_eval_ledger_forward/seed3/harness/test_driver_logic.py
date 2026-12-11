"""Local simulation of night_driver_s3.py control flow (no SSH, no child processes)."""
import importlib.util
import pathlib
import tempfile
import types
import unittest

HERE = pathlib.Path(__file__).resolve().parent
SPEC = importlib.util.spec_from_file_location('driver', HERE.parent/'night_driver_s3.py')


def run(wait_rc=0, pre=None, gpu_checks=(), deploy_ok=True, observe_rc=0, collect_ok=True):
    mod = importlib.util.module_from_spec(SPEC)
    SPEC.loader.exec_module(mod)
    tmp = pathlib.Path(tempfile.mkdtemp())
    (tmp/'records').mkdir()
    mod.HERE, mod.LOG = tmp, tmp/'records'/'log.jsonl'
    calls, gpu_iter = [], iter(gpu_checks)
    child = iter([wait_rc, observe_rc])
    mod.subprocess = types.SimpleNamespace(run=lambda *a, **k: types.SimpleNamespace(returncode=next(child), stdout=b''),
                                           DEVNULL=None, STDOUT=None)
    mod.time = types.SimpleNamespace(time=lambda: 0.0 if not calls else 1e9 * calls.count('gpu_check_timeout'), sleep=lambda s: None)

    def ssh(script, tag, marker, timeout):
        calls.append(tag)
        if tag == 'preflight':
            return '0', 1, pre, ''
        if tag == 'gpu_check':
            return '0', 2, {'gpu_selection': next(gpu_iter)}, ''
        if tag == 'deploy':
            return ('0', 3, None, 'CL250 phase_b_s3 pid=4242 time=2026-11-20T09:00:00+08:00\n') if deploy_ok else ('255', 3, None, '')
        if tag == 'collect':
            return '0', 4, ({'ok': True} if collect_ok else None), ''
        raise AssertionError(tag)
    mod.ssh = ssh
    try:
        mod.main()
    except SystemExit as exc:
        return exc.code, calls


GOOD = {'pass': True, 'gpu_ok': True, 'gpu_selection': {'gpu': 1}}


class Driver(unittest.TestCase):
    def test_full_success(self):
        self.assertEqual(run(pre=GOOD), (0, ['preflight', 'deploy', 'collect']))

    def test_wait_abnormal(self):
        self.assertEqual(run(wait_rc=10)[0], 10)
        self.assertEqual(run(wait_rc=11)[0], 11)

    def test_preflight_fail(self):
        code, calls = run(pre={'pass': False, 'gpu_selection': {'gpu': 1}})
        self.assertEqual(code, 31)
        self.assertNotIn('deploy', calls)

    def test_gpu_gate_then_deploy(self):
        code, calls = run(pre={'pass': True, 'gpu_selection': None}, gpu_checks=[None, None, {'gpu': 0}])
        self.assertEqual(code, 0)
        self.assertEqual(calls, ['preflight', 'gpu_check', 'gpu_check', 'gpu_check', 'deploy', 'collect'])

    def test_deploy_fail(self):
        self.assertEqual(run(pre=GOOD, deploy_ok=False)[0], 33)

    def test_observe_stop(self):
        code, calls = run(pre=GOOD, observe_rc=20)
        self.assertEqual(code, 41)
        self.assertNotIn('collect', calls)


if __name__ == '__main__':
    unittest.main(verbosity=2)

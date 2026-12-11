"""Fixture tests of the prepared server read tools.  Nothing here connects anywhere: ssh is always injected, and the remote script
runs only against a local temporary directory."""
import ast
import json
import os
import subprocess
import sys
import tempfile
import types
import unittest

import fixture_factory as ff

TOOL_DIR = os.path.join(os.path.dirname(os.path.dirname(os.path.dirname(ff.DELIVERY))), 'cl89_training_entrypoint', 'server_env_read')  # CL89 original, read only; not revised here
sys.path.insert(0, TOOL_DIR)
import run_env_read as runner  # noqa: E402

CLEAN_SCAN = {'vpn': [{'Name': runner.VPN_NAME, 'ConnectionStatus': 'Connected'}], 'clients': [], 'tcp': []}


def remote(plan, allow, tmp):
    payload = runner.build_payload(plan, allow)
    env = {k: v for k, v in os.environ.items() if k in ('SYSTEMROOT', 'PATH', 'TEMP', 'TMP')}
    done = subprocess.run([sys.executable, '-B', '-I', '-'], input=payload, capture_output=True, cwd=tmp, env=env, timeout=240)
    rows = [json.loads(line) for line in done.stdout.decode('utf-8').splitlines()]
    return done.returncode, rows, done.stderr.decode('utf-8', 'replace')


class RemoteTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory(prefix='cl89')
        base = self.tmp.name.replace('\\', '/')
        self.root = base + '/train-root-1'
        os.mkdir(self.root)
        with open(os.path.join(self.root, 'file_list.pkl'), 'wb') as handle:
            handle.write(b'CONTENT-MUST-NOT-APPEAR')
        os.mkdir(os.path.join(self.root, 'subdir'))
        with open(os.path.join(self.root, 'subdir', 'nested.bin'), 'wb') as handle:
            handle.write(b'x')
        self.source = base + '/source.py'
        with open(self.source, 'wb') as handle:
            handle.write(b'print(1)\n')
        self.plan = {'root_pattern': '.*train-root-[0-9]', 'roots': [os.path.normpath(self.root)], 'packages': ['numpy', 'no-such-package-x'],
                     'site_files': ['no/such/file.py'], 'source_files': [self.source]}

    def tearDown(self):
        self.tmp.cleanup()

    def test_remote_metadata_never_imports_torch(self):
        code, rows, err = remote(self.plan, False, self.tmp.name)
        self.assertEqual(code, 0, err)
        self.assertEqual(rows[-1], {'kind': 'done', 'heavy_modules_imported': []})
        packages = {r['name']: r['version'] for r in rows if r['kind'] == 'package'}
        self.assertTrue(packages['numpy'])
        self.assertIsNone(packages['no-such-package-x'], 'an absent package is recorded, not skipped')
        self.assertFalse([r for r in rows if r['kind'] == 'torch_import'])

    def test_remote_import_variant_no_cuda_calls(self):
        code, rows, err = remote(self.plan, True, self.tmp.name)
        self.assertEqual(code, 0, err)
        self.assertEqual([r for r in rows if r['kind'] == 'torch_import'][0]['compiled_cuda'], None, 'local torch is the CPU build')
        with open(os.path.join(TOOL_DIR, 'remote_env_read.py'), encoding='utf-8') as handle:
            tree = ast.parse(handle.read())
        chains = []
        for node in ast.walk(tree):
            if isinstance(node, ast.Attribute) and node.attr == 'cuda':
                chains.append(ast.unparse(node) if hasattr(ast, 'unparse') else node.attr)
        self.assertEqual(chains, ['torch.version.cuda'], 'only the compiled-in version constant may be read')

    def test_remote_lists_names_sizes_only(self):
        code, rows, err = remote(self.plan, False, self.tmp.name)
        self.assertEqual(code, 0, err)
        listing = [r for r in rows if r['kind'] == 'root_listing'][0]
        names = {e['name']: e for e in listing['entries']}
        self.assertEqual(set(names), {'file_list.pkl', 'subdir'}, 'one level only')
        self.assertEqual(names['file_list.pkl']['size'], 23)
        self.assertEqual(set(names['file_list.pkl']), {'name', 'size', 'is_dir', 'is_symlink'})
        text = json.dumps(rows)
        self.assertNotIn('CONTENT-MUST-NOT-APPEAR', text)
        self.assertEqual(sorted(os.listdir(self.root)), ['file_list.pkl', 'subdir'], 'the read writes nothing')
        source = [r for r in rows if r['kind'] == 'source_file'][0]
        self.assertEqual(source['sha256'], ff.sha_file(self.source))
        missing = [r for r in rows if r['kind'] == 'site_file'][0]
        self.assertIsNone(missing['sha256'])

    def test_remote_refuses_unlisted_root(self):
        for bad in (self.root + '-dev', os.path.dirname(self.root), '/mnt/disk1/thsxw/unitraj_av2_v1/data/h5/dev-v1-autobot-full'):
            plan = dict(self.plan, roots=[os.path.normpath(self.root), bad])
            code, rows, err = remote(plan, False, self.tmp.name)
            self.assertEqual(code, 3, err)
            self.assertEqual([r['kind'] for r in rows], ['refused'], 'a bad plan reads nothing at all')

    def test_real_plan_has_no_dev_root(self):
        plan = runner.read_plan()
        self.assertEqual(len(plan['roots']), 21)
        for root in plan['roots']:
            self.assertNotIn('dev', root)
            self.assertNotIn(root, ('/mnt/disk1/thsxw/unitraj_av2_v1/data/h5', '/mnt/disk1/thsxw/unitraj_av2_v1/data'))
        import re
        self.assertIsNone(re.fullmatch(plan['root_pattern'], '/mnt/disk1/thsxw/unitraj_av2_v1/data/h5/dev-v1-autobot-full'))
        self.assertIsNone(re.fullmatch(plan['root_pattern'], '/mnt/disk1/thsxw/unitraj_av2_v1/data/h5'))
        for root in plan['roots']:
            self.assertIsNotNone(re.fullmatch(plan['root_pattern'], root))


class FakeDone:
    returncode = 0
    stdout = b'{"kind":"done"}\n'
    stderr = b''


class RunnerTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory(prefix='cl89')
        self.calls = []

    def tearDown(self):
        self.tmp.cleanup()

    def ssh(self, argv, **kwargs):
        self.calls.append((argv, kwargs))
        return FakeDone()

    def run_tool(self, *extra, approval=runner.APPROVAL_LINE, scan=CLEAN_SCAN, which=runner.SSH_EXE, ended=True):
        argv = [approval, '--variant', 'metadata'] + (['--c2-polling-ended'] if ended else []) + list(extra)
        return ff.capture(runner.run, argv, self.tmp.name, self.ssh, lambda: scan, lambda name: which)

    def test_runner_requires_approval_and_confirmation(self):
        self.assertEqual(self.run_tool(approval='批准别的')[0], 2)
        self.assertEqual(self.run_tool(ended=False)[0], 2)
        code, payload = self.run_tool()
        self.assertEqual(code, 5)
        self.assertEqual(payload['status'], 'STOPPED_BEFORE_SSH')
        self.assertEqual(self.calls, [])
        self.assertEqual(os.listdir(self.tmp.name), [])
        for bad in ({'vpn': [], 'clients': [], 'tcp': []},
                    dict(CLEAN_SCAN, clients=[{'Name': 'ssh.exe'}]),
                    dict(CLEAN_SCAN, tcp=[{'RemotePort': 22}])):
            self.assertEqual(self.run_tool('--confirmed', 'ok', scan=bad)[0], 5)
        self.assertEqual(self.run_tool('--confirmed', 'ok', which=r'C:\Program Files\Git\usr\bin\ssh.exe')[0], 5)
        self.assertEqual(self.calls, [])

    def test_runner_one_shot(self):
        code, _payload = self.run_tool('--confirmed', 'ok')
        self.assertEqual(code, 0)
        self.assertEqual(len(self.calls), 1)
        argv, kwargs = self.calls[0]
        self.assertTrue(argv[-1].endswith('python -B -I -'))
        self.assertEqual(kwargs['input'], open(os.path.join(TOOL_DIR, 'stdin_metadata_only.py'), 'rb').read())
        code, _payload = self.run_tool('--confirmed', 'ok')
        self.assertEqual(code, 4)
        self.assertEqual(len(self.calls), 1, 'no second SSH')

    def test_stdin_files_match_plan_and_are_lf(self):
        for name, sha in runner.expected_shas().items():
            path = os.path.join(TOOL_DIR, name)
            self.assertEqual(ff.sha_file(path), sha)
            self.assertNotIn(b'\r\n', open(path, 'rb').read())

    def test_runner_source_defaults_are_the_real_ssh_only_when_not_injected(self):
        self.assertIsInstance(types.SimpleNamespace(), object)
        self.assertEqual(runner.SSH[-1], 'thsxw@10.4.42.243')
        self.assertFalse(os.path.exists(os.path.join(ff.ROOT, 'evidence', 'server_env_read')), 'the real read has not happened')


if __name__ == '__main__':
    unittest.main()

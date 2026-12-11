"""Fixture tests of the CL v0.92 server read tools.  Nothing here connects anywhere: ssh is always injected, and the remote script
runs only against a local temporary directory, through a venv-style interpreter layout so its purelib is the fixture's own.

RemoteTests need a POSIX system and a non-root user (WSL here); RunnerTests and StaticTests run on both.  No test imports real
torch: the CL v0.89 test that did is carried over with a stand-in, under the CL v0.92 note.  CL92_TOOL_DIR points the suite at a
mutated copy for mutation_check.py."""
import ast
import contextlib
import hashlib
import io
import json
import os
import re
import shutil
import subprocess
import sys
import tempfile
import unittest

HERE = os.path.dirname(os.path.abspath(__file__))
TOOL_DIR = os.environ.get('CL92_TOOL_DIR') or os.path.join(os.path.dirname(HERE), 'tool')
sys.path.insert(0, TOOL_DIR)
import run_env_read as runner  # noqa: E402

A_LINE = '批准 CL v0.92：服务器环境只读读取（变体 A）'
B_LINE = '批准 CL v0.92：服务器环境只读读取（变体 B，允许 import torch）'
CLEAN_SCAN = {'vpn': [{'Name': runner.VPN_NAME, 'ConnectionStatus': 'Connected'}], 'clients': [], 'tcp': []}
STATUSES = {'ok', 'absent', 'denied', 'unchecked', 'truncated'}
MIB = 1024 * 1024
POSIX = os.name == 'posix' and hasattr(os, 'getuid') and os.getuid() != 0


def sha_file(path):
    with open(path, 'rb') as handle:
        return hashlib.sha256(handle.read()).hexdigest()


def write(path, data=b'x'):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, 'wb') as handle:
        handle.write(data)
    return path


def capture(*args, **kwargs):
    out = io.StringIO()
    with contextlib.redirect_stdout(out):
        code = runner.run(*args, **kwargs)
    return code, json.loads(out.getvalue())


class Fixture:
    """A venv-style env plus source and training roots under one temporary directory."""

    def __init__(self):
        self.base = tempfile.mkdtemp(prefix='cl92fx', dir='/tmp')
        version = 'python%d.%d' % sys.version_info[:2]
        self.env = self.base + '/env'
        self.purelib = '%s/lib/%s/site-packages' % (self.env, version)
        os.makedirs(self.purelib)
        os.makedirs(self.env + '/bin')
        os.symlink(os.path.realpath(sys.executable), self.env + '/bin/python')
        write(self.env + '/pyvenv.cfg', b'home = /usr/bin\ninclude-system-site-packages = false\n')
        self.package('numpy', '1.0.stand-in')
        write(self.purelib + '/torch/version.py', b"__version__ = '9.9.9'\ncuda = '12.8'\n")
        self.root = self.base + '/train-root-1'
        write(self.root + '/file_list.pkl', b'CONTENT-MUST-NOT-APPEAR')
        write(self.root + '/subdir/nested.bin')
        self.source_root = self.base + '/source'
        self.source = write(self.source_root + '/unitraj/train.py', b'print(1)\n')
        self.plan = {'root_pattern': '.*train-root-[0-9]', 'roots': [self.root], 'packages': ['numpy', 'no-such-package-x'],
                     'purelib_expected': self.purelib, 'source_root': self.source_root, 'site_files': ['no/such/file.py'],
                     'site_text_files': ['torch/version.py'], 'source_files': [self.source], 'listing_note': 'listed is not accepted'}

    def package(self, name, version):
        write('%s/%s-%s.dist-info/METADATA' % (self.purelib, name, version), ('Name: %s\nVersion: %s\n' % (name, version)).encode())

    def run(self, plan=None, allow=False, inject=b'', path_extra=None):
        payload = runner.build_payload(plan or self.plan, allow)
        env = {'PATH': path_extra if path_extra is not None else os.environ.get('PATH', '/usr/bin:/bin')}
        done = subprocess.run([self.env + '/bin/python', '-B', '-I', '-'], input=inject + payload, stdout=subprocess.PIPE,
                              stderr=subprocess.PIPE, cwd=self.base, env=env, timeout=240)
        rows = [json.loads(line) for line in done.stdout.decode('ascii').splitlines()]
        return done.returncode, rows, done.stderr.decode('utf-8', 'replace')

    def cleanup(self):
        for current, dirs, files in os.walk(self.base):
            for name in dirs + files:
                path = os.path.join(current, name)
                if not os.path.islink(path):
                    os.chmod(path, 0o755)
        shutil.rmtree(self.base)


def one(rows, kind):
    found = [r for r in rows if r['kind'] == kind]
    assert len(found) == 1, (kind, found)
    return found[0]


@unittest.skipUnless(POSIX, 'needs POSIX and a non-root user')
class RemoteTests(unittest.TestCase):
    def setUp(self):
        self.fx = Fixture()

    def tearDown(self):
        self.fx.cleanup()

    # --- the CL v0.89 tests, kept ---

    def test_remote_metadata_never_imports_torch(self):
        code, rows, err = self.fx.run()
        self.assertEqual(code, 0, err)
        self.assertEqual(rows[-1], {'kind': 'done', 'heavy_modules_imported': [], 'status': 'ok'})
        packages = {r['name']: r for r in rows if r['kind'] == 'package'}
        self.assertEqual(packages['numpy']['version'], '1.0.stand-in')
        self.assertIsNone(packages['no-such-package-x']['version'], 'an absent package is recorded, not skipped')
        self.assertEqual(packages['no-such-package-x']['status'], 'absent')
        self.assertFalse([r for r in rows if r['kind'] == 'torch_import'])

    def test_remote_import_variant_no_cuda_calls(self):
        # stand-in, not real torch: this says nothing about what importing real torch does on any machine
        write(self.fx.purelib + '/torch/__init__.py', b"from . import version\nfrom .version import __version__\nimport types\nbackends = types.SimpleNamespace(cudnn=types.SimpleNamespace(version=lambda: None))\n")
        code, rows, err = self.fx.run(allow=True)
        self.assertEqual(code, 0, err)
        row = one(rows, 'torch_import')
        self.assertEqual(row['compiled_cuda'], '12.8')
        self.assertEqual(row['status'], 'ok')
        with open(os.path.join(TOOL_DIR, 'remote_env_read.py'), encoding='utf-8') as handle:
            tree = ast.parse(handle.read())
        chains = [ast.unparse(node) for node in ast.walk(tree) if isinstance(node, ast.Attribute) and node.attr == 'cuda']
        self.assertEqual(chains, ['torch.version.cuda'], 'only the compiled-in version constant may be read')

    def test_remote_lists_names_sizes_only(self):
        code, rows, err = self.fx.run()
        self.assertEqual(code, 0, err)
        listing = one(rows, 'root_listing')
        names = {e['name']: e for e in listing['entries']}
        self.assertEqual(set(names), {'file_list.pkl', 'subdir'}, 'one level only')
        self.assertEqual(names['file_list.pkl']['size'], 23)
        self.assertEqual(set(names['file_list.pkl']), {'name', 'size', 'is_dir', 'is_symlink'})
        self.assertNotIn('CONTENT-MUST-NOT-APPEAR', json.dumps(rows))
        self.assertEqual(sorted(os.listdir(self.fx.root)), ['file_list.pkl', 'subdir'], 'the read writes nothing')
        source = one(rows, 'source_file')
        self.assertEqual(source['sha256'], sha_file(self.fx.source))
        missing = one(rows, 'site_file')
        self.assertIsNone(missing['sha256'])

    def test_remote_refuses_unlisted_root(self):
        for bad in (self.fx.root + '-dev', os.path.dirname(self.fx.root), '/mnt/disk1/thsxw/unitraj_av2_v1/data/h5/dev-v1-autobot-full'):
            plan = dict(self.fx.plan, roots=[self.fx.root, bad])
            code, rows, err = self.fx.run(plan)
            self.assertEqual(code, 3, err)
            self.assertEqual([r['kind'] for r in rows], ['refused'], 'a bad plan reads nothing at all')

    # --- the CL v0.92 additions ---

    def test_every_row_has_a_known_status(self):
        for allow in (False, True):
            code, rows, err = self.fx.run(allow=allow)
            self.assertTrue(rows, err)
            self.assertEqual({r['kind'] for r in rows if r.get('status') not in STATUSES}, set())

    def test_new_read_items_present(self):
        code, rows, err = self.fx.run()
        self.assertEqual(code, 0, err)
        self.assertEqual(rows[0]['kind'], 'nvidia_smi', 'the standing rule: nvidia-smi first')
        self.assertTrue(re.match(r'\d{4}-\d\d-\d\dT\d\d:\d\d:\d\d', one(rows, 'date')['stdout']))
        self.assertEqual(one(rows, 'uname_r')['stdout'].strip(), os.uname().release)
        self.assertRegex(one(rows, 'boot_id')['value'], r'^[0-9a-f-]{36}$')
        self.assertEqual(one(rows, 'listing_note')['note'], 'listed is not accepted')
        env = one(rows, 'env')
        self.assertEqual(env['flags']['isolated'], 1)
        self.assertEqual(env['flags']['no_site'], 0, 'site stays on, unlike CL87; the difference is registered')
        self.assertEqual(env['purelib'], self.fx.purelib)
        self.assertNotIn('', env['sys_path'], '-I keeps the working directory off sys.path')

    def test_nvidia_smi_failure_is_recorded_not_fatal(self):
        empty = self.fx.base + '/emptybin'
        os.mkdir(empty)
        code, rows, err = self.fx.run(path_extra=empty)
        self.assertEqual(code, 0, err)
        self.assertEqual(one(rows, 'nvidia_smi')['status'], 'absent')
        self.assertEqual(rows[-1]['kind'], 'done')
        fake = write(self.fx.base + '/failbin/nvidia-smi', b'#!/bin/sh\necho no driver >&2\nexit 9\n')
        os.chmod(fake, 0o755)
        code, rows, err = self.fx.run(path_extra=os.path.dirname(fake))
        self.assertEqual(code, 0, err)
        row = one(rows, 'nvidia_smi')
        self.assertEqual((row['status'], row['returncode'], row['stderr'].strip()), ('denied', 9, 'no driver'))

    def test_torch_version_text_is_bounded(self):
        code, rows, err = self.fx.run()
        row = one(rows, 'site_text_file')
        self.assertEqual((row['status'], row['complete']), ('ok', True))
        self.assertIn("cuda = '12.8'", row['text'])
        self.assertEqual(row['sha256'], sha_file(self.fx.purelib + '/torch/version.py'))
        big = b'#' * (64 * 1024) + b'PAST-THE-CAP'
        write(self.fx.purelib + '/torch/version.py', big)
        code, rows, err = self.fx.run()
        row = one(rows, 'site_text_file')
        self.assertEqual((row['status'], row['complete'], len(row['text'])), ('truncated', False, 64 * 1024))
        self.assertNotIn('PAST-THE-CAP', json.dumps(rows))
        self.assertEqual(row['sha256'], hashlib.sha256(big).hexdigest())

    def test_root_symlink_is_not_entered(self):
        outside = self.fx.base + '/outside'
        write(outside + '/secret.bin', b'y')
        linked = self.fx.base + '/train-root-2'
        os.symlink(outside, linked)
        code, rows, err = self.fx.run(dict(self.fx.plan, roots=[linked]))
        self.assertEqual(code, 0, err)
        row = one(rows, 'root_listing')
        self.assertEqual((row['status'], row['refused'], row['entries']), ('unchecked', 'symlink_component', None))
        self.assertEqual((row['failed_component'], row['link_target']), (linked, outside))
        self.assertNotIn('secret.bin', json.dumps(rows))

    def test_root_under_linked_parent_is_not_entered(self):
        real_parent = self.fx.base + '/real-parent'
        write(real_parent + '/train-root-3/a.bin')
        os.symlink(real_parent, self.fx.base + '/link-parent')
        code, rows, err = self.fx.run(dict(self.fx.plan, roots=[self.fx.base + '/link-parent/train-root-3']))
        row = one(rows, 'root_listing')
        self.assertEqual((row['status'], row['refused'], row['entries']), ('unchecked', 'symlink_component', None))

    def test_linked_purelib_does_not_authorize_itself(self):
        # the env itself reached through a link: purelib resolves consistently, and is still refused
        link_base = self.fx.base + '/link-env'
        os.symlink(self.fx.env, link_base)
        linked_purelib = self.fx.purelib.replace(self.fx.env, link_base)
        code, rows, err = self.fx.run(dict(self.fx.plan, purelib_expected=linked_purelib))
        self.assertEqual(code, 0, err)
        env = one(rows, 'env')
        self.assertEqual(env['purelib_problem']['refused'], 'purelib_differs_from_plan')
        for kind in ('package', 'site_file', 'site_text_file'):
            for row in [r for r in rows if r['kind'] == kind]:
                self.assertEqual(row['status'], 'unchecked', row)
                self.assertIsNone(row.get('sha256'))
                self.assertIsNone(row.get('version'))

    def test_purelib_with_link_component_is_refused_even_when_it_matches(self):
        # the interpreter reports the same linked path the plan names: equal strings, still not a verified base
        link_base = self.fx.base + '/link-env'
        os.symlink(self.fx.env, link_base)
        linked_purelib = self.fx.purelib.replace(self.fx.env, link_base)
        payload = runner.build_payload(dict(self.fx.plan, purelib_expected=linked_purelib), False)
        env = {'PATH': os.environ.get('PATH', '/usr/bin:/bin')}
        done = subprocess.run([link_base + '/bin/python', '-B', '-I', '-'], input=payload, stdout=subprocess.PIPE,
                              stderr=subprocess.PIPE, cwd=self.fx.base, env=env, timeout=240)
        rows = [json.loads(line) for line in done.stdout.decode('ascii').splitlines()]
        row = one(rows, 'env')
        self.assertEqual(row['purelib'], linked_purelib, 'precondition: the interpreter reports the linked path')
        self.assertEqual(row['purelib_problem']['refused'], 'symlink_component')
        self.assertEqual(one(rows, 'site_text_file')['status'], 'unchecked')

    def test_site_file_link_inside_base_ok_and_escape_refused(self):
        write(self.fx.purelib + '/real.py', b'inside\n')
        os.symlink(self.fx.purelib + '/real.py', self.fx.purelib + '/inside_link.py')
        secret = write(self.fx.base + '/outside/secret.py', b'SECRET\n')
        os.symlink(secret, self.fx.purelib + '/escape_link.py')
        os.symlink(self.fx.base + '/outside', self.fx.purelib + '/escape_dir')
        plan = dict(self.fx.plan, site_files=['inside_link.py', 'escape_link.py', 'escape_dir/secret.py'])
        code, rows, err = self.fx.run(plan)
        self.assertEqual(code, 0, err)
        by_name = {os.path.relpath(r['path'], self.fx.purelib): r for r in rows if r['kind'] == 'site_file'}
        inside = by_name['inside_link.py']
        self.assertEqual((inside['status'], inside['is_symlink'], inside['sha256']), ('ok', True, sha_file(self.fx.purelib + '/real.py')))
        self.assertEqual(inside['link_target'], self.fx.purelib + '/real.py')
        for name in ('escape_link.py', 'escape_dir/secret.py'):
            self.assertEqual((by_name[name]['status'], by_name[name]['refused'], by_name[name]['sha256']), ('unchecked', 'outside_verified_base', None))

    def test_source_root_link_refused_and_source_escape_refused(self):
        outside = write(self.fx.base + '/outside/train.py', b'o\n')
        os.symlink(os.path.dirname(outside), self.fx.base + '/source-link')
        plan = dict(self.fx.plan, source_root=self.fx.base + '/source-link', source_files=[self.fx.base + '/source-link/train.py'])
        code, rows, err = self.fx.run(plan)
        self.assertEqual(code, 0, err)
        self.assertEqual(one(rows, 'source_root')['refused'], 'symlink_component')
        row = one(rows, 'source_file')
        self.assertEqual((row['status'], row['refused'], row['sha256']), ('unchecked', 'base_unverified', None))

    def test_bad_site_and_source_paths_read_nothing(self):
        for change in ({'site_files': ['torch/../../../../etc/passwd']}, {'site_files': ['/etc/passwd']}, {'site_text_files': ['../x.py']},
                       {'site_files': ['torch//version.py']}, {'source_files': ['/etc/passwd']}, {'source_files': [self.fx.source_root + '/../x.py']}):
            code, rows, err = self.fx.run(dict(self.fx.plan, **change))
            self.assertEqual(code, 3, (change, err))
            self.assertEqual([r['kind'] for r in rows], ['refused'], change)

    def test_over_16_mib_is_truncated_and_not_hashed(self):
        at_cap = self.fx.source_root + '/at_cap.bin'
        over = self.fx.source_root + '/over.bin'
        for path, size in ((at_cap, 16 * MIB), (over, 16 * MIB + 1)):
            with open(path, 'wb') as handle:
                handle.truncate(size)
        code, rows, err = self.fx.run(dict(self.fx.plan, source_files=[at_cap, over]))
        self.assertEqual(code, 0, err)
        by_path = {r['path']: r for r in rows if r['kind'] == 'source_file'}
        self.assertEqual((by_path[at_cap]['status'], by_path[at_cap]['size']), ('ok', 16 * MIB))
        self.assertTrue(by_path[at_cap]['sha256'])
        self.assertEqual((by_path[over]['status'], by_path[over]['sha256'], by_path[over]['complete']), ('truncated', None, False))
        self.assertEqual(by_path[over]['size'], 16 * MIB + 1)

    def test_enoent_and_eacces_are_different(self):
        locked = write(self.fx.source_root + '/locked.py', b'z')
        os.chmod(locked, 0)
        closed_dir = self.fx.source_root + '/closed'
        write(closed_dir + '/inner.py', b'z')
        os.chmod(closed_dir, 0)
        missing = self.fx.source_root + '/missing.py'
        plan = dict(self.fx.plan, source_files=[locked, closed_dir + '/inner.py', missing])
        code, rows, err = self.fx.run(plan)
        self.assertEqual(code, 0, err)
        by_path = {r['path']: r for r in rows if r['kind'] == 'source_file'}
        self.assertEqual(by_path[missing]['status'], 'absent')
        self.assertIn('ENOENT', by_path[missing]['error'])
        self.assertEqual(by_path[locked]['status'], 'denied')
        self.assertIn('EACCES', by_path[locked]['error'])
        self.assertEqual(by_path[closed_dir + '/inner.py']['status'], 'denied', 'an unreadable parent says nothing about the file')
        self.assertIsNone(by_path[locked]['sha256'])

    def test_root_absent_and_denied_are_different(self):
        closed = self.fx.base + '/train-root-4'
        os.mkdir(closed)
        os.chmod(closed, 0)
        code, rows, err = self.fx.run(dict(self.fx.plan, roots=[self.fx.base + '/train-root-5', closed]))
        self.assertEqual(code, 0, err)
        by_root = {r['root']: r for r in rows if r['kind'] == 'root_listing'}
        self.assertEqual(by_root[self.fx.base + '/train-root-5']['status'], 'absent')
        self.assertEqual(by_root[closed]['status'], 'denied')
        self.assertIsNone(by_root[closed]['entries'])

    def test_unreadable_purelib_is_not_package_absence(self):
        os.chmod(self.fx.purelib, 0o300)
        code, rows, err = self.fx.run()
        os.chmod(self.fx.purelib, 0o755)
        self.assertEqual(code, 0, err)
        self.assertEqual(one(rows, 'purelib_scan')['status'], 'denied')
        for row in [r for r in rows if r['kind'] == 'package']:
            self.assertEqual((row['status'], row['version'], row['refused']), ('unchecked', None, 'purelib_unreadable'))

    def test_unreadable_metadata_is_denied_not_absent(self):
        info = self.fx.purelib + '/numpy-1.0.stand-in.dist-info/METADATA'
        os.chmod(info, 0)
        code, rows, err = self.fx.run()
        self.assertEqual(code, 0, err)
        row = [r for r in rows if r['kind'] == 'package' and r['name'] == 'numpy'][0]
        self.assertEqual((row['status'], row['version']), ('denied', None))

    def test_undecodable_metadata_is_denied_not_absent(self):
        write(self.fx.purelib + '/numpy-1.0.stand-in.dist-info/METADATA', b'\xff\xfe\xff')
        code, rows, err = self.fx.run()
        self.assertEqual(code, 0, err)
        row = [r for r in rows if r['kind'] == 'package' and r['name'] == 'numpy'][0]
        self.assertEqual((row['status'], row['version']), ('denied', None))
        self.assertIn('UnicodeDecodeError', row['error'])

    def test_package_outside_purelib_is_not_reported_ok(self):
        # a .pth adds another directory to sys.path; the search stays on the verified purelib and sys_path shows the rest
        other = self.fx.base + '/elsewhere'
        write(other + '/extra-1.0.dist-info/METADATA', b'Name: extra\nVersion: 1.0\n')
        write(self.fx.purelib + '/add_elsewhere.pth', (other + '\n').encode())
        code, rows, err = self.fx.run(dict(self.fx.plan, packages=['extra']))
        self.assertEqual(code, 0, err)
        self.assertEqual(one(rows, 'package')['status'], 'absent')
        self.assertIn(other, one(rows, 'env')['sys_path'])
        pth = one(rows, 'startup_file')
        self.assertEqual((pth['status'], pth['text']), ('ok', other + '\n'))

    def test_directory_over_entry_cap_is_truncated(self):
        crowded = self.fx.base + '/train-root-6'
        os.mkdir(crowded)
        for number in range(5001):
            with open('%s/f%05d' % (crowded, number), 'wb'):
                pass
        code, rows, err = self.fx.run(dict(self.fx.plan, roots=[crowded]))
        self.assertEqual(code, 0, err)
        row = one(rows, 'root_listing')
        self.assertEqual((row['status'], row['complete'], len(row['entries'])), ('truncated', False, 5000))
        self.assertTrue(all(set(e) == {'name', 'size', 'is_dir', 'is_symlink'} for e in row['entries']), 'no hash and no extra field')

    def test_directory_at_entry_cap_is_complete(self):
        full = self.fx.base + '/train-root-7'
        os.mkdir(full)
        for number in range(5000):
            with open('%s/f%05d' % (full, number), 'wb'):
                pass
        code, rows, err = self.fx.run(dict(self.fx.plan, roots=[full]))
        row = one(rows, 'root_listing')
        self.assertEqual((row['status'], row['complete'], len(row['entries'])), ('ok', True, 5000))

    def test_purelib_over_entry_cap_stops_hashing_and_absence(self):
        write(self.fx.purelib + '/a.pth', b'# comment\n')
        for number in range(5001):
            with open('%s/f%05d' % (self.fx.purelib, number), 'wb'):
                pass
        code, rows, err = self.fx.run()
        self.assertEqual(code, 0, err)
        self.assertEqual(one(rows, 'purelib_scan')['status'], 'truncated')
        self.assertFalse([r for r in rows if r['kind'] == 'startup_file'], 'nothing is hashed past the cap')
        for row in [r for r in rows if r['kind'] == 'package']:
            self.assertEqual((row['status'], row['refused']), ('unchecked', 'purelib_listing_truncated'))

    def test_heavy_module_exits_4(self):
        for name in ('torch', 'pytorch_lightning', 'lightning', 'h5py', 'lightning_fabric', 'hydra', 'omegaconf', 'numpy'):
            inject = ("import sys, types\nsys.modules['%s.sub'] = types.ModuleType('%s.sub')\n" % (name, name)).encode()
            code, rows, err = self.fx.run(inject=inject)
            self.assertEqual(code, 4, (name, err))
            self.assertEqual((rows[-1]['kind'], rows[-1]['status'], rows[-1]['heavy_modules_imported']), ('done', 'denied', [name]))

    def test_pth_import_line_is_caught_and_attributed_to_startup(self):
        write(self.fx.purelib + '/torch/__init__.py', b'')
        write(self.fx.purelib + '/startup_import.pth', b'import torch\n')
        code, rows, err = self.fx.run()
        self.assertEqual(code, 4, err)
        self.assertEqual(one(rows, 'env')['heavy_modules_at_script_start'], ['torch'])
        self.assertEqual(one(rows, 'startup_file')['text'], 'import torch\n')
        self.assertEqual(rows[-1]['heavy_modules_imported'], ['torch'])

    def test_stdlib_calls_import_no_heavy_module(self):
        # real empty-named stand-ins in purelib: if any stdlib call imported numpy etc. it would land here and exit 4
        for name in ('numpy', 'h5py', 'hydra', 'omegaconf', 'lightning', 'lightning_fabric', 'pytorch_lightning'):
            write(self.fx.purelib + '/%s/__init__.py' % name, b'')
        write(self.fx.purelib + '/torch/__init__.py', b'')
        code, rows, err = self.fx.run()
        self.assertEqual(code, 0, err)
        self.assertEqual(rows[-1]['heavy_modules_imported'], [])

    def test_raw_byte_file_name_does_not_lose_the_run(self):
        with open(os.fsencode(self.fx.root) + b'/bad-\xff-name', 'wb'):
            pass
        code, rows, err = self.fx.run()
        self.assertEqual(code, 0, err)
        self.assertEqual(rows[-1]['kind'], 'done')
        self.assertEqual(len(one(rows, 'root_listing')['entries']), 3)

    def test_read_writes_nothing_in_fixture(self):
        def snapshot():
            found = []
            for current, dirs, files in os.walk(self.fx.base):
                for name in dirs + files:
                    path = os.path.join(current, name)
                    info = os.lstat(path)
                    found.append((path, info.st_size, info.st_mtime_ns))
            return sorted(found)
        before = snapshot()
        code, _rows, err = self.fx.run()
        self.assertEqual(code, 0, err)
        self.assertEqual(snapshot(), before)


class FakeDone:
    returncode = 0
    stdout = b'{"kind":"done"}\n'
    stderr = b''


class RunnerTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory(prefix='cl92')
        self.calls = []
        self.result = FakeDone()

    def tearDown(self):
        self.tmp.cleanup()

    def ssh(self, argv, **kwargs):
        self.calls.append((argv, kwargs))
        if isinstance(self.result, Exception):
            raise self.result
        return self.result

    def run_tool(self, *extra, approval=A_LINE, variant='metadata', scan=CLEAN_SCAN, which=runner.SSH_EXE, gate=True):
        argv = [approval, '--variant', variant] + (['--cl90-p2-ended-or-waived'] if gate else []) + list(extra)
        return capture(argv, self.tmp.name, self.ssh, lambda: scan, lambda name: which)

    def test_runner_requires_approval_and_confirmation(self):
        self.assertEqual(self.run_tool(approval='批准别的')[0], 2)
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

    def test_order_gate_refused_by_default(self):
        code, payload = self.run_tool('--confirmed', 'ok', gate=False)
        self.assertEqual((code, payload['status']), (2, 'REFUSED'))
        self.assertEqual(self.calls, [])
        self.assertEqual(os.listdir(self.tmp.name), [])

    def test_old_flag_and_old_line_are_gone(self):
        self.assertEqual(self.run_tool(approval='批准 CL v0.89：服务器环境只读读取')[0], 2)
        with open(os.path.join(TOOL_DIR, 'run_env_read.py'), encoding='utf-8') as handle:
            text = handle.read()
        self.assertNotIn('c2-polling-ended', text)
        self.assertNotIn('CL v0.89', text)

    def test_approval_lines_do_not_stand_in_for_each_other(self):
        self.assertEqual(runner.APPROVAL_LINES, {'metadata': A_LINE, 'import-torch': B_LINE})
        self.assertEqual(self.run_tool('--confirmed', 'ok', approval=B_LINE, variant='metadata')[0], 2)
        self.assertEqual(self.run_tool('--confirmed', 'ok', approval=A_LINE, variant='import-torch')[0], 2)
        self.assertEqual(self.calls, [])

    def test_runner_one_shot(self):
        code, _payload = self.run_tool('--confirmed', 'ok')
        self.assertEqual(code, 0)
        self.assertEqual(len(self.calls), 1)
        argv, kwargs = self.calls[0]
        self.assertTrue(argv[-1].endswith('python -B -I -'))
        with open(os.path.join(TOOL_DIR, 'stdin_metadata_only.py'), 'rb') as handle:
            self.assertEqual(kwargs['input'], handle.read())
        code, _payload = self.run_tool('--confirmed', 'ok')
        self.assertEqual(code, 4)
        self.assertEqual(len(self.calls), 1, 'no second SSH')

    def test_timeout_keeps_evidence_and_stops(self):
        self.result = subprocess.TimeoutExpired(['ssh'], runner.TIMEOUT, output=b'{"kind":"env"}\n', stderr=b'late')
        code, payload = self.run_tool('--confirmed', 'ok')
        self.assertEqual((code, payload['timed_out'], payload['has_done_row']), (1, True, False))
        attempt = payload['attempt']
        with open(os.path.join(attempt, 'stdout.jsonl'), 'rb') as handle:
            self.assertEqual(handle.read(), b'{"kind":"env"}\n')
        with open(os.path.join(attempt, 'SSH_EXIT.json'), encoding='utf-8') as handle:
            self.assertEqual(json.load(handle), {'returncode': None, 'timed_out': True, 'has_done_row': False})
        self.assertEqual(self.run_tool('--confirmed', 'ok')[0], 4, 'a timed-out attempt is still the one attempt')

    def test_exit_0_without_done_row_is_a_failure(self):
        class Cut:
            returncode = 0
            stdout = b'{"kind":"env"}\n'
            stderr = b''
        self.result = Cut()
        code, payload = self.run_tool('--confirmed', 'ok')
        self.assertEqual((code, payload['has_done_row']), (1, False))

    def test_stdin_file_differing_from_rebuilt_payload_is_refused(self):
        original = runner.build_payload
        runner.build_payload = lambda plan, allow: b'something else'
        try:
            code, payload = self.run_tool('--confirmed', 'ok')
        finally:
            runner.build_payload = original
        self.assertEqual((code, payload['status']), (3, 'REFUSED'))
        self.assertEqual(self.calls, [])
        self.assertEqual(os.listdir(self.tmp.name), [])

    def test_stdin_files_match_plan_and_are_lf(self):
        for name, sha in runner.expected_shas().items():
            path = os.path.join(TOOL_DIR, name)
            self.assertEqual(sha_file(path), sha)
            with open(path, 'rb') as handle:
                self.assertNotIn(b'\r\n', handle.read())

    def test_runner_source_defaults_are_the_real_ssh_only_when_not_injected(self):
        self.assertEqual(runner.SSH[-1], 'thsxw@10.4.42.243')
        if not os.environ.get('CL92_TOOL_DIR'):
            self.assertFalse(os.path.exists(os.path.join(os.path.dirname(TOOL_DIR), 'evidence')), 'the real read has not happened')

    def test_real_plan_has_no_dev_root(self):
        plan = runner.read_plan()
        self.assertEqual(len(plan['roots']), 21)
        for root in plan['roots']:
            self.assertNotIn('dev', root)
            self.assertNotIn(root, ('/mnt/disk1/thsxw/unitraj_av2_v1/data/h5', '/mnt/disk1/thsxw/unitraj_av2_v1/data'))
        self.assertIsNone(re.fullmatch(plan['root_pattern'], '/mnt/disk1/thsxw/unitraj_av2_v1/data/h5/dev-v1-autobot-full'))
        self.assertIsNone(re.fullmatch(plan['root_pattern'], '/mnt/disk1/thsxw/unitraj_av2_v1/data/h5'))
        for root in plan['roots']:
            self.assertIsNotNone(re.fullmatch(plan['root_pattern'], root))


class StaticTests(unittest.TestCase):
    def setUp(self):
        with open(os.path.join(TOOL_DIR, 'remote_env_read.py'), encoding='utf-8') as handle:
            self.text = handle.read()
        self.tree = ast.parse(self.text)

    def test_forbidden_words_absent_from_both_stdin_files(self):
        for name in ('stdin_metadata_only.py', 'stdin_import_torch.py'):
            with open(os.path.join(TOOL_DIR, name), encoding='utf-8') as handle:
                text = handle.read()
            for word in ('timedatectl', 'torch.cuda', 'shutil', 'os.remove', 'os.unlink', 'os.rename', 'os.replace', 'os.mkdir', 'os.makedirs',
                         'os.chmod', 'os.chown', 'os.utime', 'os.truncate', 'os.kill', 'signal.', 'platform.', 'socket', 'sudo'):
                self.assertNotIn(word, text, (name, word))

    def test_only_read_modes_and_fixed_commands(self):
        modes = []
        commands = []
        for node in ast.walk(self.tree):
            if isinstance(node, ast.Call):
                called = ast.unparse(node.func)
                if called in ('open', 'os.fdopen'):
                    modes.append(ast.literal_eval(node.args[1]))
                if called.startswith('subprocess.') and called != 'subprocess.TimeoutExpired':
                    commands.append(called)
                if called == 'os.open':
                    flags = ast.unparse(node.args[1])
                    self.assertIn('O_RDONLY', flags)
                    self.assertIn('O_NOFOLLOW', flags)
                    self.assertNotRegex(flags, 'O_(WRONLY|RDWR|CREAT|TRUNC|APPEND)')
        self.assertEqual(set(modes), {'rb'})
        self.assertEqual(commands, ['subprocess.run'])
        values = {t.targets[0].id: ast.literal_eval(t.value) for t in self.tree.body if isinstance(t, ast.Assign) and isinstance(t.value, ast.List) and isinstance(t.targets[0], ast.Name)}
        self.assertEqual(values, {'NVIDIA_SMI': ['nvidia-smi', '--query-gpu=index,name,driver_version,memory.total,memory.used', '--format=csv'],
                                  'DATE': ['date', '--iso-8601=seconds'], 'UNAME': ['uname', '-r']})

    def test_emit_refuses_a_status_outside_the_set(self):
        wanted = [n for n in self.tree.body if getattr(n, 'name', '') == 'emit' or (isinstance(n, ast.Assign) and getattr(n.targets[0], 'id', '') == 'STATUSES')]
        space = {'sys': sys, 'json': json}
        exec(compile(ast.Module(body=wanted, type_ignores=[]), 'emit', 'exec'), space)
        self.assertEqual(set(space['STATUSES']), STATUSES)
        for row in ({'kind': 'x'}, {'kind': 'x', 'status': 'fine'}):
            with self.assertRaises(ValueError):
                space['emit'](row)

    def test_heavy_list_is_not_narrowed(self):
        heavy = [ast.literal_eval(t.value) for t in self.tree.body if isinstance(t, ast.Assign) and getattr(t.targets[0], 'id', '') == 'HEAVY'][0]
        self.assertEqual(set(heavy), {'torch', 'pytorch_lightning', 'lightning', 'h5py', 'lightning_fabric', 'hydra', 'omegaconf', 'numpy'})

    def test_real_plan_values_are_the_bound_ones(self):
        plan = runner.read_plan()
        self.assertEqual(plan['purelib_expected'], '/mnt/disk1/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/lib/python3.10/site-packages')
        self.assertEqual(plan['source_root'], '/mnt/disk1/thsxw/unitraj_av2_v1/isolation/task_E_read_acceptance_v0_10/source/UniTraj_dea7c744_worker_patch')
        self.assertTrue(all(f.startswith(plan['source_root'] + '/') for f in plan['source_files']))
        self.assertEqual(plan['site_text_files'], ['torch/version.py'])
        for name in ('nvidia-cudnn-cu12', 'nvidia-cublas-cu12', 'nvidia-cuda-runtime-cu12', 'nvidia-cuda-nvrtc-cu12'):
            self.assertIn(name, plan['packages'])
        self.assertTrue(runner.REMOTE.endswith('/envs/unitraj_cu128/bin/python -B -I -'))


if __name__ == '__main__':
    unittest.main()

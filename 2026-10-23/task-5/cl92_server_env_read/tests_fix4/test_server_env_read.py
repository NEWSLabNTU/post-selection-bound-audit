"""Fixture tests of the CL v0.92 fix4 server read tools.  Nothing here connects anywhere: ssh is always injected, and the remote script
runs only against a local temporary directory, through a conda-style interpreter layout (a real binary found by its lib landmark, no
pyvenv.cfg) so that under -S its purelib is still the fixture's own.  Interpreter flags come from the runner's REMOTE.

RemoteTests need a POSIX system and a non-root user (WSL here); RunnerTests and StaticTests run on both.  No test imports real
torch: the CL v0.89 test that did is carried over with a stand-in, under the CL v0.92 note.  CL92_TOOL_DIR points the suite at a
mutated copy for mutation_check.py."""
import ast
import contextlib
import errno
import hashlib
import io
import json
import os
import re
import shutil
import stat
import subprocess
import sys
import tempfile
import types
import unittest

HERE = os.path.dirname(os.path.abspath(__file__))
TOOL_DIR = os.environ.get('CL92_TOOL_DIR') or os.path.join(os.path.dirname(HERE), 'tool_fix4')
sys.path.insert(0, TOOL_DIR)
import run_env_read as runner  # noqa: E402

FLAGS = runner.REMOTE.split()[1:]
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
        os.makedirs(self.env + '/bin')
        shutil.copy(os.path.realpath(sys.executable), self.env + '/bin/python')
        stdlib = os.path.dirname(os.__file__)
        library = '%s/lib/%s' % (self.env, version)
        os.makedirs(library)
        for name in os.listdir(stdlib):
            if name not in ('site-packages', 'dist-packages', 'sitecustomize.py'):  # Ubuntu's own would shadow the fixture's
                os.symlink(os.path.join(stdlib, name), os.path.join(library, name))
        self.purelib = subprocess.run([self.env + '/bin/python', '-B', '-I', '-S', '-c', "import sysconfig; print(sysconfig.get_paths()['purelib'])"],
                                      stdout=subprocess.PIPE, check=True, env={}, timeout=60).stdout.decode().strip()
        assert self.purelib.startswith(self.env + '/'), self.purelib
        os.makedirs(self.purelib)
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
        done = subprocess.run([self.env + '/bin/python'] + FLAGS, input=inject + payload, stdout=subprocess.PIPE,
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
        # static only: fix4 does not test or authorize variant B, and whether it works under -S is unverified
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
        code, rows, err = self.fx.run()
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
        self.assertEqual(env['flags']['no_site'], 1, 'fix4: -S, as in CL87')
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
        done = subprocess.run([link_base + '/bin/python'] + FLAGS, input=payload, stdout=subprocess.PIPE,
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
        self.assertEqual((inside['status'], inside['is_symlink'], inside['sha256'], inside['refused']), ('unchecked', True, None, 'symlink_refused'),
                         'narrowed in fix3: an inside link used to be hashed')
        self.assertEqual(inside['link_target'], self.fx.purelib + '/real.py')
        for name in ('escape_link.py', 'escape_dir/secret.py'):
            self.assertEqual((by_name[name]['status'], by_name[name]['refused'], by_name[name]['sha256']), ('unchecked', 'symlink_refused', None))
        self.assertEqual(by_name['escape_dir/secret.py']['link_path'], self.fx.purelib + '/escape_dir', 'the link found on the way down')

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
        self.assertIn('exactly one Name', row['candidates'][0]['error'])

    def package_row(self, rows, name='numpy'):
        return [r for r in rows if r['kind'] == 'package' and r['name'] == name][0]

    def test_no_metadata_finder_is_called(self):
        inject = (b"import sys\nclass Marked:\n    find_spec = staticmethod(lambda *a, **k: None)\n"
                  b"    find_distributions = staticmethod(lambda *a, **k: sys.stderr.write('FINDER-CALLED\\n') and [])\n"
                  b"sys.meta_path.insert(0, Marked)\n")
        code, rows, err = self.fx.run(inject=inject)
        self.assertEqual(code, 0, err)
        self.assertNotIn('FINDER-CALLED', err)
        self.assertEqual(self.package_row(rows)['version'], '1.0.stand-in', 'read from the file, not from a finder')

    def test_finder_on_startup_path_cannot_supply_a_package(self):
        write(self.fx.purelib + '/planted.py', b"import sys\nclass Marked:\n    find_spec = staticmethod(lambda *a, **k: None)\n"
              b"    @staticmethod\n    def find_distributions(*a, **k):\n        sys.stderr.write('FINDER-CALLED\\n')\n        return []\nsys.meta_path.insert(0, Marked)\n")
        write(self.fx.purelib + '/planted.pth', b'import planted\n')
        code, rows, err = self.fx.run()
        self.assertEqual(code, 0, err)
        self.assertNotIn('FINDER-CALLED', err)

    def test_metadata_content_is_not_run(self):
        write(self.fx.purelib + '/numpy-1.0.stand-in.dist-info/METADATA',
              b"Name: numpy\nVersion: __import__('os').system('touch MARK')\n\nName: other\nVersion: 2\n")
        code, rows, err = self.fx.run()
        self.assertEqual(code, 0, err)
        self.assertFalse(os.path.exists(self.fx.base + '/MARK'))
        self.assertEqual(self.package_row(rows)['version'], "__import__('os').system('touch MARK')", 'only as text; the body is not headers')

    def test_duplicate_headers_are_not_resolved(self):
        write(self.fx.purelib + '/numpy-1.0.stand-in.dist-info/METADATA', b'Name: numpy\nVersion: 1.0\nVersion: 2.0\n')
        code, rows, err = self.fx.run()
        row = self.package_row(rows)
        self.assertEqual((row['status'], row['version']), ('denied', None))
        self.assertEqual(row['candidates'][0]['meta_versions'], ['1.0', '2.0'])

    def test_metadata_link_inside_ok_and_escape_refused(self):
        info = self.fx.purelib + '/numpy-1.0.stand-in.dist-info'
        write(self.fx.purelib + '/kept/METADATA', b'Name: numpy\nVersion: 3.0\n')
        os.remove(info + '/METADATA')
        os.symlink(self.fx.purelib + '/kept/METADATA', info + '/METADATA')
        code, rows, err = self.fx.run()
        row = self.package_row(rows)
        self.assertEqual((row['status'], row['version'], row['candidates'][0]['is_symlink'], row['candidates'][0]['refused']),
                         ('unchecked', None, True, 'symlink_refused'), 'narrowed in fix3: an inside link used to be read')
        outside = write(self.fx.base + '/outside/METADATA', b'Name: numpy\nVersion: OUTSIDE\n')
        os.remove(info + '/METADATA')
        os.symlink(outside, info + '/METADATA')
        code, rows, err = self.fx.run()
        row = self.package_row(rows)
        self.assertEqual((row['status'], row['version'], row['candidates'][0]['refused']), ('unchecked', None, 'symlink_refused'))
        self.assertEqual(row['candidates'][0]['link_target'], outside)
        self.assertNotIn('OUTSIDE', json.dumps(rows))

    def test_metadata_directory_link_escape_refused(self):
        write(self.fx.base + '/outside/x.dist-info/METADATA', b'Name: extra\nVersion: OUTSIDE\n')
        os.symlink(self.fx.base + '/outside/x.dist-info', self.fx.purelib + '/extra-1.0.dist-info')
        code, rows, err = self.fx.run(dict(self.fx.plan, packages=['extra']))
        row = self.package_row(rows, 'extra')
        self.assertEqual((row['status'], row['candidates'][0]['refused']), ('unchecked', 'symlink_refused'))
        self.assertNotIn('OUTSIDE', json.dumps(rows))

    def test_metadata_at_and_over_its_cap(self):
        info = self.fx.purelib + '/numpy-1.0.stand-in.dist-info/METADATA'
        head = b'Name: numpy\nVersion: 1.0\n\n'
        write(info, head + b'x' * (MIB - len(head)))
        code, rows, err = self.fx.run()
        row = self.package_row(rows)
        self.assertEqual((row['status'], row['version'], row['candidates'][0]['size']), ('ok', '1.0', MIB))
        write(info, head + b'x' * (MIB - len(head) + 1))
        code, rows, err = self.fx.run()
        row = self.package_row(rows)
        self.assertEqual((row['status'], row['version']), ('truncated', None))
        self.assertEqual((row['candidates'][0]['refused'], row['candidates'][0].get('sha256')), ('over_read_cap', None))

    def test_metadata_denied_and_missing_are_not_absent(self):
        info = self.fx.purelib + '/numpy-1.0.stand-in.dist-info'
        os.chmod(info, 0)
        code, rows, err = self.fx.run()
        os.chmod(info, 0o755)
        row = self.package_row(rows)
        self.assertEqual((row['status'], row['version']), ('denied', None))
        os.remove(info + '/METADATA')
        code, rows, err = self.fx.run()
        row = self.package_row(rows)
        self.assertEqual((row['status'], row['refused']), ('unchecked', 'entry_without_metadata_file'))

    def test_multiple_candidates_listed_none_chosen(self):
        self.fx.package('numpy', '2.0')
        code, rows, err = self.fx.run()
        row = self.package_row(rows)
        self.assertEqual((row['status'], row['version'], row['refused'], row['candidate_count']), ('unchecked', None, 'multiple_candidates', 2))
        self.assertEqual(sorted(c['version'] for c in row['candidates']), ['1.0.stand-in', '2.0'])

    def test_candidates_over_their_cap_are_truncated(self):
        for minor in range(9):
            self.fx.package('h5py', '3.%d' % minor)
        code, rows, err = self.fx.run(dict(self.fx.plan, packages=['h5py']))
        row = self.package_row(rows, 'h5py')
        self.assertEqual((row['status'], row['version'], row['candidate_count'], len(row['candidates'])), ('truncated', None, 9, 8))

    def test_unsupported_layouts_are_unknown_and_not_followed(self):
        write(self.fx.base + '/elsewhere/extra.egg-info/PKG-INFO', b'Name: extra\nVersion: OUTSIDE\n')
        write(self.fx.purelib + '/extra.egg-link', (self.fx.base + '/elsewhere\n.\n').encode())
        write(self.fx.purelib + '/second-1.0-py3.10.egg/EGG-INFO/PKG-INFO', b'Name: second\nVersion: INSIDE-EGG\n')
        code, rows, err = self.fx.run(dict(self.fx.plan, packages=['extra', 'second']))
        for name in ('extra', 'second'):
            row = self.package_row(rows, name)
            self.assertEqual((row['status'], row['version'], row['candidates'][0]['refused']), ('unchecked', None, 'unsupported_layout'))
        self.assertNotIn('OUTSIDE', json.dumps(rows))
        self.assertNotIn('INSIDE-EGG', json.dumps(rows))

    def all_links(self):
        """Every route through check_file, with a link at each kind of place.  Returns the plan, the link paths the script may lstat
        and readlink, and the targets it must never ask about."""
        fx = self.fx
        outside = fx.base + '/outside'
        for name, data in (('/a.dist-info/METADATA', b'Name: dlink\nVersion: OUTSIDE\n'), ('/METADATA', b'Name: mlink\nVersion: OUTSIDE\n'),
                           ('/dir-target/PKG-INFO', b'Name: first\nVersion: OUTSIDE\n'), ('/file-target', b'Name: second\nVersion: OUTSIDE\n'),
                           ('/PKG-INFO', b'Name: pkginfo\nVersion: OUTSIDE\n'), ('/x.pth', b'# OUTSIDE\n'), ('/site.py', b'# OUTSIDE\n'),
                           ('/sitedir/mod.py', b'# OUTSIDE\n'), ('/source.py', b'# OUTSIDE\n')):
            write(outside + name, data)
        kept = fx.purelib + '/kept'
        write(kept + '/real.py', b'# INSIDE\n')
        os.makedirs(fx.purelib + '/mlink-1.0.dist-info')
        os.makedirs(fx.purelib + '/pkginfo-1.0.egg-info')
        pairs = [(outside + '/a.dist-info', fx.purelib + '/dlink-1.0.dist-info'), (outside + '/METADATA', fx.purelib + '/mlink-1.0.dist-info/METADATA'),
                 (outside + '/dir-target', fx.purelib + '/first-1.0.egg-info'), (outside + '/file-target', fx.purelib + '/second-2.0.egg-info'),
                 (outside + '/PKG-INFO', fx.purelib + '/pkginfo-1.0.egg-info/PKG-INFO'), (outside + '/x.pth', fx.purelib + '/linked.pth'),
                 (outside + '/site.py', fx.purelib + '/final_link.py'), (outside + '/sitedir', fx.purelib + '/dir_link'),
                 (kept + '/real.py', fx.purelib + '/inner_link.py'), (kept, fx.purelib + '/inner_dir'),
                 (os.path.relpath(outside + '/site.py', fx.purelib), fx.purelib + '/rel_link.py'), ('kept/real.py', fx.purelib + '/rel_inner.py'),
                 ('chain2.py', fx.purelib + '/chain1.py'), (outside + '/site.py', fx.purelib + '/chain2.py'),
                 ('loop2.py', fx.purelib + '/loop1.py'), ('loop1.py', fx.purelib + '/loop2.py'),
                 (outside + '/source.py', fx.source_root + '/source_link.py'), (outside + '/sitedir', fx.source_root + '/source_dir')]
        for target, link in pairs:
            os.symlink(target, link)
        plan = dict(fx.plan, packages=['dlink', 'mlink', 'first', 'second', 'pkginfo'], site_text_files=[],
                    site_files=['final_link.py', 'dir_link/mod.py', 'inner_link.py', 'inner_dir/real.py', 'rel_link.py', 'rel_inner.py', 'chain1.py', 'loop1.py'],
                    source_files=[fx.source_root + '/source_link.py', fx.source_root + '/source_dir/mod.py'])
        allowed = [link for target, link in pairs if link not in (fx.purelib + '/chain2.py', fx.purelib + '/loop2.py')]
        never = [outside, kept, fx.purelib + '/chain2.py', fx.purelib + '/loop2.py']
        return plan, allowed, never

    def assert_all_refused(self, rows):
        self.assertNotIn('OUTSIDE', json.dumps(rows))
        self.assertNotIn('INSIDE', json.dumps(rows))
        for row in [r for r in rows if r['kind'] in ('site_file', 'source_file', 'startup_file')]:
            self.assertEqual((row['status'], row['refused'], row['sha256'], row['is_symlink']), ('unchecked', 'symlink_refused', None, True), row)
        for row in [r for r in rows if r['kind'] == 'package' and r['name'] != 'numpy']:
            self.assertEqual((row['status'], row['version'], row['candidates'][0]['refused']), ('unchecked', None, 'symlink_refused'), row)

    def test_every_link_route_is_refused_with_only_the_link_itself_touched(self):
        plan, allowed, never = self.all_links()
        inject = ("import builtins, os, sys\nWATCH = %r\n"
                  "def wrap(owner, name):\n    real = getattr(owner, name)\n    def inner(path, *a, **k):\n"
                  "        if isinstance(path, str) and path.startswith(WATCH):\n            sys.stderr.write('TOUCH %%s %%s\\n' %% (name, path))\n"
                  "        return real(path, *a, **k)\n    setattr(owner, name, inner)\n"
                  "for owner, name in ((os, 'stat'), (os, 'lstat'), (os, 'open'), (os, 'readlink'), (os, 'scandir'), (os, 'listdir'), (builtins, 'open')):\n    wrap(owner, name)\n"
                  % (tuple(allowed + never),)).encode()
        code, rows, err = self.fx.run(plan, inject=inject)
        self.assertEqual(code, 0, err)
        self.assert_all_refused(rows)
        touches = [line.split(' ', 2)[1:] for line in err.splitlines() if line.startswith('TOUCH')]
        self.assertTrue(touches, 'the recording must have really seen the links')
        for name, path in touches:
            self.assertIn(name, ('lstat', 'readlink'), path)
            self.assertIn(path, allowed, 'asked about a target or about something below a link')

    @unittest.skipUnless(shutil.which('strace'), 'needs strace')
    def test_no_system_call_queries_a_link_target(self):
        plan, allowed, never = self.all_links()
        trace = self.fx.base + '/trace.txt'
        marker = '/cl92-script-start'  # the interpreter's own startup comes before this and is not this script's reading
        payload = ("import os\ntry:\n    os.stat(%r)\nexcept OSError:\n    pass\n" % marker).encode() + runner.build_payload(plan, False)
        done = subprocess.run(['strace', '-f', '-qq', '-s', '4096', '-e', 'trace=%file', '-o', trace, self.fx.env + '/bin/python'] + FLAGS,
                              input=payload, stdout=subprocess.PIPE, stderr=subprocess.PIPE, cwd=self.fx.base,
                              env={'PATH': os.environ.get('PATH', '/usr/bin:/bin')}, timeout=240)
        self.assertEqual(done.returncode, 0, done.stderr)
        self.assert_all_refused([json.loads(line) for line in done.stdout.decode('ascii').splitlines()])
        with open(trace, encoding='utf-8', errors='replace') as handle:
            lines = handle.read().splitlines()
        started = [i for i, line in enumerate(lines) if marker in line]
        self.assertEqual(len(started), 1)
        script = lines[started[0] + 1:]
        calls = []
        for line in script:
            # the object of the call is its first path argument; readlink's returned target text is not an object and may name the target
            found = re.match(r'\d+\s+(\w+)\((?:AT_FDCWD, |\d+, )?"([^"]*)"', line)
            if found:
                calls.append((found.group(1), found.group(2), line))
        self.assertGreater(len(calls), 50, 'the trace must have really recorded the run')
        seen = set()
        for name, path, line in calls:
            for target in never:
                self.assertFalse(path == target or path.startswith(target + '/'), line)
            for link in allowed:
                self.assertFalse(path.startswith(link + '/'), 'asked about something below a link: ' + line)
                if path == link:
                    seen.add(link)
                    self.assertTrue(name == 'readlink' or 'AT_SYMLINK_NOFOLLOW' in line or name == 'lstat', line)
        self.assertEqual(seen, set(allowed), 'every link must have been reached, or the test proves nothing')

    def test_egg_info_link_inside_purelib_is_also_unchecked(self):
        write(self.fx.purelib + '/kept/PKG-INFO', b'Name: first\nVersion: INSIDE\n')
        os.symlink(self.fx.purelib + '/kept', self.fx.purelib + '/first-1.0.egg-info')
        code, rows, err = self.fx.run(dict(self.fx.plan, packages=['first']))
        row = self.package_row(rows, 'first')
        self.assertEqual((row['status'], row['version'], row['candidates'][0]['refused']), ('unchecked', None, 'symlink_refused'))
        self.assertNotIn('INSIDE', json.dumps(rows))

    def test_egg_info_layouts_are_read(self):
        write(self.fx.purelib + '/first-1.0-py3.10.egg-info/PKG-INFO', b'Name: first\nVersion: 1.0\n')
        write(self.fx.purelib + '/second-2.0-py3.10.egg-info', b'Name: second\nVersion: 2.0\n')
        code, rows, err = self.fx.run(dict(self.fx.plan, packages=['first', 'second']))
        self.assertEqual(self.package_row(rows, 'first')['version'], '1.0')
        self.assertEqual(self.package_row(rows, 'second')['version'], '2.0')

    def test_name_matching_is_exact_and_normalized(self):
        write(self.fx.purelib + '/torch_scatter-2.1.dist-info/METADATA', b'Name: torch-scatter\nVersion: 2.1\n')
        write(self.fx.purelib + '/PyYAML-6.0.dist-info/METADATA', b'Name: PyYAML\nVersion: 6.0\n')
        write(self.fx.purelib + '/lightning_fabric-2.0.dist-info/METADATA', b'Name: lightning-fabric\nVersion: 2.0\n')
        write(self.fx.purelib + '/wrong-1.0.dist-info/METADATA', b'Name: other\nVersion: 1.0\n')
        code, rows, err = self.fx.run(dict(self.fx.plan, packages=['torch', 'torch-scatter', 'pyyaml', 'lightning', 'wrong']))
        self.assertEqual(self.package_row(rows, 'torch')['status'], 'absent', 'torch_scatter is not torch')
        self.assertEqual(self.package_row(rows, 'torch-scatter')['version'], '2.1')
        self.assertEqual(self.package_row(rows, 'pyyaml')['version'], '6.0')
        self.assertEqual(self.package_row(rows, 'lightning')['status'], 'absent', 'lightning_fabric is not lightning')
        wrong = self.package_row(rows, 'wrong')
        self.assertEqual((wrong['status'], wrong['version']), ('unchecked', None))

    def test_startup_files_stop_at_64(self):
        for number in range(65):
            write(self.fx.purelib + '/p%02d.pth' % number, b'# clue\n')
        code, rows, err = self.fx.run()
        self.assertEqual(code, 0, err)
        scan = one(rows, 'purelib_scan')
        self.assertEqual((scan['status'], scan['complete'], scan['startup_file_count'], len(scan['startup_files'])), ('truncated', False, 65, 64))
        self.assertIn('does not prove', scan['note'])
        self.assertEqual(len([r for r in rows if r['kind'] == 'startup_file']), 64)

    def test_startup_scan_takes_named_files_only_with_4_kib_head(self):
        write(self.fx.purelib + '/big.pth', b'#' * 5000)
        write(self.fx.purelib + '/sitecustomize.py', b'# site\n')
        write(self.fx.purelib + '/usercustomize.py', b'# user\n')
        write(self.fx.purelib + '/other_customize.py', b'NOT-NAMED\n')
        code, rows, err = self.fx.run()
        by_name = {os.path.basename(r['path']): r for r in rows if r['kind'] == 'startup_file'}
        self.assertEqual(set(by_name), {'big.pth', 'sitecustomize.py', 'usercustomize.py'})
        self.assertEqual((by_name['big.pth']['status'], len(by_name['big.pth']['text'])), ('truncated', 4096))
        self.assertEqual(by_name['big.pth']['sha256'], hashlib.sha256(b'#' * 5000).hexdigest(), 'the whole file was read, so its SHA stands')
        self.assertNotIn('NOT-NAMED', json.dumps(rows))

    def test_startup_file_link_escape_refused(self):
        outside = write(self.fx.base + '/outside/x.pth', b'SECRET\n')
        os.symlink(outside, self.fx.purelib + '/linked.pth')
        code, rows, err = self.fx.run()
        row = one(rows, 'startup_file')
        self.assertEqual((row['status'], row['refused'], row['text']), ('unchecked', 'symlink_refused', None))
        self.assertNotIn('SECRET', json.dumps(rows))

    def test_package_outside_purelib_is_not_reported_ok(self):
        # under -S the .pth is not processed: its text is still a clue, and the search stays on the verified purelib
        other = self.fx.base + '/elsewhere'
        write(other + '/extra-1.0.dist-info/METADATA', b'Name: extra\nVersion: 1.0\n')
        write(self.fx.purelib + '/add_elsewhere.pth', (other + '\n').encode())
        code, rows, err = self.fx.run(dict(self.fx.plan, packages=['extra']))
        self.assertEqual(code, 0, err)
        self.assertEqual(one(rows, 'package')['status'], 'absent')
        self.assertNotIn(other, one(rows, 'env')['sys_path'])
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
            self.assertEqual(one(rows, 'env')['heavy_modules_at_script_start'], [name], 'present before main, so the start row says so')

    def test_pth_import_line_is_read_as_text_and_not_run(self):
        write(self.fx.purelib + '/torch/__init__.py', b'')
        write(self.fx.purelib + '/startup_import.pth', b'import torch\n')
        code, rows, err = self.fx.run()
        self.assertEqual(code, 0, err)
        self.assertEqual(one(rows, 'env')['heavy_modules_at_script_start'], [])
        self.assertEqual(one(rows, 'startup_file')['text'], 'import torch\n')
        self.assertEqual(rows[-1]['heavy_modules_imported'], [])

    def staged_trace(self, plan, flags=None):
        """One whole-process strace, split where the interpreter first reads the script from stdin: before is startup, after is script."""
        trace = self.fx.base + '/trace.txt'
        done = subprocess.run(['strace', '-f', '-qq', '-s', '4096', '-e', 'trace=%file,read', '-o', trace, self.fx.env + '/bin/python'] + (flags or FLAGS),
                              input=runner.build_payload(plan, False), stdout=subprocess.PIPE, stderr=subprocess.PIPE, cwd=self.fx.base,
                              env={'PATH': os.environ.get('PATH', '/usr/bin:/bin')}, timeout=240)
        with open(trace, encoding='utf-8', errors='replace') as handle:
            lines = handle.read().splitlines()
        first = [i for i, line in enumerate(lines) if re.match(r'\d+\s+read\(0, ', line)]
        self.assertTrue(first, 'no read of the script from stdin in the trace')

        def objects(part):
            calls = []
            for line in part:
                found = re.match(r'\d+\s+(\w+)\((?:AT_FDCWD, )?"([^"]*)"', line)
                if found:
                    calls.append((found.group(1), found.group(2), line))
            return calls
        return done, objects(lines[:first[0]]), objects(lines[first[0]:])

    def startup_traps(self, make_file):
        """Harmless sentinels: each makes an empty file if its code ever runs.  make_file places the startup file, plain or as a link."""
        marks = {name: self.fx.base + '/ran-' + name for name in ('pth', 'sitecustomize', 'usercustomize')}
        code = {name: ('import os; open(%r, "w").close()\n' % mark).encode() for name, mark in marks.items()}
        make_file('trap.pth', code['pth'])
        make_file('sitecustomize.py', code['sitecustomize'])
        make_file('usercustomize.py', code['usercustomize'])
        return marks, dict(self.fx.plan, packages=[], site_files=[], site_text_files=[])

    def without_s(self):
        return [flag for flag in FLAGS if flag != '-S']

    @unittest.skipUnless(shutil.which('strace'), 'needs strace')
    def test_plain_startup_files_are_not_run_at_startup_and_read_as_text_in_the_script(self):
        marks, plan = self.startup_traps(lambda name, data: write(self.fx.purelib + '/' + name, data))
        done, startup, script = self.staged_trace(plan)
        self.assertEqual(done.returncode, 0, done.stderr)
        self.assertEqual([path for path in marks.values() if os.path.exists(path)], [], 'no sentinel may have run')
        self.assertEqual([line for _name, path, line in startup if path.startswith(self.fx.purelib)], [], 'startup does not look in purelib at all')
        rows = [json.loads(line) for line in done.stdout.decode('ascii').splitlines()]
        self.assertEqual(one(rows, 'env')['flags']['no_site'], 1)
        files = {os.path.basename(r['path']): r for r in rows if r['kind'] == 'startup_file'}
        self.assertEqual(set(files), {'trap.pth', 'sitecustomize.py', 'usercustomize.py'})
        for name, row in files.items():
            self.assertEqual(row['status'], 'ok', name)
            self.assertEqual(row['sha256'], sha_file(self.fx.purelib + '/' + name))
            self.assertIn('open(', row['text'], 'the text is reported')
            opened = [line for call, path, line in script if path == self.fx.purelib + '/' + name and call == 'openat']
            self.assertEqual(len(opened), 1, opened)
            self.assertIn('O_NOFOLLOW', opened[0])

    @unittest.skipUnless(shutil.which('strace'), 'needs strace')
    def test_linked_startup_files_are_never_opened_in_either_phase(self):
        outside = self.fx.base + '/outside'

        def linked(name, data):
            target = write(outside + '/' + name, data)
            os.symlink(target, self.fx.purelib + '/' + name)
        marks, plan = self.startup_traps(linked)
        done, startup, script = self.staged_trace(plan)
        self.assertEqual(done.returncode, 0, done.stderr)
        self.assertEqual([path for path in marks.values() if os.path.exists(path)], [], 'no sentinel may have run')
        links = {self.fx.purelib + '/' + name for name in ('trap.pth', 'sitecustomize.py', 'usercustomize.py')}
        for call, path, line in startup:
            self.assertNotIn(path, links, line)
            self.assertFalse(path.startswith(outside), line)
        seen = set()
        for call, path, line in script:
            self.assertFalse(path.startswith(outside), line)
            if path in links:
                seen.add(path)
                self.assertTrue(call == 'readlink' or 'AT_SYMLINK_NOFOLLOW' in line, 'only the link itself: ' + line)
        self.assertEqual(seen, links, 'every link must have been reached')
        rows = [json.loads(line) for line in done.stdout.decode('ascii').splitlines()]
        for row in [r for r in rows if r['kind'] == 'startup_file']:
            self.assertEqual((row['status'], row['refused'], row['text'], row['sha256']), ('unchecked', 'symlink_refused', None, None))

    def test_sentinels_really_run_without_s(self):
        # the control: without -S the same traps do fire, so their silence under -S means something
        marks, plan = self.startup_traps(lambda name, data: write(self.fx.purelib + '/' + name, data))
        done = subprocess.run([self.fx.env + '/bin/python'] + self.without_s(), input=runner.build_payload(plan, False), stdout=subprocess.PIPE, stderr=subprocess.PIPE,
                              cwd=self.fx.base, env={'PATH': os.environ.get('PATH', '/usr/bin:/bin')}, timeout=240)
        self.assertEqual(done.returncode, 0, done.stderr)
        self.assertTrue(os.path.exists(marks['pth']), 'a .pth import line runs when site is on')
        self.assertTrue(os.path.exists(marks['sitecustomize']), 'sitecustomize runs when site is on')

    def test_stdlib_calls_import_no_heavy_module(self):
        # real empty-named stand-ins, made importable by hand since -S leaves purelib off sys.path: if any stdlib call imported numpy etc. it would land here and exit 4
        for name in ('numpy', 'h5py', 'hydra', 'omegaconf', 'lightning', 'lightning_fabric', 'pytorch_lightning'):
            write(self.fx.purelib + '/%s/__init__.py' % name, b'')
        write(self.fx.purelib + '/torch/__init__.py', b'')
        code, rows, err = self.fx.run(inject=('import sys\nsys.path.insert(0, %r)\n' % self.fx.purelib).encode())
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


@unittest.skipUnless(POSIX, 'needs POSIX and a non-root user')
class ReadCappedTests(unittest.TestCase):
    """The read_capped function itself, with every read request recorded, so over-reading shows and growth can be staged."""

    def setUp(self):
        with open(os.path.join(TOOL_DIR, 'remote_env_read.py'), encoding='utf-8') as handle:
            tree = ast.parse(handle.read())
        wanted = [n for n in tree.body if getattr(n, 'name', '') == 'read_capped' or (isinstance(n, ast.Assign) and getattr(n.targets[0], 'id', '') == 'HASH_CAP')]
        self.requested = []
        self.during = None
        self.fdopen_kwargs = {}
        outer = self

        class Recording:
            def __init__(self, raw):
                self.raw = raw

            def __enter__(self):
                return self

            def __exit__(self, *exc):
                self.raw.close()

            def fileno(self):
                return self.raw.fileno()

            def read(self, size):
                outer.requested.append(size)
                data = self.raw.read(size)
                if outer.during:
                    action, outer.during = outer.during, None
                    action()
                return data

        def fdopen(fd, mode, **kwargs):
            self.fdopen_kwargs = kwargs
            return Recording(os.fdopen(fd, mode, **kwargs))

        proxy = types.SimpleNamespace(open=os.open, fdopen=fdopen, fstat=os.fstat, O_RDONLY=os.O_RDONLY, O_NOFOLLOW=os.O_NOFOLLOW)
        self.space = {'hashlib': hashlib, 'os': proxy}
        exec(compile(ast.Module(body=wanted, type_ignores=[]), 'read_capped', 'exec'), self.space)
        self.tmp = tempfile.TemporaryDirectory(prefix='cl92rc', dir='/tmp')
        self.path = self.tmp.name + '/f.bin'

    def tearDown(self):
        self.tmp.cleanup()

    def read(self, data, keep=0, cap=10):
        with open(self.path, 'wb') as handle:
            handle.write(data)
        return self.space['read_capped'](self.path, keep, cap)

    def test_exactly_at_cap_is_complete(self):
        got = self.read(b'0123456789', keep=4)
        self.assertEqual((got['complete'], got['bytes_read'], got['head']), (True, 10, b'0123'))
        self.assertEqual(got['sha256'], hashlib.sha256(b'0123456789').hexdigest())
        self.assertEqual(sum(self.requested), 10, 'no probing read past the cap')

    def test_one_past_cap_has_no_sha_and_no_extra_read(self):
        got = self.read(b'0123456789X')
        self.assertEqual((got['complete'], got['sha256'], got['bytes_read'], got['size_at_open']), (False, None, 10, 11))
        self.assertEqual(sum(self.requested), 10, 'the cap is a hard cap on what is asked for')

    def test_real_16_mib_cap_is_hard(self):
        with open(self.path, 'wb') as handle:
            handle.truncate(16 * MIB + 5)
        got = self.space['read_capped'](self.path, 0)
        self.assertEqual((got['complete'], got['sha256'], got['bytes_read']), (False, None, 16 * MIB))
        self.assertEqual(sum(self.requested), 16 * MIB, 'not one block more at the boundary')

    def test_unbuffered_so_the_system_call_stays_within_the_cap(self):
        self.read(b'0123')
        self.assertEqual(self.fdopen_kwargs.get('buffering'), 0)

    def test_growth_during_read_is_incomplete(self):
        def grow():
            with open(self.path, 'ab') as handle:
                handle.write(b'MORE')
        self.during = grow
        got = self.read(b'0123')
        self.assertEqual((got['complete'], got['sha256'], got['size_at_open'], got['size_after']), (False, None, 4, 8))

    def test_growth_past_cap_during_read_is_incomplete(self):
        def grow():
            with open(self.path, 'ab') as handle:
                handle.write(b'x' * 20)
        self.during = grow
        got = self.read(b'0123')
        self.assertEqual((got['complete'], got['sha256']), (False, None))
        self.assertLessEqual(sum(self.requested), 10 + 10)
        self.assertLessEqual(got['bytes_read'], 10)

    def test_shrink_during_read_is_incomplete(self):
        def shrink():
            os.truncate(self.path, 2)
        self.during = shrink
        got = self.read(b'0123')
        self.assertEqual((got['complete'], got['sha256']), (False, None))

    def test_incomplete_read_is_truncated_in_the_rows(self):
        with open(os.path.join(TOOL_DIR, 'remote_env_read.py'), encoding='utf-8') as handle:
            tree = ast.parse(handle.read())
        wanted = [n for n in tree.body if getattr(n, 'name', '') in ('hash_listed', 'read_text_file', 'read_fields')]
        rows = []
        partial = {'sha256': None, 'head': b'ab', 'bytes_read': 2, 'complete': False, 'size_at_open': 2, 'size_after': 9}
        space = {'emit': rows.append, 'check_file': lambda base, full: ({}, full), 'read_capped': lambda *args: partial, 'failure': None}
        exec(compile(ast.Module(body=wanted, type_ignores=[]), 'rows', 'exec'), space)
        space['hash_listed']('site_file', '/base', None, ['/base/a'])
        space['read_text_file']('site_text_file', '/base', None, '/base/a', 100)
        for row in rows:
            self.assertEqual((row['status'], row['sha256'], row['complete'], row['size_after']), ('truncated', None, False, 9), row['kind'])

    def test_empty_file_is_complete(self):
        got = self.read(b'')
        self.assertEqual((got['complete'], got['sha256']), (True, hashlib.sha256(b'').hexdigest()))


@unittest.skipUnless(POSIX, 'needs POSIX and a non-root user')
class CheckFileTests(unittest.TestCase):
    """check_file itself, with each file system call recorded: the text checks must come first and the walk must go down from base."""

    def setUp(self):
        with open(os.path.join(TOOL_DIR, 'remote_env_read.py'), encoding='utf-8') as handle:
            tree = ast.parse(handle.read())
        names = ('check_file', 'failure')
        wanted = [n for n in tree.body if getattr(n, 'name', '') in names or (isinstance(n, ast.Assign) and getattr(n.targets[0], 'id', '') == 'HASH_CAP')]
        self.calls = []

        def recorded(name, real):
            def inner(path, *args, **kwargs):
                self.calls.append((name, path))
                return real(path, *args, **kwargs)
            return inner

        path_proxy = types.SimpleNamespace(normpath=os.path.normpath, join=os.path.join, realpath=recorded('realpath', os.path.realpath),
                                           islink=recorded('islink', os.path.islink), exists=recorded('exists', os.path.exists))
        proxy = types.SimpleNamespace(path=path_proxy, lstat=recorded('lstat', os.lstat), stat=recorded('stat', os.stat), readlink=recorded('readlink', os.readlink))
        self.space = {'os': proxy, 'stat': stat, 'errno': errno}
        exec(compile(ast.Module(body=wanted, type_ignores=[]), 'check_file', 'exec'), self.space)
        self.tmp = tempfile.TemporaryDirectory(prefix='cl92cf', dir='/tmp')
        self.base = self.tmp.name + '/base'
        write(self.base + '/d/e/f.py', b'ok\n')

    def tearDown(self):
        self.tmp.cleanup()

    def check(self, full, cap=100):
        self.calls = []
        return self.space['check_file'](self.base, full, cap)

    def test_walk_goes_down_from_base_one_lstat_per_level(self):
        fields, path = self.check(self.base + '/d/e/f.py')
        self.assertEqual(path, self.base + '/d/e/f.py')
        self.assertEqual((fields['is_symlink'], fields['size']), (False, 3))
        self.assertEqual(self.calls, [('lstat', self.base + '/d'), ('lstat', self.base + '/d/e'), ('lstat', self.base + '/d/e/f.py')])

    def test_dotdot_is_refused_before_any_file_system_call(self):
        for full in (self.base + '/d/../d/e/f.py', self.base + '/../base/d/e/f.py', self.base + '/d/..', self.base + '/../outside/x'):
            fields, path = self.check(full)
            self.assertEqual((path, fields['status'], fields['refused']), (None, 'unchecked', 'dotdot_in_path'), full)
            self.assertEqual(self.calls, [], 'normalization must not erase it first')

    def test_base_is_matched_by_whole_components(self):
        write(self.base + '-other/f.py', b'sibling\n')
        for full in (self.base + '-other/f.py', self.base, self.tmp.name + '/f.py', '/etc/passwd'):
            fields, path = self.check(full)
            self.assertEqual((path, fields['status'], fields['refused']), (None, 'unchecked', 'outside_verified_base'), full)
            self.assertEqual(self.calls, [])

    def test_intermediate_link_stops_the_walk(self):
        os.symlink(self.tmp.name + '/outside', self.base + '/d/link')
        fields, path = self.check(self.base + '/d/link/below/f.py')
        self.assertEqual((path, fields['status'], fields['refused'], fields['link_path'], fields['link_target']),
                         (None, 'unchecked', 'symlink_refused', self.base + '/d/link', self.tmp.name + '/outside'))
        self.assertEqual(self.calls, [('lstat', self.base + '/d'), ('lstat', self.base + '/d/link'), ('readlink', self.base + '/d/link')])

    def test_final_link_kinds_are_all_refused_alike(self):
        targets = {'internal': self.base + '/d/e/f.py', 'external': self.tmp.name + '/outside', 'relative': 'd/e/f.py', 'chain': 'internal', 'dangling': 'no/such', 'self': 'self'}
        for name, target in targets.items():
            os.symlink(target, self.base + '/' + name)
        for name, target in targets.items():
            full = self.base + '/' + name
            fields, path = self.check(full)
            self.assertEqual((path, fields['status'], fields['refused'], fields['link_target'], fields['is_symlink']), (None, 'unchecked', 'symlink_refused', target, True), name)
            self.assertEqual(self.calls, [('lstat', full), ('readlink', full)], name)

    def test_absent_denied_and_kinds_keep_their_status(self):
        fields, path = self.check(self.base + '/d/none/f.py')
        self.assertEqual((path, fields['status'], fields['failed_component']), (None, 'absent', self.base + '/d/none'))
        fields, path = self.check(self.base + '/d/e/f.py/under')
        self.assertEqual((path, fields['refused'], fields['failed_component']), (None, 'component_not_directory', self.base + '/d/e/f.py'))
        fields, path = self.check(self.base + '/d/e')
        self.assertEqual((path, fields['refused']), (None, 'not_a_regular_file'))
        os.chmod(self.base + '/d', 0)
        try:
            fields, path = self.check(self.base + '/d/e/f.py')
            self.assertEqual((path, fields['status']), (None, 'denied'))
        finally:
            os.chmod(self.base + '/d', 0o755)

    def test_size_is_checked_only_after_the_walk(self):
        fields, path = self.check(self.base + '/d/e/f.py', cap=2)
        self.assertEqual((path, fields['status'], fields['refused'], fields['size']), (None, 'truncated', 'over_read_cap', 3))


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
        self.assertTrue(argv[-1].endswith('python -B -I -S -'))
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
        original, bound = runner.build_payload, runner.BOUND_STDIN
        runner.build_payload = lambda plan, allow: b'something else'
        runner.BOUND_STDIN = dict(bound, metadata=hashlib.sha256(b'something else').hexdigest())  # so only the file comparison can refuse
        try:
            code, payload = self.run_tool('--confirmed', 'ok')
        finally:
            runner.build_payload, runner.BOUND_STDIN = original, bound
        self.assertEqual((code, payload['status']), (3, 'REFUSED'))
        self.assertIn('differs from the rebuilt payload', payload['why'])
        self.assertEqual(self.calls, [])
        self.assertEqual(os.listdir(self.tmp.name), [])

    def test_stdin_sha_not_bound_in_runner_is_refused(self):
        original = runner.BOUND_STDIN
        runner.BOUND_STDIN = dict(original, metadata='0' * 64)
        try:
            code, payload = self.run_tool('--confirmed', 'ok')
        finally:
            runner.BOUND_STDIN = original
        self.assertEqual((code, payload['status']), (3, 'REFUSED'))
        self.assertEqual(self.calls, [])
        self.assertEqual(os.listdir(self.tmp.name), [])

    def test_runner_binds_both_stdin_shas(self):
        shas = runner.expected_shas()
        for variant, (name, _allow) in runner.VARIANTS.items():
            self.assertEqual(runner.BOUND_STDIN[variant], shas[name])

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
                         'os.chmod', 'os.chown', 'os.utime', 'os.truncate', 'os.kill', 'signal.', 'platform.', 'socket', 'sudo',
                         'importlib', 'distributions', 'meta_path', 'eval(', 'exec(', 'realpath', 'os.path.islink', 'os.path.isdir', 'os.path.exists', 'os.stat('):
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
        self.assertEqual(runner.REMOTE, '/mnt/disk1/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python -B -I -S -')

    def test_only_the_runner_changed_from_fix3(self):
        if os.environ.get('CL92_TOOL_DIR'):
            self.skipTest('a mutated copy is meant to differ')
        fix3 = os.path.join(os.path.dirname(TOOL_DIR), 'tool_fix3')
        for name in ('remote_env_read.py', 'READ_PLAN.json', 'stdin_metadata_only.py', 'stdin_import_torch.py'):
            self.assertEqual(sha_file(os.path.join(TOOL_DIR, name)), sha_file(os.path.join(fix3, name)), name)
        self.assertEqual(sha_file(os.path.join(TOOL_DIR, 'stdin_metadata_only.py')), 'b3c2912b4b62863201d8bb75b9794f2f883c7d174f50f7faead9301f4764a30b')


if __name__ == '__main__':
    unittest.main()

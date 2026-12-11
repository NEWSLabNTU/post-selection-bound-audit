"""CL125 B local tests of the formal tools for 241 (nothing touches a server).  Copied from CL123 formal_139/tests/test_formal_139.py
(d6200b4a...) and rewritten the same way for 241:
1 make_formal_payload_241: each of the three rulings (and the lineage SHA) missing or malformed is refused; a complete call writes the set;
  h5_stat_241.txt missing / out of order / sizes not those of 139 is refused; output paths are on /home and carry no dev/val segment.
2 the start script, through a fake ssh (a local `bash -s` fed the script on stdin) and fake nvidia-smi / df / ps / setsid / python that
  each read their whole stdin first: a script with one child left reading the SSH stream would lose its own tail and never print '=== end'.
  It reaches '=== end' and starts the (fake) job on GPU1, or on GPU0 when GPU1 is busy (with GPU0's payload); both busy, a bus mismatch,
  target directory present, space low, verify not 40/40 each STOP before any write.  Reverse control: one `< /dev/null` removed -> no end.
3 run_formal_241 refuses without EXPECTED_START_SHA; with it (test only) it runs the fake ssh once into a one-shot evidence folder.
4 job_formal_local (unchanged from CL123): numpy seed state without numpy; the D2-dependent event check; frozen_roots reproduces CL107.
Run: python -B -m unittest discover -s formal_241/tests -v   (needs Git Bash's bash; numpy for item 4)"""
import ast
import hashlib
import io
import json
import os
import shutil
import subprocess
import sys
import tempfile
import unittest
from contextlib import redirect_stdout
from unittest import mock

HERE = os.path.dirname(os.path.abspath(__file__))
FORMAL = os.path.dirname(HERE)
sys.path.insert(0, FORMAL)
import make_formal_payload_241 as mk  # noqa: E402
import run_formal_241 as runner  # noqa: E402
import run_formal_status_241 as status_runner  # noqa: E402

BASH = os.environ.get('BASH_EXE') or r'C:\Program Files\Git\usr\bin\bash.exe'  # not Git\bin\bash.exe: that launcher puts /usr/bin ahead of the fakes
TEST_LINEAGE = 'ab' * 32  # a test value only: the real one is the user's ruling (seed-1 RUN_LINEAGE SHA)
G1, G0 = '00000000:04:00.0', '00000000:02:00.0'
GOOD = ['--data-order-seed', '20261007', '--cpu-numerics-env', 'null', '--gpu-bus', G1 + ',' + G0, '--first-seed-lineage-sha256', TEST_LINEAGE]
H5_STAT_139 = open(mk.H5_STAT_139, encoding='utf-8').read()
FAKES = {
    'nvidia-smi': r'''#!/usr/bin/env bash
cat > /dev/null
id=""; for a in "$@"; do case "$a" in --id=*) id=${a#--id=};; esac; done
case "$*" in
  *pci.bus_id*noheader*) if [ "$id" = 1 ]; then echo "${FAKE_BUS1:-00000000:04:00.0}"; else echo "${FAKE_BUS0:-00000000:02:00.0}"; fi;;
  *memory.used*noheader*) if [ "$id" = 1 ]; then echo "${FAKE_USED1:-2}"; else echo "${FAKE_USED0:-2}"; fi;;
  *--query-gpu=uuid*) echo "GPU-fake$id";;
  *query-compute-apps=gpu_uuid*noheader*) [ -n "${FAKE_APPS1:-}" ] && echo "GPU-fake1"; [ -n "${FAKE_APPS0:-}" ] && echo "GPU-fake0"; true;;
  *) echo "fake nvidia-smi table";;
esac
exit 0
''',
    'df': r'''#!/usr/bin/env bash
cat > /dev/null
case "$*" in
  *--output=avail*) echo "Avail"; echo "${FAKE_AVAIL:-5500000000000}";;
  *) echo "Filesystem 1B-blocks Used Available"; echo "fake 1 1 ${FAKE_AVAIL:-5500000000000}";;
esac
''',
    'ps': '#!/usr/bin/env bash\ncat > /dev/null\necho "  1 1 1 00:01 S fake job_formal_local.py"\n',
    'setsid': '#!/usr/bin/env bash\nexec "$@"\n',
    'fakepython': '#!/usr/bin/env bash\ncat > /dev/null\necho "{\\"section\\": \\"job_start\\", \\"fake\\": true, \\"args\\": \\"$*\\"}"\n',
    'ssh': '#!/usr/bin/env bash\n# fake ssh: ignores every option and the host, runs the remote command locally (bash -s reads the script from stdin)\nexec bash --noprofile --norc -s\n',
}


def msys(path):
    """A Windows path as Git Bash sees it."""
    p = os.path.abspath(path).replace('\\', '/')
    return '/' + p[0].lower() + p[2:] if len(p) > 1 and p[1] == ':' else p


def sha(data):
    return hashlib.sha256(data).hexdigest()


def make(argv):
    with redirect_stdout(io.StringIO()):
        return mk.main(argv)


class MakerTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.mkdtemp(prefix='cl125m')
        self.stat = os.path.join(self.tmp, 'h5_stat_241.txt')
        with open(self.stat, 'w', newline='\n', encoding='utf-8') as handle:
            handle.write(H5_STAT_139.replace(' 179', ' 189'))  # same sizes, other mtimes (241 may differ in mtime only)
        self.patch = mock.patch.object(mk, 'H5_STAT', self.stat)
        self.patch.start()

    def tearDown(self):
        self.patch.stop()
        shutil.rmtree(self.tmp)

    def test_each_ruling_missing_is_refused(self):
        pairs = [GOOD[i:i + 2] for i in range(0, len(GOOD), 2)]
        for k in range(len(pairs)):
            argv = [x for j, p in enumerate(pairs) if j != k for x in p]
            with self.assertRaises(SystemExit) as caught, mock.patch('sys.stderr', io.StringIO()):
                mk.parse_args(argv)
            self.assertNotEqual(caught.exception.code, 0, pairs[k])

    def test_malformed_rulings_are_refused(self):
        for bad in (['--data-order-seed', '20261008'], ['--gpu-bus', '00000000:01:00.0'], ['--gpu-bus', G0 + ',' + G1], ['--gpu-bus', G1 + ',' + G1],
                    ['--gpu-bus', ''], ['--gpu-bus', G1 + ','], ['--first-seed-lineage-sha256', 'xyz'],
                    ['--cpu-numerics-env', '{"OMP_NUM_THREADS": "1"}'], ['--cpu-numerics-env', '{"ATEN_CPU_CAPABILITY": "avx512_vnni"}'],
                    ['--cpu-numerics-env', 'avx2'], ['--cpu-numerics-env', '{"MKL_CBWR": "COMPATIBLE"}', '--entry-revision', 'rev11']):
            argv = list(GOOD)
            for i in range(0, len(bad), 2):
                if bad[i] in argv:
                    argv[argv.index(bad[i]) + 1] = bad[i + 1]
                else:
                    argv += bad[i:i + 2]
            with self.assertRaises(SystemExit) as caught, mock.patch('sys.stderr', io.StringIO()):
                mk.parse_args(argv)
            self.assertIn('REFUSED', str(caught.exception.code), bad)

    def test_single_card_rulings_are_accepted(self):
        self.assertEqual(mk.parse_args(GOOD[:5] + [G1] + GOOD[6:]).buses, [G1])
        self.assertEqual(mk.parse_args(GOOD[:5] + [G0] + GOOD[6:]).buses, [G0])

    def test_output_paths_on_home_without_dev_val(self):
        for path in (mk.DDIR, mk.WD):
            self.assertTrue(path.startswith('/home/thsxw/'))
            self.assertFalse(set(path.strip('/').split('/')) & {'dev', 'val', 'validation'})
        self.assertTrue(mk.P.startswith('/mnt/evo/'))
        with mock.patch.object(mk, 'WD', '/home/thsxw/val/x'):
            with self.assertRaises(SystemExit):
                mk.check_paths()
        with mock.patch.object(mk, 'WD', '/mnt/evo/thsxw/runtime/x'):
            with self.assertRaises(SystemExit):
                mk.check_paths()

    def test_h5_stat_problems_are_refused(self):
        args = mk.parse_args(GOOD)
        os.remove(self.stat)
        with self.assertRaises(SystemExit) as c:
            mk.build(args)
        self.assertIn('missing', str(c.exception.code))
        lines = H5_STAT_139.splitlines(True)
        with open(self.stat, 'w', newline='\n') as handle:
            handle.write(''.join(lines[1:] + lines[:1]))
        with self.assertRaises(SystemExit) as c:
            mk.build(args)
        self.assertIn('in order', str(c.exception.code))
        with open(self.stat, 'w', newline='\n') as handle:
            handle.write(''.join(['1 ' + lines[0].split(' ', 1)[1]] + lines[1:]))
        with self.assertRaises(SystemExit) as c:
            mk.build(args)
        self.assertIn('differ from 139', str(c.exception.code))

    def test_complete_call_writes_the_set(self):
        out_root = os.path.join(self.tmp, 'out')
        self.assertEqual(make(GOOD + ['--out-root', out_root]), 0)
        out = os.path.join(out_root, mk.RUN_ID)
        self.assertEqual(sorted(os.listdir(out)), ['MADE.json', 'formal_application.json', 'frozen_roots.json', 'job.00000000_02_00.0.json', 'job.00000000_04_00.0.json',
                                                   'job_payload.00000000_02_00.0.json', 'job_payload.00000000_04_00.0.json', 'start_241.sh'])
        for bus, vis in ((G1, '1'), (G0, '0')):
            payload = json.load(open(os.path.join(out, 'job_payload.%s.json' % bus.replace(':', '_')), encoding='utf-8'))
            self.assertEqual(payload['entry_revision'], 'rev11')
            self.assertEqual(payload['rulings'], {'data_order_seed': 20261007, 'cpu_numerics_env': None, 'gpu_bus_id': bus, 'gpu_bus_allowed': [G1, G0],
                                                  'first_seed_lineage_sha256': TEST_LINEAGE, 'entry_revision': 'rev11'})
            c = payload['common']
            self.assertEqual((c['seed'], c['data_order_seed'], c['gpu_bus_id'], c['local_budget'], c['write_domain']),
                             (20261007, 20261007, bus, {'quota_bytes': mk.QUOTA, 'free_floor_bytes': mk.FLOOR}, mk.WD))
            self.assertEqual(c['first_seed_lineage_sha256'], TEST_LINEAGE)
            self.assertNotIn('cpu_numerics_env', c)
            self.assertEqual(payload['runs'][0]['env']['CUDA_VISIBLE_DEVICES'], vis)
            self.assertEqual(payload['runs'][0]['env']['CUDA_DEVICE_ORDER'], 'PCI_BUS_ID')
            self.assertEqual((payload['gpu_target']['bus_id'], payload['gpu_target']['visible']), (bus, vis))
            self.assertEqual((payload['host'], payload['hostname'], payload['interpreter']), ('10.4.42.241', 'newslab-server-241', mk.PY))
            self.assertTrue(c['cache_path'].startswith('/mnt/evo/thsxw/unitraj_av2_v1'))
            self.assertNotIn('${', json.dumps(payload))
            self.assertNotIn('/mnt/wd', json.dumps(payload))
            job = json.load(open(os.path.join(out, 'job.%s.json' % bus.replace(':', '_')), encoding='utf-8'))
            self.assertEqual(job['job_payload_sha256'], sha(open(os.path.join(out, 'job_payload.%s.json' % bus.replace(':', '_')), 'rb').read()))
        made = json.load(open(os.path.join(out, 'MADE.json'), encoding='utf-8'))
        self.assertEqual(made['h5_stat_241_sha256'], sha(open(self.stat, 'rb').read()))
        self.assertEqual(make(GOOD[:3] + ['{"ATEN_CPU_CAPABILITY": "avx2"}'] + GOOD[4:5] + [G1] + GOOD[6:] + ['--out-root', os.path.join(self.tmp, 'b')]), 0)
        p12 = json.load(open(os.path.join(self.tmp, 'b', mk.RUN_ID, 'job_payload.00000000_04_00.0.json'), encoding='utf-8'))
        self.assertEqual((p12['entry_revision'], p12['common']['cpu_numerics_env']), ('rev12', {'ATEN_CPU_CAPABILITY': 'avx2'}))
        self.assertIn('cpu_numerics_env', p12['template']['fields'])
        self.assertFalse(os.path.exists(os.path.join(self.tmp, 'b', mk.RUN_ID, 'job_payload.00000000_02_00.0.json')))
        with self.assertRaises(FileExistsError):
            make(GOOD + ['--out-root', out_root])  # exclusive

    def test_frozen_roots_reproduces_cl107(self):
        start = json.loads(mk.read_bound(mk.PAYLOAD_JSON, mk.PAYLOAD_JSON_SHA))
        import base64
        job = json.loads(base64.b64decode(start['payload_fields']['static']['job_payload.json']['b64']))
        doc = mk.frozen_roots(job['roots'], '/mnt/disk1/thsxw/unitraj_av2_v1/code/task_CL107_formal_v3/frozen/FREEZE_EQUIVALENCE_ADDENDUM_v1_SIGNED.md')
        self.assertEqual(sha(mk.jbytes(doc)), '8eeb9cdb413f206086e7b5a681dd414cc342c02ffc466cc01e44a1aab8beb668')  # CL107 job.json frozen_sha


class StartScriptTests(unittest.TestCase):
    """The control flow of start_241.sh, run locally: the header with temporary paths, the body from the same function and the same
    files, with small local data blocks (H5 stat lines, file_list SHAs and a frozen manifest made here)."""

    @classmethod
    def setUpClass(cls):
        cls.args = mk.parse_args(GOOD)
        cls.built = mk.build(cls.args, h5_stat=H5_STAT_139)

    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory(prefix='cl125s')
        t = self.tmp.name
        self.bin = os.path.join(t, 'bin')
        os.makedirs(self.bin)
        for name, text in FAKES.items():
            with open(os.path.join(self.bin, name), 'w', encoding='utf-8', newline='\n') as handle:
                handle.write(text)
        self.root = os.path.join(t, 'evo')
        self.home = os.path.join(t, 'home_thsxw')
        os.makedirs(self.home)  # /home/thsxw exists; unitraj_formal below it does not
        h5dir = os.path.join(self.root, 'data', 'h5_trainorder')
        names, lists = [], {}
        for k in range(2):
            d = os.path.join(h5dir, 'train-s02-batch-%04d-autobot-full' % (k + 1))
            os.makedirs(d)
            for f, data in (('0.h5', b'h5-%d' % k * 100), ('file_list.pkl', b'list-%d' % k)):
                with open(os.path.join(d, f), 'wb') as handle:
                    handle.write(data)
                rel = 'train-s02-batch-%04d-autobot-full/%s' % (k + 1, f)
                names.append(rel)
                if f == 'file_list.pkl':
                    lists[rel] = sha(data)
        self.verify = os.path.join(t, 'verify.txt')
        with open(self.verify, 'w', newline='\n') as handle:
            handle.write(''.join('%s: OK\n' % n for n in names) * 10)  # 40 lines, as the real one
        stat = subprocess.run([BASH, '-c', 'cd "%s" && stat -c "%%s %%Y %%n" %s' % (msys(h5dir), ' '.join(names))], capture_output=True, text=True, check=True,
                              env=self.env()).stdout
        self.frozen = os.path.join(t, 'frozen_src.jsonl')
        with open(self.frozen, 'wb') as handle:
            handle.write(b'{"record_key": "x"}\n')
        variants, files, frozen_sha, _lists, _stat, header = self.built
        self.body = mk.body(variants, files, frozen_sha, lists, stat, frozen_manifest_sha=sha(open(self.frozen, 'rb').read()))
        self.ddir = os.path.join(self.home, 'unitraj_formal', 'code', 'task_CL125_formal_s20261007')
        self.wd = os.path.join(self.home, 'unitraj_formal', 'runtime', 'task_CL125_formal_s20261007')
        self.header = dict(header, P=msys(self.root), DDIR=msys(self.ddir), WD=msys(self.wd), PY=msys(os.path.join(self.bin, 'fakepython')),
                           H5DIR=msys(h5dir), VERIFY=msys(self.verify), FROZEN_SRC=msys(self.frozen), SPACE_PATH=msys(self.home))
        self.script = (mk.head(self.header) + self.body).encode('utf-8')

    def tearDown(self):
        self.tmp.cleanup()

    def env(self, **fake):
        env = dict(os.environ)
        env['PATH'] = os.pathsep.join([self.bin, os.path.dirname(BASH), env.get('PATH', '')])
        env.update(fake)
        return env

    def ssh(self, **fake):
        p = subprocess.run([BASH, msys(os.path.join(self.bin, 'ssh')), '-o', 'BatchMode=yes', 'thsxw@10.4.42.241', 'bash --noprofile --norc -s'],
                           input=self.script, capture_output=True, env=self.env(**fake), timeout=180)
        return p.returncode, p.stdout.decode('utf-8', 'replace'), p.stderr.decode('utf-8', 'replace')

    def test_body_is_the_real_body_but_for_its_data_blocks(self):
        variants, files, frozen_sha, lists, stat, header = self.built
        real = mk.body(variants, files, frozen_sha, lists, stat)
        strip = lambda text: [l for l in text.splitlines() if not (l.startswith('STAT_NOW=') or l.startswith('LISTS_NOW=') or 'train-s02-batch-' in l or 'DEPLOY_' in l
                                                                or l.startswith('if [ "$fm" != ') or 'frozen/frozen_h_manifest.jsonl' in l)]
        self.assertEqual(strip(self.body), strip(real))

    def deployed_bus(self):
        return json.load(open(os.path.join(self.ddir, 'job', 'job_payload.json'), encoding='utf-8'))['common']['gpu_bus_id']

    def test_reaches_the_end_and_starts_the_job_on_gpu1(self):
        rc, out, err = self.ssh()
        self.assertTrue(out.rstrip().endswith('=== end'), out[-3000:] + err[-2000:])
        self.assertNotIn('STOP', out, out[-3000:])
        self.assertIn('picked_bus=' + G1, out)
        self.assertIn('job_pid=', out)
        self.assertIn('fake job_formal_local.py', out)
        for name in mk.ENTRY_FILES + ('job_formal_local.py', 'job/job_payload.json', 'job/job.json', 'frozen/frozen_roots.json', 'frozen/frozen_h_manifest.jsonl'):
            self.assertTrue(os.path.isfile(os.path.join(self.ddir, name)), name)
        self.assertEqual(self.deployed_bus(), G1)
        self.assertTrue(os.path.isdir(self.wd))

    def test_gpu1_busy_falls_back_to_gpu0_with_its_payload(self):
        for fake in ({'FAKE_USED1': '5000'}, {'FAKE_APPS1': '1'}):
            self.tearDown(); self.setUp()
            rc, out, err = self.ssh(**fake)
            self.assertTrue(out.rstrip().endswith('=== end'), out[-3000:] + err[-2000:])
            self.assertIn('gpu1 not idle', out)
            self.assertIn('picked_bus=' + G0, out)
            self.assertNotIn('STOP', out)
            self.assertEqual(self.deployed_bus(), G0)
            v = self.built[0][G0]['files']
            self.assertEqual(open(os.path.join(self.ddir, 'job', 'job.json'), 'rb').read(), v['job/job.json'])

    def test_control_a_child_reading_the_stream_loses_the_tail(self):
        """The fakes really read stdin: with one `< /dev/null` taken away, nvidia-smi eats the rest of the script and '=== end' never comes."""
        first = 'nvidia-smi < /dev/null 2>&1 | head -30'
        self.assertIn(first, self.script.decode('utf-8'))
        self.script = self.script.replace(first.encode(), b'nvidia-smi 2>&1 | head -30', 1)
        rc, out, err = self.ssh()
        self.assertNotIn('=== end', out)
        self.assertNotIn('job_pid=', out)

    def stops(self, text, **fake):
        rc, out, err = self.ssh(**fake)
        self.assertTrue(out.rstrip().endswith('=== end'), out[-2000:] + err[-1000:])
        self.assertIn(text, out)
        self.assertNotIn('job_pid=', out)
        self.assertFalse(os.path.exists(os.path.join(self.ddir, 'job')), 'nothing written before the checks pass')
        self.assertFalse(os.path.exists(os.path.join(self.home, 'unitraj_formal', 'code')), 'nothing written before the checks pass')

    def test_target_directory_present_stops(self):
        os.makedirs(self.wd)
        self.stops('STOP: target directory already exists')

    def test_gpu_busy_stops(self):
        self.stops('STOP: GPU not idle', FAKE_USED1='5000', FAKE_USED0='8113')
        self.stops('STOP: GPU not idle', FAKE_APPS1='1', FAKE_APPS0='1')
        self.stops('STOP: card 1 is on bus', FAKE_BUS1='00000000:03:00.0')
        self.stops('STOP: card 0 is on bus', FAKE_USED1='5000', FAKE_BUS0='00000000:03:00.0')

    def test_space_low_stops(self):
        self.stops('STOP: available space below the floor', FAKE_AVAIL='149999999999')
        self.stops('STOP: available space minus the quota', FAKE_AVAIL=str(mk.FLOOR + mk.QUOTA - 1))

    def test_h5_record_differs_stops(self):
        with open(self.verify, 'a', newline='\n') as handle:
            handle.write('extra: FAILED\n')
        self.stops('STOP: verify.txt is not 40/40 OK')

    def test_h5_stat_differs_stops(self):
        with open(os.path.join(self.root, 'data', 'h5_trainorder', 'train-s02-batch-0002-autobot-full', '0.h5'), 'ab') as handle:
            handle.write(b'x')
        self.stops('STOP: size or mtime of the H5 files differs')

    def test_runner(self):
        out_dir = os.path.join(self.tmp.name, 'runner')
        script = os.path.join(out_dir, 'out', 'formal-s20261007-v1', 'start_241.sh')
        os.makedirs(os.path.dirname(script))
        with open(script, 'wb') as handle:
            handle.write(self.script)
        import pathlib
        with mock.patch.object(runner, 'HERE', pathlib.Path(out_dir)), mock.patch.object(runner, 'SCRIPT', pathlib.Path(script)), \
                redirect_stdout(io.StringIO()) as printed:
            self.assertEqual(runner.main(['start']), 2)  # EXPECTED_START_SHA is None: refused, nothing sent
            self.assertIn('REFUSED', printed.getvalue())
            self.assertFalse(os.path.exists(os.path.join(out_dir, 'evidence')))
            with mock.patch.object(runner, 'EXPECTED_START_SHA', sha(self.script)), \
                    mock.patch.object(runner, 'SSH_CMD', [BASH, msys(os.path.join(self.bin, 'ssh')), 'thsxw@10.4.42.241', 'bash --noprofile --norc -s']), \
                    mock.patch.dict(os.environ, self.env()):
                self.assertEqual(runner.main(['start']), 0)
                rec = json.load(open(os.path.join(out_dir, 'evidence', 'start', 'run_record.json'), encoding='utf-8'))
                self.assertTrue(rec['completed_marker'], rec)
                self.assertEqual(rec['stop_lines'], [])
                self.assertIsNotNone(rec['job_pid'])
                with self.assertRaises(FileExistsError):
                    runner.main(['start'])  # one-shot evidence folder
            with mock.patch.object(runner, 'EXPECTED_START_SHA', '0' * 64):
                self.assertEqual(runner.main(['start']), 2)  # the script differs from the written SHA
        self.assertEqual((runner.HOST, runner.EXPECTED_START_SHA), ('10.4.42.241', None))

    def test_status_runner_pins_its_script(self):
        self.assertEqual(status_runner.HOST, '10.4.42.241')
        self.assertEqual(sha(status_runner.SCRIPT.read_bytes()), status_runner.EXPECTED_SHA)


def job_function(name, extra_globals):
    """One function of job_formal_local.py, compiled alone: the module itself reads its payload at import."""
    source = open(os.path.join(FORMAL, 'job_formal_local.py'), encoding='utf-8').read()
    tree = ast.parse(source)
    node = [n for n in tree.body if isinstance(n, ast.FunctionDef) and n.name == name][0]
    scope = dict(extra_globals)
    exec(compile(ast.Module(body=[node], type_ignores=[]), 'job_formal_local.py', 'exec'), scope)
    return scope[name]


class JobTests(unittest.TestCase):
    def test_numpy_seed_state_without_numpy(self):
        import struct
        fn = job_function('numpy_seed_state_sha', {'hashlib': hashlib, 'struct': struct})
        logged = {20261006: '6bf926f1d14551e52669c47a84e3a81c08ae0e78c6d34a8af8ea99cded7548c9',  # seeded numpy state, 243/241/139 runs
                  20261007: 'af0b88a499624133bf0aca859b423e5c50d2afa4b57f26ac5daab77d77238913'}  # seeded numpy state, 139 order diagnostic S4
        for seed, want in logged.items():
            self.assertEqual(fn(seed), want, seed)
        try:
            import numpy as np
        except ImportError:
            self.skipTest('numpy not installed locally')
        for seed in (0, 1, 20261008, 2 ** 32 - 1):
            np.random.seed(seed)
            name, keys, pos, has_gauss, cached = np.random.get_state()
            digest = hashlib.sha256()
            digest.update(repr((name, int(pos), int(has_gauss), float(cached).hex())).encode())
            digest.update(keys.tobytes())
            self.assertEqual(fn(seed), digest.hexdigest(), seed)

    def events_check(self, seed, order_seed, events):
        import struct
        sha_fn = job_function('numpy_seed_state_sha', {'hashlib': hashlib, 'struct': struct})
        payload = {'common': {'seed': seed, 'data_order_seed': order_seed, 'load_num_workers': 4, 'gpu_allocator_limit_mib': None}, 'samples': 6}
        tmp = tempfile.mkdtemp(prefix='cl125e')
        try:
            with open(os.path.join(tmp, 'run_events.jsonl'), 'w', encoding='utf-8') as handle:
                for e in events:
                    handle.write(json.dumps(e) + '\n')
            jsonl_rows = job_function('jsonl_rows', {'json': json})
            jsonl_of = job_function('jsonl_of', {'jsonl_rows': jsonl_rows})
            fn = job_function('event_problems', {'PAYLOAD': payload, 'ROOTS': [{'h_count': 6}], 'jsonl_of': jsonl_of, 'numpy_seed_state_sha': sha_fn})
            return fn(tmp, 2, 1, 1, 'finished')[0]
        finally:
            shutil.rmtree(tmp)

    def base_events(self, seeded_state, before):
        return [{'kind': 'seeded', 'seed': 20261007, 'numpy_state_sha256': seeded_state},
                {'kind': 'sampler_record', 'sampler_class': 'torch.utils.data.sampler.SequentialSampler', 'batch_size': 2, 'loader_drop_last': False, 'num_workers': 4},
                {'kind': 'shuffle_trace', 'problems': [], 'numpy_state_before_build': before, 'calls': [{'length': 6, 'state_before': before}]},
                {'kind': 'dataset_built', 'samples': 6}, {'kind': 'run_end', 'completed_epochs': 1, 'saved_epochs': [1], 'terminal_state': 'finished'},
                {'kind': 'trainer_resolved', 'problems': []}, {'kind': 'gpu_memory_peak', 'max_memory_allocated': 1, 'max_memory_reserved': 1}]

    def test_d2_own_order_keeps_the_cl99_check(self):
        s7 = 'af0b88a499624133bf0aca859b423e5c50d2afa4b57f26ac5daab77d77238913'
        self.assertEqual(self.events_check(20261007, 20261007, self.base_events(s7, s7)), [])
        problems = self.events_check(20261007, 20261007, self.base_events(s7, '0' * 64))
        self.assertTrue(any('consumed between the seed' in p for p in problems), problems)

    def test_d2_shared_order_checks_the_reseeded_state(self):
        s6 = '6bf926f1d14551e52669c47a84e3a81c08ae0e78c6d34a8af8ea99cded7548c9'
        s7 = 'af0b88a499624133bf0aca859b423e5c50d2afa4b57f26ac5daab77d77238913'
        events = self.base_events(s7, s6) + [{'kind': 'data_order_seeded', 'seed': 20261007, 'data_order_seed': 20261006, 'numpy_state_sha256': s6}]
        self.assertEqual(self.events_check(20261007, 20261006, events), [])
        self.assertTrue(self.events_check(20261007, 20261006, self.base_events(s7, s6)))  # no data_order_seeded event: refused
        bad = self.base_events(s7, s7) + [{'kind': 'data_order_seeded', 'seed': 20261007, 'data_order_seed': 20261006, 'numpy_state_sha256': s6}]
        self.assertTrue(any('np.random.seed(20261006)' in p for p in self.events_check(20261007, 20261006, bad)))


if __name__ == '__main__':
    unittest.main()

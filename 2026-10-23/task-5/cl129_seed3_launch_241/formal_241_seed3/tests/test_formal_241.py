"""CL129: the CL128 tests kept and rewritten for seed 3 on GPU0 only (seed 20261008, --gpu-bus 00000000:02:00.0, task_CL129 directories): where a CL128
test picked or bound GPU1 it now picks or binds GPU0, and GPU1 is never chosen; plus test_cl129_* (three required tests and the seed-2 ps lines)
and JobGateGpu0Tests (the job bound to GPU0 looks at GPU0 only).  See CHANGES.md.

CL128: the CL125 tests kept, two adapted to the co-run ruling (GPU1 short -> GPU0; "not idle" no longer a STOP, bus checks still are),
the runner's evidence one level up, plus the co-run tests (test_cl128_*, JobGateTests, StatusSummaryTests).  See CHANGES.md.

CL125 B local tests of the formal tools for 241 (nothing touches a server).  Copied from CL123 formal_139/tests/test_formal_139.py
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
GOOD = ['--data-order-seed', '20261008', '--cpu-numerics-env', 'null', '--gpu-bus', G0, '--first-seed-lineage-sha256', TEST_LINEAGE]  # CL129
H5_STAT_139 = open(mk.H5_STAT_139, encoding='utf-8').read()
FAKES = {
    'nvidia-smi': r'''#!/usr/bin/env bash
cat > /dev/null
id=""; for a in "$@"; do case "$a" in --id=*) id=${a#--id=};; esac; done
case "$*" in
  *pci.bus_id*noheader*) if [ "$id" = 1 ]; then echo "${FAKE_BUS1:-00000000:04:00.0}"; else echo "${FAKE_BUS0:-00000000:02:00.0}"; fi;;
  *memory.used*noheader*) if [ "$id" = 1 ]; then echo "${FAKE_USED1:-2}"; else echo "${FAKE_USED0:-2}"; fi;;
  *memory.total*noheader*) echo "32607";;
  *--query-gpu=uuid*) echo "GPU-fake$id";;
  *query-compute-apps=gpu_uuid,process_name*noheader*) [ -n "${FAKE_APPS1:-}" ] && echo "GPU-fake1, /home/user/x/python"; [ -n "${FAKE_APPS0:-}" ] && echo "GPU-fake0, /home/user/x/python"; [ -n "${FAKE_MPSAPP1:-}" ] && echo "GPU-fake1, nvidia-cuda-mps-server"; [ -n "${FAKE_MPSAPP0:-}" ] && echo "GPU-fake0, nvidia-cuda-mps-server"; true;;
  *query-compute-apps=gpu_uuid*noheader*) [ -n "${FAKE_APPS1:-}" ] && echo "GPU-fake1"; [ -n "${FAKE_APPS0:-}" ] && echo "GPU-fake0"; [ -n "${FAKE_MPSAPP1:-}" ] && echo "GPU-fake1"; [ -n "${FAKE_MPSAPP0:-}" ] && echo "GPU-fake0"; true;;
  "") echo "fake nvidia-smi table"; echo "| Processes:                                         |"; echo "|  GPU   GI   CI        PID   Type   Process name   GPU Memory |"; echo "|=====================================================|"
      [ -n "${FAKE_MPS1:-}" ] && echo "|    1   N/A  N/A      777      M   nvidia-cuda-mps-server     30MiB |"
      [ -n "${FAKE_APPS1:-}" ] && echo "|    1   N/A  N/A     4242      C   /home/user/x/python     15000MiB |"
      [ -n "${FAKE_MPS0:-}" ] && echo "|    0   N/A  N/A      778      M   nvidia-cuda-mps-server     30MiB |"
      [ -n "${FAKE_APPS0:-}" ] && echo "|    0   N/A  N/A     4243      C   /home/user/x/python     15000MiB |"
      echo "+-----------------------------------------------------+";;
  *) echo "fake nvidia-smi other";;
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
        self.patch_sha = mock.patch.object(mk, 'H5_STAT_SHA', None)  # CL128: the temporary record is not the bound CL125 file
        self.patch_sha.start()

    def tearDown(self):
        self.patch_sha.stop()
        self.patch.stop()
        shutil.rmtree(self.tmp)

    def test_cl128_real_cl125_h5_stat_is_bound(self):
        self.patch_sha.stop(); self.patch.stop()
        try:
            expected_h5 = mk.read_bound(mk.EXPECTED_H5, mk.EXPECTED_H5_SHA).decode('utf-8')
            lists = [l.split(None, 1)[1].strip() for l in expected_h5.splitlines() if l.strip()]
            self.assertEqual(sha(mk.read_h5_stat(lists).encode('utf-8')), mk.H5_STAT_SHA)
            with mock.patch.object(mk, 'H5_STAT_SHA', '0' * 64), self.assertRaises(SystemExit) as c:
                mk.read_h5_stat(lists)
            self.assertIn('not the CL125', str(c.exception.code))
        finally:
            self.patch.start(); self.patch_sha.start()

    def test_each_ruling_missing_is_refused(self):
        pairs = [GOOD[i:i + 2] for i in range(0, len(GOOD), 2)]
        for k in range(len(pairs)):
            argv = [x for j, p in enumerate(pairs) if j != k for x in p]
            with self.assertRaises(SystemExit) as caught, mock.patch('sys.stderr', io.StringIO()):
                mk.parse_args(argv)
            self.assertNotEqual(caught.exception.code, 0, pairs[k])

    def test_malformed_rulings_are_refused(self):
        for bad in (['--data-order-seed', '20261007'], ['--gpu-bus', '00000000:01:00.0'], ['--gpu-bus', G0 + ',' + G1], ['--gpu-bus', G1 + ',' + G1],
                    ['--gpu-bus', G1], ['--gpu-bus', G1 + ',' + G0], ['--gpu-bus', G0 + ',' + G0],  # CL129: GPU1 never allowed for seed 3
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
        self.assertEqual(mk.parse_args(GOOD[:5] + [G0] + GOOD[6:]).buses, [G0])
        with self.assertRaises(SystemExit) as c:  # CL129: GPU1 runs seed 2
            mk.parse_args(GOOD[:5] + [G1] + GOOD[6:])
        self.assertIn('GPU0 00000000:02:00.0 only', str(c.exception.code))
        self.assertEqual(mk.parse_args(GOOD[:1] + ['20261006'] + GOOD[2:]).data_order_seed, 20261006)  # the seed-1 order stays allowed (D2 option)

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
        self.assertEqual(sorted(os.listdir(out)), ['MADE.json', 'formal_application.json', 'frozen_roots.json', 'job.00000000_02_00.0.json',
                                                   'job_payload.00000000_02_00.0.json', 'start_241.sh'])  # CL129: GPU0 only
        for bus, vis in ((G0, '0'),):
            payload = json.load(open(os.path.join(out, 'job_payload.%s.json' % bus.replace(':', '_')), encoding='utf-8'))
            self.assertEqual(payload['entry_revision'], 'rev11')
            self.assertEqual(payload['rulings'], {'data_order_seed': 20261008, 'cpu_numerics_env': None, 'gpu_bus_id': bus, 'gpu_bus_allowed': [G0],
                                                  'first_seed_lineage_sha256': TEST_LINEAGE, 'entry_revision': 'rev11'})
            c = payload['common']
            self.assertEqual((c['seed'], c['data_order_seed'], c['gpu_bus_id'], c['local_budget'], c['write_domain']),
                             (20261008, 20261008, bus, {'quota_bytes': mk.QUOTA, 'free_floor_bytes': mk.FLOOR}, mk.WD))
            self.assertEqual(c['first_seed_lineage_sha256'], TEST_LINEAGE)
            self.assertNotIn('cpu_numerics_env', c)
            self.assertEqual(payload['runs'][0]['env']['CUDA_VISIBLE_DEVICES'], vis)
            self.assertEqual(payload['runs'][0]['env']['CUDA_DEVICE_ORDER'], 'PCI_BUS_ID')
            self.assertEqual((payload['gpu_target']['bus_id'], payload['gpu_target']['visible']), (bus, vis))
            self.assertEqual((payload['host'], payload['hostname'], payload['interpreter']), ('10.4.42.241', 'newslab-server-241', mk.PY))
            self.assertTrue(c['cache_path'].startswith('/mnt/evo/thsxw/unitraj_av2_v1'))
            self.assertNotIn('${', json.dumps(payload))
            self.assertNotIn('/mnt/wd', json.dumps(payload))
            self.assertEqual((payload['corun']['min_free_mib'], payload['corun']['bus_order'], payload['corun']['fallback_bus']), (16384, [G0], G0))  # CL128; CL129 GPU0 only
            self.assertEqual((payload['wait']['limit'], payload['wait']['interval'], payload['decisions']['others_on_card_policy'], payload['decisions']['run_wait_s']),
                             (86400, 1800, 'continue_disclose', 1814400))
            job = json.load(open(os.path.join(out, 'job.%s.json' % bus.replace(':', '_')), encoding='utf-8'))
            self.assertEqual(job['job_payload_sha256'], sha(open(os.path.join(out, 'job_payload.%s.json' % bus.replace(':', '_')), 'rb').read()))
        made = json.load(open(os.path.join(out, 'MADE.json'), encoding='utf-8'))
        self.assertEqual(made['h5_stat_241_sha256'], sha(open(self.stat, 'rb').read()))
        self.assertEqual(make(GOOD[:3] + ['{"ATEN_CPU_CAPABILITY": "avx2"}'] + GOOD[4:5] + [G0] + GOOD[6:] + ['--out-root', os.path.join(self.tmp, 'b')]), 0)
        p12 = json.load(open(os.path.join(self.tmp, 'b', mk.RUN_ID, 'job_payload.00000000_02_00.0.json'), encoding='utf-8'))
        self.assertEqual((p12['entry_revision'], p12['common']['cpu_numerics_env']), ('rev12', {'ATEN_CPU_CAPABILITY': 'avx2'}))
        self.assertIn('cpu_numerics_env', p12['template']['fields'])
        self.assertFalse(os.path.exists(os.path.join(self.tmp, 'b', mk.RUN_ID, 'job_payload.00000000_04_00.0.json')))  # CL129: never a GPU1 payload
        with self.assertRaises(FileExistsError):
            make(GOOD + ['--out-root', out_root])  # exclusive

    def test_cl129_3_seed_run_id_directories_and_data_order_seed(self):
        """CL129 required 3: seed, run name and directories are those of 20261008, and data_order_seed is 20261008."""
        self.assertEqual((mk.SEED, mk.RUN_ID), (20261008, 'formal-s20261008-v1'))
        self.assertEqual((mk.DDIR, mk.WD), ('/home/thsxw/unitraj_formal/code/task_CL129_formal_s20261008', '/home/thsxw/unitraj_formal/runtime/task_CL129_formal_s20261008'))
        for path in (mk.DDIR, mk.WD):  # not seed 2's
            self.assertNotIn('20261007', path)
            self.assertNotIn('task_CL125_formal', path)
        out_root = os.path.join(self.tmp, 'out3')
        self.assertEqual(make(GOOD + ['--out-root', out_root]), 0)
        out = os.path.join(out_root, 'formal-s20261008-v1')
        payload = json.load(open(os.path.join(out, 'job_payload.00000000_02_00.0.json'), encoding='utf-8'))
        c = payload['common']
        self.assertEqual((c['seed'], c['data_order_seed'], payload['rulings']['data_order_seed']), (20261008, 20261008, 20261008))
        self.assertEqual((payload['runs'][0]['id'], payload['runs'][0]['env']['PYTHONHASHSEED'], payload['steps']), ('formal-s20261008-v1', '20261008', [{'id': 'formal-s20261008-v1', 'kind': 'run'}]))
        self.assertEqual((payload['deploy_dir'], payload['write_domain'], c['write_domain']), (mk.DDIR, mk.WD, mk.WD))
        app = json.load(open(os.path.join(out, 'formal_application.json'), encoding='utf-8'))
        self.assertEqual((app['runs'][0]['run_identity'], app['runs'][0]['output_dir'], app['runs'][0]['seed']), ('formal-s20261008-v1', mk.WD + '/formal-s20261008-v1', 20261008))
        text = open(os.path.join(out, 'start_241.sh'), encoding='utf-8').read()
        self.assertIn('DDIR=' + mk.DDIR + '\n', text)
        self.assertIn('WD=' + mk.WD + '\n', text)
        self.assertNotIn('20261007', text.split('=== seed 2 before')[0])  # seed 2's identity is nowhere in the header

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
        self.ddir = os.path.join(self.home, 'unitraj_formal', 'code', 'task_CL129_formal_s20261008')
        self.wd = os.path.join(self.home, 'unitraj_formal', 'runtime', 'task_CL129_formal_s20261008')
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

    def test_reaches_the_end_and_starts_the_job_on_gpu0(self):  # CL129: was ..._on_gpu1
        rc, out, err = self.ssh()
        self.assertTrue(out.rstrip().endswith('=== end'), out[-3000:] + err[-2000:])
        self.assertNotIn('STOP', out, out[-3000:])
        self.assertIn('picked_bus=' + G0, out)
        self.assertIn('job_pid=', out)
        self.assertIn('fake job_formal_local.py', out)
        for name in mk.ENTRY_FILES + ('job_formal_local.py', 'job/job_payload.json', 'job/job.json', 'frozen/frozen_roots.json', 'frozen/frozen_h_manifest.jsonl'):
            self.assertTrue(os.path.isfile(os.path.join(self.ddir, name)), name)
        self.assertEqual(self.deployed_bus(), G0)
        self.assertTrue(os.path.isdir(self.wd))

    def test_gpu0_busy_binds_gpu0_with_its_payload_never_gpu1(self):
        # CL129 (was test_gpu1_busy_falls_back_to_gpu0_with_its_payload): GPU0 busy (short of 16384 MiB, or MPS: FAKE_MPS0 an 'M' row, FAKE_MPSAPP0 the
        # MPS server in the compute apps) -> GPU0 is still the bound card and the job waits; GPU1 (busy or not) is never looked at for the pick
        for fake in ({'FAKE_USED0': '22000'}, {'FAKE_MPS0': '1'}, {'FAKE_MPSAPP0': '1'}, {'FAKE_USED1': '22000'}, {'FAKE_MPS1': '1'}, {'FAKE_MPSAPP1': '1'}):
            self.tearDown(); self.setUp()
            rc, out, err = self.ssh(**fake)
            self.assertTrue(out.rstrip().endswith('=== end'), out[-3000:] + err[-2000:])
            self.assertNotIn('gpu1 ', out)
            gpu0_busy = any(k.endswith('0') for k in fake)
            self.assertIn('picked_bus=' + G0 + (' reason=none_qualified_bound_first_card_job_waits' if gpu0_busy else ' reason=qualified'), out)
            self.assertNotIn('STOP', out)
            self.assertEqual(self.deployed_bus(), G0)
            v = self.built[0][G0]['files']
            self.assertEqual(open(os.path.join(self.ddir, 'job', 'job.json'), 'rb').read(), v['job/job.json'])

    def start_record(self):
        return open(os.path.join(self.ddir, 'job', 'start_gpu.txt'), encoding='utf-8').read()

    def test_cl128_1_gpu0_17gib_free_with_others_is_picked(self):  # CL129: was ..._gpu1_... (the bound card is GPU0)
        rc, out, err = self.ssh(FAKE_USED0=str(32607 - 17 * 1024), FAKE_APPS0='1')
        self.assertTrue(out.rstrip().endswith('=== end'), out[-3000:] + err[-2000:])
        self.assertNotIn('STOP', out)
        self.assertIn('gpu0 bus=%s used_mib=%d total_mib=32607 free_mib=%d compute_apps=1' % (G0, 32607 - 17 * 1024, 17 * 1024), out)
        self.assertIn('picked_bus=' + G0 + ' reason=qualified', out)
        self.assertIn('job_pid=', out)
        self.assertEqual(self.deployed_bus(), G0)
        rec = self.start_record()
        self.assertIn('min_free_mib=16384', rec)
        self.assertIn('gpu0 bus=%s used_mib=%d total_mib=32607' % (G0, 32607 - 17 * 1024), rec)
        self.assertNotIn('gpu1 bus=', rec)  # CL129: only the allowed card is looked at for the pick (both cards are in the nvidia-smi output above it)
        self.assertIn('picked_bus=%s reason=qualified' % G0, rec)

    def test_cl128_2_gpu1_10gib_gpu0_20gib_picks_gpu0(self):
        rc, out, err = self.ssh(FAKE_USED1=str(32607 - 10 * 1024), FAKE_USED0=str(32607 - 20 * 1024))
        self.assertTrue(out.rstrip().endswith('=== end'), out[-3000:] + err[-2000:])
        self.assertNotIn('STOP', out)
        self.assertNotIn('gpu1 ', out)  # CL129: GPU1 is not a candidate, so it is not looked at (was: 'gpu1 does not qualify')
        self.assertIn('gpu0 qualifies', out)
        self.assertIn('picked_bus=' + G0 + ' reason=qualified', out)
        self.assertEqual(self.deployed_bus(), G0)
        self.assertEqual(open(os.path.join(self.ddir, 'job', 'job_payload.json'), 'rb').read(), self.built[0][G0]['files']['job/job_payload.json'])

    def test_cl128_3_both_short_binds_gpu0_and_starts_the_job_to_wait(self):  # CL129: was ..._binds_gpu1_...
        for fake in ({'FAKE_USED1': str(32607 - 10 * 1024), 'FAKE_USED0': str(32607 - 15 * 1024)}, {'FAKE_USED1': '5000', 'FAKE_MPS1': '1', 'FAKE_USED0': '30000', 'FAKE_APPS0': '1'}):
            self.tearDown(); self.setUp()
            rc, out, err = self.ssh(**fake)
            self.assertTrue(out.rstrip().endswith('=== end'), out[-3000:] + err[-2000:])
            self.assertNotIn('STOP', out)
            self.assertIn('no allowed card qualifies (not a stop): bound to ' + G0, out)  # CL129: GPU0 is the only allowed card
            self.assertIn('picked_bus=' + G0 + ' reason=none_qualified_bound_first_card_job_waits', out)
            self.assertIn('job_pid=', out)
            self.assertEqual(self.deployed_bus(), G0)
            self.assertIn('reason=none_qualified_bound_first_card_job_waits', self.start_record())
        # the job then waits on GPU0: JobGateGpu0Tests.test_cl129_2_job_bound_to_gpu0_waits_when_gpu0_is_short

    def test_cl129_1_gpu1_own_process_gpu0_20gib_picks_gpu0_and_starts(self):
        """CL129 required 1 (start script): this account's process on GPU1 (seed 2) and GPU1 short; GPU0 has 20 GiB free -> GPU0 is picked, the job starts.
        The job side (the bound GPU0 is all it looks at): JobGateGpu0Tests.test_cl129_1_own_process_on_gpu1_does_not_stop_a_gpu0_job."""
        rc, out, err = self.ssh(FAKE_APPS1='1', FAKE_USED1='22000', FAKE_USED0=str(32607 - 20 * 1024))
        self.assertTrue(out.rstrip().endswith('=== end'), out[-3000:] + err[-2000:])
        self.assertNotIn('STOP', out)
        self.assertIn('gpu0 bus=%s used_mib=%d total_mib=32607 free_mib=%d compute_apps=0' % (G0, 32607 - 20 * 1024, 20 * 1024), out)
        self.assertIn('gpu0 qualifies', out)
        self.assertIn('picked_bus=' + G0 + ' reason=qualified', out)
        self.assertIn('job_pid=', out)
        self.assertEqual(self.deployed_bus(), G0)
        self.assertEqual(open(os.path.join(self.ddir, 'job', 'job_payload.json'), 'rb').read(), self.built[0][G0]['files']['job/job_payload.json'])

    def test_cl129_2_gpu0_10gib_binds_gpu0_to_wait_even_with_gpu1_free(self):
        """CL129 required 2 (start script): GPU0 has 10 GiB free, GPU1 is empty (32605 MiB free) -> GPU0 is bound and the job waits; GPU1 is not chosen.
        The job side: JobGateGpu0Tests.test_cl129_2_job_bound_to_gpu0_waits_when_gpu0_is_short."""
        rc, out, err = self.ssh(FAKE_USED0=str(32607 - 10 * 1024), FAKE_USED1='2')
        self.assertTrue(out.rstrip().endswith('=== end'), out[-3000:] + err[-2000:])
        self.assertNotIn('STOP', out)
        self.assertIn('gpu0 does not qualify', out)
        self.assertIn('no allowed card qualifies (not a stop): bound to ' + G0, out)
        self.assertIn('picked_bus=' + G0 + ' reason=none_qualified_bound_first_card_job_waits', out)
        self.assertNotIn('picked_bus=' + G1, out)
        self.assertIn('job_pid=', out)
        self.assertEqual(self.deployed_bus(), G0)
        self.assertEqual(json.load(open(os.path.join(self.ddir, 'job', 'job_payload.json'), encoding='utf-8'))['runs'][0]['env']['CUDA_VISIBLE_DEVICES'], '0')
        self.assertNotIn(G1, ''.join(l for l in self.script.decode('utf-8').splitlines() if l.startswith('for cand in ')))  # GPU1 is not even a candidate

    def test_cl129_seed2_ps_before_and_after(self):
        """CL129 step 4: seed 2's job pid is looked at with ps (read only) before the checks and after the start; nothing else is done to it."""
        rc, out, err = self.ssh()
        self.assertIn('=== seed 2 before (CL129, read only: ps of its job pid 1466080)', out)
        self.assertIn('=== seed 2 after (CL129, read only: ps of its job pid 1466080)', out)
        self.assertLess(out.index('=== seed 2 before'), out.index('=== 1 target directories'))
        self.assertLess(out.index('job_pid='), out.index('=== seed 2 after'))
        lines = [l for l in self.script.decode('utf-8').splitlines() if '1466080' in l]
        self.assertEqual(len(lines), 2)
        for l in lines:
            self.assertIn('ps -o pid,etime,stat,cmd -p 1466080 < /dev/null', l)
            self.assertNotRegex(l, r'\bkill\b|renice|\bsignal\b')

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
        # CL128: "GPU not idle" is no longer a STOP (test_cl128_3); the bus checks stay STOPs before any write
        self.stops('STOP: card 0 is on bus', FAKE_BUS0='00000000:03:00.0')
        self.stops('STOP: card 0 is on bus', FAKE_USED0='30000', FAKE_BUS0='00000000:03:00.0')  # CL129: GPU0 short and on the wrong bus: still a STOP
        rc, out, err = self.ssh(FAKE_BUS1='00000000:03:00.0')  # CL129: GPU1 is not an allowed card, so the start script does not look at its bus (the job's bus-order check does)
        self.assertNotIn('STOP', out)
        self.assertEqual(self.deployed_bus(), G0)
        self.assertNotIn('STOP: GPU not idle', self.script.decode('utf-8'))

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
        script = os.path.join(out_dir, 'formal_241_seed3', 'out', 'formal-s20261008-v1', 'start_241.sh')  # CL128/CL129: under HERE, as in the real layout
        os.makedirs(os.path.dirname(script))
        with open(script, 'wb') as handle:
            handle.write(self.script)
        import pathlib
        with mock.patch.object(runner, 'HERE', pathlib.Path(out_dir) / 'formal_241_seed3'), mock.patch.object(runner, 'SCRIPT', pathlib.Path(script)), \
                mock.patch.object(runner, 'EXPECTED_START_SHA', None), redirect_stdout(io.StringIO()) as printed:  # CL129: None patched in, so the test holds after the real SHA is written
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
        self.assertEqual(runner.HOST, '10.4.42.241')
        self.assertTrue(runner.EXPECTED_START_SHA is None or runner.EXPECTED_START_SHA == sha(runner.SCRIPT.read_bytes()))  # CL129: None, or the SHA of the real start_241.sh
        self.assertEqual(runner.SCRIPT.parent.name, 'formal-s20261008-v1')

    def test_status_runner_pins_its_script(self):
        self.assertEqual(status_runner.HOST, '10.4.42.241')
        self.assertEqual(sha(status_runner.SCRIPT.read_bytes()), status_runner.EXPECTED_SHA)
        text = status_runner.SCRIPT.read_text(encoding='utf-8')  # CL129: seed-3 paths; the seed-2 section only reads
        self.assertIn('DDIR=' + mk.DDIR + '\n', text)
        self.assertIn('WD=' + mk.WD + '\n', text)
        self.assertIn('RUN=' + mk.RUN_ID + '\n', text)
        seed2 = text.split('sec "seed 2 (CL129', 1)[1].split('sec "end"', 1)[0]
        self.assertNotRegex(seed2, r'\bkill\b|\brm\b|>\s*[^&/]|\btouch\b|\bmkdir\b|\bmv\b|\bcp\b')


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


def job_namespace():
    """CL128: the whole job module but its last block (which reads the payload), so card_check / wait_for_card run with a test PAYLOAD and a fake nvidia-smi."""
    source = open(os.path.join(FORMAL, 'job_formal_local.py'), encoding='utf-8').read()
    head_src = source.split('\nSTART = time.monotonic()\n')[0]
    ns = {'__name__': 'job_under_test'}
    with mock.patch.object(sys, 'argv', ['job', 'p', '0' * 64, 'j', '0' * 64]):
        exec(compile(head_src, 'job_formal_local.py', 'exec'), ns)
    return ns


CARD_TOTAL = 32607
TABLE_HEAD = ['+---+', '| Processes:                                                |', '|  GPU   GI   CI        PID   Type   Process name  GPU Memory |', '|===========================================================|']


class JobGateTests(unittest.TestCase):
    """CL128: the job's start gate on the bound card (GPU1): >= 16384 MiB free and no end state starts; less waits; the end states end."""

    def setUp(self):
        self.ns = job_namespace()
        self.ns['PAYLOAD'] = {'gpu_target': {'bus_id': G1, 'index': 1, 'name': 'NVIDIA GeForce RTX 5090', 'visible': '1', 'order': 'PCI_BUS_ID', 'logical': 0, 'proc_root': '/proc', 'unattributed_mib': 1024},
                              'mps_name': 'nvidia-cuda-mps-server', 'corun': {'min_free_mib': 16384}, 'wait': {'limit': 86400, 'interval': 1800}}
        self.ns['START'] = 0.0
        self.ns['os'] = type('fake_os', (), {'getuid': staticmethod(lambda: 1000)})
        self.ns['gpu_owner'] = lambda pid, target: [1000] if pid in self.mine else [2000]
        self.run_ = {'id': 'formal-s20261007-v1', 'env': {'CUDA_VISIBLE_DEVICES': '1', 'CUDA_DEVICE_ORDER': 'PCI_BUS_ID'}, 'devices': [0]}
        self.mine = set()
        self.states = []  # one (used1, apps1, table rows) per look

    def fake_lines(self, argv, raw, key):
        used1, apps, rows = self.states[0] if len(self.states) == 1 else self.states[self.looks]
        if key == 'cards':
            return ['0, GPU-u0, 00000000:02:00.0, NVIDIA GeForce RTX 5090, 2, %d, Default' % CARD_TOTAL, '1, GPU-u1, %s, NVIDIA GeForce RTX 5090, %d, %d, Default' % (G1, used1, CARD_TOTAL)]
        if key == 'apps':
            return ['GPU-u1, %s, %s, %s' % a for a in apps]
        self.looks += 1 if len(self.states) > 1 else 0  # the table is the last query of one look
        return TABLE_HEAD + rows + ['+---+']

    def check(self, used1, apps=(), rows=()):
        self.states, self.looks = [(used1, list(apps), list(rows))], 0
        self.ns['gpu_lines'] = self.fake_lines
        return self.ns['card_check'](self.run_)

    def test_cl128_others_with_enough_free_start(self):
        c = self.check(CARD_TOTAL - 17 * 1024, apps=[('4242', '15000', '/home/user/x/python')], rows=['|    1   N/A  N/A     4242      C   /home/user/x/python     15000MiB |'])
        self.assertEqual((c['state'], c['path'], c['free_mib'], c['others_on_card'], c['min_free_mib']), ('free_enough', 'A', 17 * 1024, 1, 16384))
        self.assertEqual(self.check(CARD_TOTAL - 16384)['state'], 'free_enough')  # exactly the threshold
        self.assertEqual(self.check(CARD_TOTAL - 16383)['state'], 'free_short_wait')

    def test_cl128_3_short_card_waits(self):
        c = self.check(CARD_TOTAL - 10 * 1024, apps=[('4242', '22000', 'python')], rows=['|    1   N/A  N/A     4242      C   python     22000MiB |'])
        self.assertEqual((c['state'], c['path']), ('free_short_wait', None))
        self.assertIn('free_short_wait', self.ns['WAIT_STATES'])
        c = self.check(CARD_TOTAL - 10 * 1024)  # nobody listed, memory used: still a wait, not an end
        self.assertEqual(c['state'], 'free_short_wait')

    def wait(self, looks):
        self.states, self.looks = looks, 0
        self.ns['gpu_lines'] = self.fake_lines
        slept = []
        ctx = {'gate_counts': {}, 'end': None}
        clock = iter(range(0, 10 ** 6, 1800))
        with mock.patch.object(self.ns['time'], 'sleep', lambda s: slept.append(s)), mock.patch.object(self.ns['time'], 'monotonic', lambda: next(clock)), redirect_stdout(io.StringIO()):
            got = self.ns['wait_for_card'](self.run_, ctx)
        return got, ctx, slept

    def test_cl128_4_waiting_job_starts_when_free_reaches_the_threshold(self):
        busy = (CARD_TOTAL - 8 * 1024, [('4242', '24000', 'python')], ['|    1   N/A  N/A     4242      C   python     24000MiB |'])
        enough = (CARD_TOTAL - 16 * 1024, [('4242', '16000', 'python')], ['|    1   N/A  N/A     4242      C   python     16000MiB |'])
        got, ctx, slept = self.wait([busy, busy, busy, enough])
        self.assertIsNotNone(got)
        self.assertEqual((got['state'], got['path'], ctx['end']), ('free_enough', 'A', None))
        self.assertEqual(ctx['gate_counts'], {'free_short_wait': 3, 'free_enough': 1})
        self.assertEqual(slept, [1800, 1800, 1800])  # the seed-1 wait.interval
        got, ctx, slept = self.wait([busy] * 60)  # never enough: ends never_started at wait.limit 86400 s
        self.assertIsNone(got)
        self.assertEqual(ctx['end']['state'], 'never_started')

    def test_cl128_5_mps_on_the_card_ends(self):
        for rows, apps in ((['|    1   N/A  N/A      777      M   nvidia-cuda-mps-server     30MiB |'], [('777', '30', 'nvidia-cuda-mps-server')]),
                           (['|    1   N/A  N/A      777    M+C   python     30MiB |'], [('777', '30', 'python')])):
            c = self.check(100, apps=apps, rows=rows)  # plenty free, still an end state
            self.assertEqual((c['state'], c['path']), ('mps', None))
            got, ctx, slept = self.wait([(100, apps, rows)])
            self.assertIsNone(got)
            self.assertEqual((ctx['end']['state'], ctx['end']['reason'], slept), ('stopped_card', 'mps', []))

    def test_cl128_end_states_keep_their_meaning(self):
        self.mine = {5555}
        c = self.check(100, apps=[('5555', '900', 'python')], rows=['|    1   N/A  N/A     5555      C   python     900MiB |'])
        self.assertEqual(c['state'], 'own_process')
        self.mine = set()
        self.ns['gpu_lines'] = lambda argv, raw, key: (_ for _ in ()).throw(self.ns['QueryUnknown']('down'))
        self.assertEqual(self.ns['card_check'](self.run_)['state'], 'query_unknown')
        run = dict(self.run_, env={'CUDA_VISIBLE_DEVICES': '0', 'CUDA_DEVICE_ORDER': 'PCI_BUS_ID'})
        self.states, self.looks = [(100, [], [])], 0
        self.ns['gpu_lines'] = self.fake_lines
        self.assertEqual(self.ns['card_check'](run)['state'], 'card_mismatch')


class JobGateGpu0Tests(unittest.TestCase):
    """CL129: the job bound to GPU0 (index 0, bus 00000000:02:00.0, CUDA_VISIBLE_DEVICES 0) looks at GPU0 only.  The job code is unchanged from CL128;
    these tests show what it does when seed 2 (this account) runs on GPU1."""

    def setUp(self):
        self.ns = job_namespace()
        self.ns['PAYLOAD'] = {'gpu_target': {'bus_id': G0, 'index': 0, 'name': 'NVIDIA GeForce RTX 5090', 'visible': '0', 'order': 'PCI_BUS_ID', 'logical': 0, 'proc_root': '/proc', 'unattributed_mib': 1024},
                              'mps_name': 'nvidia-cuda-mps-server', 'corun': {'min_free_mib': 16384}, 'wait': {'limit': 86400, 'interval': 1800}}
        self.ns['START'] = 0.0
        self.ns['os'] = type('fake_os', (), {'getuid': staticmethod(lambda: 1000)})
        self.mine = {1467417}  # seed 2's entry (this account) on GPU1
        self.ns['gpu_owner'] = lambda pid, target: [1000] if pid in self.mine else [2000]
        self.run_ = {'id': 'formal-s20261008-v1', 'env': {'CUDA_VISIBLE_DEVICES': '0', 'CUDA_DEVICE_ORDER': 'PCI_BUS_ID'}, 'devices': [0]}

    def look(self, used0, used1, apps):
        """apps: (uuid, pid, mib, name); the table lists every app on its own card."""
        def lines(argv, raw, key):
            if key == 'cards':
                return ['0, GPU-u0, %s, NVIDIA GeForce RTX 5090, %d, %d, Default' % (G0, used0, CARD_TOTAL), '1, GPU-u1, %s, NVIDIA GeForce RTX 5090, %d, %d, Default' % (G1, used1, CARD_TOTAL)]
            if key == 'apps':
                return ['%s, %s, %s, %s' % a for a in apps]
            return TABLE_HEAD + ['|    %s   N/A  N/A     %s      C   %s     %sMiB |' % (a[0][-1], a[1], a[3], a[2]) for a in apps] + ['+---+']
        return lines

    def check(self, used0, used1, apps):
        self.ns['gpu_lines'] = self.look(used0, used1, apps)
        return self.ns['card_check'](self.run_)

    SEED2 = ('GPU-u1', '1467417', '10254', '/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python')

    def test_cl129_1_own_process_on_gpu1_does_not_stop_a_gpu0_job(self):
        c = self.check(CARD_TOTAL - 20 * 1024, 10300, [self.SEED2])
        self.assertEqual((c['state'], c['path'], c['free_mib'], c['stops']), ('free_enough', 'A', 20 * 1024, {}))
        self.assertEqual((c['card']['bus_id'], c['processes'], c['others_on_card']), (G0, [], 0))  # GPU1's process is not counted at all
        c = self.check(CARD_TOTAL - 20 * 1024, 10300, [self.SEED2, ('GPU-u0', '4243', '9000', 'python')])  # someone else on GPU0: still a start
        self.assertEqual((c['state'], c['others_on_card']), ('free_enough', 1))

    def test_cl129_own_process_on_gpu0_still_ends_as_before(self):
        self.mine = {1467417, 5555}
        c = self.check(CARD_TOTAL - 20 * 1024, 10300, [self.SEED2, ('GPU-u0', '5555', '900', 'python')])  # this account on the bound card: not relaxed
        self.assertEqual((c['state'], c['path']), ('own_process', None))
        self.assertIn('1 processes of this account on the target card', c['stops']['own_process'])

    def test_cl129_2_job_bound_to_gpu0_waits_when_gpu0_is_short(self):
        c = self.check(CARD_TOTAL - 10 * 1024, 2, [])  # GPU1 empty: does not matter
        self.assertEqual((c['state'], c['path']), ('free_short_wait', None))
        slept = []
        ctx = {'gate_counts': {}, 'end': None}
        clock = iter(range(0, 10 ** 6, 1800))
        self.ns['gpu_lines'] = self.look(CARD_TOTAL - 10 * 1024, 2, [self.SEED2])
        with mock.patch.object(self.ns['time'], 'sleep', lambda s: slept.append(s)), mock.patch.object(self.ns['time'], 'monotonic', lambda: next(clock)), redirect_stdout(io.StringIO()):
            got = self.ns['wait_for_card'](self.run_, ctx)
        self.assertIsNone(got)  # never enough on GPU0: waits to wait.limit, then ends never_started; seed 2 on GPU1 never ends it early
        self.assertEqual(ctx['end']['state'], 'never_started')
        self.assertEqual(set(ctx['gate_counts']), {'free_short_wait'})
        self.assertTrue(slept and set(slept) == {1800})


class StatusSummaryTests(unittest.TestCase):
    """CL128: the read-only steps summary of status_241.sh, its python run locally on made-up rows."""

    def test_summary(self):
        import struct
        text = open(os.path.join(FORMAL, 'status_241.sh'), encoding='utf-8').read()
        code = text.split("<<'PY_EOF'\n", 1)[1].split('PY_EOF\n', 1)[0]
        tmp = tempfile.mkdtemp(prefix='cl128s')
        try:
            sl, tl, jo, py = (os.path.join(tmp, n) for n in ('step.jsonl', 'timing.jsonl', 'job.out', 'summary.py'))
            with open(py, 'w', encoding='utf-8') as h:
                h.write(code)
            with open(sl, 'w') as h:
                for i in range(600):
                    v = float('nan') if i == 550 else 3.0 - i / 1000
                    h.write(json.dumps({'loss_dtype': 'torch.float32', 'loss_hex': struct.pack('<f', v).hex()}) + '\n')
            with open(tl, 'w') as h:
                for i in range(600):
                    h.write(json.dumps({'before_batch_s': 0.01 * (i % 4), 'batch_s': 0.1, 'end_s': i}) + '\n')
            with open(jo, 'w') as h:
                h.write(json.dumps({'section': 'gpu_gate', 'state': 'free_short_wait'}) + '\n' + json.dumps({'section': 'gpu_gate', 'state': 'free_enough'}) + '\n')
                h.write(json.dumps({'section': 'gpu_sample', 'state': 'read', 'used_mib': 9000}) + '\n' + json.dumps({'section': 'gpu_sample', 'state': 'read', 'used_mib': 9100}) + '\n')
                h.write(json.dumps({'section': 'gpu_other', 'pid': '42', 'name': 'python', 'memory_mib': '15000', 'uids': [2000]}) + '\n')
            out = subprocess.run([sys.executable, '-I', '-S', py, sl, tl, jo], capture_output=True, text=True, check=True).stdout
            self.assertIn('step_rows_read_first500=500 finite=500 not_finite_or_unreadable=0', out)  # the NaN at row 550 is past the first 500
            self.assertIn('"median": 0.115', out)
            self.assertIn('observed_peak_used_mib=9100', out)
            self.assertIn('others_on_card distinct=1', out)
            self.assertIn('"free_enough": 1', out)
        finally:
            shutil.rmtree(tmp)


if __name__ == '__main__':
    unittest.main()

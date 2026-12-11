"""CL129 seed-3 version (from CL128 formal_241_corun; ruling RULINGS_2026-11-10_1532_seed1_stays_seed3.md, 3389ca5f...; changes in CHANGES.md,
diff in DIFF_corun_to_seed3.diff): seed 20261008, run formal-s20261008-v1, deploy dir and write domain task_CL129_formal_s20261008, --data-order-seed
20261008 allowed, and --gpu-bus may only be GPU0 00000000:02:00.0 (GPU1 runs seed 2 and is never chosen): the start script checks GPU0 only; GPU0 with
>= 16384 MiB free and no MPS -> start; otherwise GPU0 is bound and the job waits (wait.limit 86,400 s), whatever GPU1 shows.
The CL128 text follows; where it says GPU1 / seed 2 / 20261007 / task_CL125, read GPU0 / seed 3 / 20261008 / task_CL129.

CL128 co-run version (ruling RULINGS_2026-11-10_1401_corun.md, c4ffd585...; changes in CHANGES.md, diff in DIFF_formal_241_to_corun.diff):
the start script takes the first allowed card (GPU1 then GPU0) with memory.total - memory.used >= 16384 MiB and no MPS; when none qualifies it
does not STOP but binds GPU1 (the first allowed card) and starts the job, which waits for >= 16384 MiB free (job_formal_local.py).  The payload
carries the threshold (corun); the start script writes the card it picked and both cards' state at start to job/start_gpu.txt.
Read "first idle one" below as that rule.

CL125 B: the formal payload for seed 2 (20261007) on 10.4.42.241, and the one-shot start script.  PREPARED ONLY: nothing here is run
on a server, and the three rulings are the user's.  Every one must be given on the command line; a missing or malformed one is refused.
Copied from CL123 formal_139/make_formal_payload_139.py (1064e4d7...) and changed for 241; the diff is DIFF_formal_139_to_241.diff.

  python -B formal_241/make_formal_payload_241.py --data-order-seed {20261006|20261007} --cpu-numerics-env {null|JSON map}
                                                  --gpu-bus 00000000:04:00.0[,00000000:02:00.0] --first-seed-lineage-sha256 <64 hex> [--entry-revision rev11|rev12]
-> formal_241/out/formal-s20261007-v1/ {job_payload.<bus>.json, job.<bus>.json (one pair per allowed card), formal_application.json, frozen_roots.json,
   start_241.sh, MADE.json}, exclusively.

--gpu-bus is the GPU ruling: the cards the run may use, in the order they are tried at start: GPU1 00000000:04:00.0 first, then GPU0
00000000:02:00.0 (one or both, never in the other order).  The payload binds the bus, so one payload is made per allowed card; the start
script takes the first idle one (memory.used < 1000 MiB and no compute process) and deploys its payload; none idle -> STOP.

--first-seed-lineage-sha256 is a fourth input the entry itself requires for any seed other than 20261006 (rev11 entry_config.check_seed and
formal_problems): the SHA of the seed-1 main-chain RUN_LINEAGE.jsonl.  Handled as CL123 formal_139 does (D13 there): required, never filled
by the tool.  Which state of that file (seed 1 is still running on 243) is the user's.
--entry-revision defaults to rev11 for a null cpu_numerics_env (the sandbox-tested entry) and must be rev12 for a map.

Paths: data/project root /mnt/evo/thsxw/unitraj_av2_v1 (NVMe; CL116 env + code, CL116 root 0001, CL125 roots 0002-0020); outputs on the
/home HDD (sdb1), so the checkpoints and logs survive a clean-up of /mnt/evo: deploy dir /home/thsxw/unitraj_formal/code/task_CL125_formal_s20261007,
write domain /home/thsxw/unitraj_formal/runtime/task_CL125_formal_s20261007; run identity formal-s20261007-v1.
Local budget (for the output disk /home): quota 4,294,967,296 B (= the seed-1 reservation); floor 150,000,000,000 B (= the CL118/CL123 floor
on a shared data disk; see REPORT_CL125 / DECISIONS for the basis)."""
import argparse
import base64
import hashlib
import json
import os
import re
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
TASK = os.path.dirname(HERE)
T5 = os.path.dirname(TASK)
CL123 = os.path.join(T5, 'cl123_seed2_139_prep')
TEMPLATE = os.path.join(T5, 'cl117_port_entry', 'formal_template_rev11.json')
TEMPLATE_SHA = '41aa785d7f2eaf8f657e70d86071ba871ec8322b4724cc1aeeb7abd882ed4775'
PAYLOAD_JSON = os.path.join(T5, 'cl107_formal_v3', 'evidence', 'formal', 'attempt_01', 'PAYLOAD.json')
PAYLOAD_JSON_SHA = 'e222075394798db547fcc7301914707e7dce61118f5cd9d7c99dc925828601af'
EXPECTED_H5 = os.path.join(T5, 'cl118_transfer_243_to_139', 'tool', 'expected_h5.sha256')
EXPECTED_H5_SHA = '5c3b7347f79ea67460312e352522546d30c3f7d58bfe99a4ad9999e7236857db'
H5_STAT = os.path.join(T5, 'cl125_transfer_139_to_241', 'evidence', 'h5_stat_241.txt')  # CL125 A: size and mtime of the 40 files on 241 (CL128: read from CL125, not copied)
H5_STAT_SHA = 'a70434ec0ecdefb2f3366316419c149b2c6ba29ebe3e2b1376b865ce5012bc25'  # CL128: SHA256SUMS_CL125.txt
H5_STAT_139 = os.path.join(CL123, 'evidence', 'h5_stat_139.txt')  # sizes must agree with the 139 source
SRC = {'rev11': os.path.join(T5, 'cl117_port_entry', 'rev11', 'src'), 'rev12': os.path.join(CL123, 'rev12', 'src')}
JOB = os.path.join(HERE, 'job_formal_local.py')
ENTRY_FILES = ('entry_budget.py', 'entry_checkpoint.py', 'entry_config.py', 'entry_determinism.py', 'entry_env.py', 'entry_launcher.py', 'entry_ledger.py',
               'entry_lr_adapter.py', 'entry_samples.py', 'entry_stop.py', 'entry_verification.py', 'lineage_check.py', 'train_entry.py')
SEED = 20261008  # CL129: seed 3
RUN_ID = 'formal-s20261008-v1'  # CL129
P = '/mnt/evo/thsxw/unitraj_av2_v1'
OUT_ROOT = '/home/thsxw/unitraj_formal'
SPACE_PATH = '/home/thsxw'  # an existing directory on the output disk; df reads its filesystem before anything is made
DDIR = OUT_ROOT + '/code/task_CL129_formal_s20261008'  # CL129
WD = OUT_ROOT + '/runtime/task_CL129_formal_s20261008'  # CL129
PY = P + '/env/miniforge3/envs/unitraj_cu128/bin/python'
QUOTA = 4_294_967_296
FLOOR = 150_000_000_000
GPUS_241 = {'00000000:04:00.0': 1, '00000000:02:00.0': 0}  # CL123 #87 / CL125 launch: GPU1 04:00.0, GPU0 02:00.0 (nvidia-smi index = PCI bus order)
GPU_ORDER = ('00000000:04:00.0', '00000000:02:00.0')  # tried in this order at start
SEED3_ALLOWED_BUSES = ('00000000:02:00.0',)  # CL129: GPU0 only; GPU1 (00000000:04:00.0) runs seed 2 and may not be chosen
SEED2_JOB_PID = 1466080  # CL129 step 4: seed 2's job (CL128), looked at with ps only, before and after the start; never touched
MIN_FREE_MIB = 16384  # CL128 co-run ruling: a card qualifies with memory.total - memory.used >= 16 GiB and no MPS
MPS_NAME = 'nvidia-cuda-mps-server'  # the template's mps_name (the job's MPS test)
FROZEN_MANIFEST_SRC = P + '/code/task_CL107_formal_v3/frozen/frozen_h_manifest.jsonl'  # the CL116 copy of the seed-1 deploy, read only
FROZEN_MANIFEST_SHA = 'b7f960c464738ae31cb6e056e40384ed58268460a2c4a4ba26c4a1897e41ba51'  # CL107 job.json frozen_sha
VERIFY = '/mnt/evo/thsxw/cl125_transfer/verify.txt'
CPU_KEYS = ('ATEN_CPU_CAPABILITY', 'MKL_CBWR')
CPU_CAPS = ('avx2', 'avx512', 'default')
FORBIDDEN_SEGMENTS = ('dev', 'val', 'validation')
DENY_ALL = re.compile(r"\b(sudo|su|pkill|killall|reboot|shutdown|systemctl|nvidia-smi\s+-(r|pm|c|lgc|pl))\b")  # the CL123 wrapper's deny words


def sha(data):
    return hashlib.sha256(data).hexdigest()


def read_bound(path, want):
    with open(path, 'rb') as handle:
        data = handle.read()
    if sha(data) != want:
        sys.exit('STOP: %s is %s, not %s' % (path, sha(data), want))
    return data


def jbytes(doc, indent=1):
    return (json.dumps(doc, ensure_ascii=False, indent=indent, sort_keys=True) + '\n').encode('utf-8')


def substitute(node, table):
    if isinstance(node, str):
        for k, v in table.items():
            node = node.replace(k, v)
        return node
    if isinstance(node, list):
        return [substitute(x, table) for x in node]
    if isinstance(node, dict):
        return {k: substitute(v, table) for k, v in node.items()}
    return node


def entry_template(revision):
    """The revision's own entry_config.template(), in a fresh interpreter so two revisions never share a module."""
    code = 'import json,sys; sys.path.insert(0, sys.argv[1]); import entry_config; sys.stdout.write(json.dumps(entry_config.template(), ensure_ascii=False))'
    env = dict(os.environ, PYTHONIOENCODING='utf-8')  # CL125: the child's stdout is UTF-8 whatever the local code page (Windows: GBK)
    out = subprocess.run([sys.executable, '-B', '-c', code, SRC[revision]], capture_output=True, check=True, stdin=subprocess.DEVNULL, env=env)
    return json.loads(out.stdout.decode('utf-8'))


def parse_cpu(text):
    if text == 'null':
        return None
    try:
        value = json.loads(text)
    except ValueError:
        raise SystemExit('REFUSED: --cpu-numerics-env must be null or a JSON map')
    if not isinstance(value, dict) or set(value) - set(CPU_KEYS) or not all(isinstance(v, str) and v for v in value.values()):
        raise SystemExit('REFUSED: --cpu-numerics-env keys may only be %s, values nonempty strings' % (CPU_KEYS,))
    if 'ATEN_CPU_CAPABILITY' in value and value['ATEN_CPU_CAPABILITY'] not in CPU_CAPS:
        raise SystemExit('REFUSED: ATEN_CPU_CAPABILITY must be one of %s' % (CPU_CAPS,))
    return value


def parse_gpus(text):
    buses = text.split(',')
    if not buses or len(set(buses)) != len(buses) or any(b not in GPUS_241 for b in buses):
        raise SystemExit('REFUSED: --gpu-bus must list cards of 241 (%s), each once' % (list(GPU_ORDER),))
    if [b for b in GPU_ORDER if b in buses] != buses:
        raise SystemExit('REFUSED: --gpu-bus order must be GPU1 00000000:04:00.0 before GPU0 00000000:02:00.0')
    if buses != list(SEED3_ALLOWED_BUSES):  # CL129: seed 3 uses GPU0 only, never GPU1 (seed 2 runs there)
        raise SystemExit('REFUSED: --gpu-bus for seed 3 must be GPU0 00000000:02:00.0 only (GPU1 runs seed 2)')
    return buses


def parse_args(argv):
    ap = argparse.ArgumentParser(description='CL129 formal payload for seed 20261008 on 241 GPU0 (from CL125/CL128)')
    ap.add_argument('--data-order-seed', required=True, type=int, help='D2: 20261006 (the seed-1 order) or 20261008 (its own order; CL129 ruling: 20261008)')
    ap.add_argument('--cpu-numerics-env', required=True, help='null, or a JSON map of ATEN_CPU_CAPABILITY / MKL_CBWR')
    ap.add_argument('--gpu-bus', required=True, help='CL129: 00000000:02:00.0 (GPU0) only')
    ap.add_argument('--first-seed-lineage-sha256', required=True, help='SHA-256 of the seed-1 RUN_LINEAGE.jsonl the entry is to record')
    ap.add_argument('--entry-revision', choices=('rev11', 'rev12'))
    ap.add_argument('--out-root', default=os.path.join(HERE, 'out'))
    args = ap.parse_args(argv)
    if args.data_order_seed not in (20261006, 20261008):  # CL129: 20261008 allowed (its own order), in place of 20261007
        raise SystemExit('REFUSED: --data-order-seed must be 20261006 or 20261008')
    args.buses = parse_gpus(args.gpu_bus)
    if not re.fullmatch(r'[0-9a-f]{64}', args.first_seed_lineage_sha256):
        raise SystemExit('REFUSED: --first-seed-lineage-sha256 must be 64 lowercase hex digits')
    args.cpu = parse_cpu(args.cpu_numerics_env)
    revision = args.entry_revision or ('rev11' if args.cpu is None else 'rev12')
    if args.cpu is not None and revision != 'rev12':
        raise SystemExit('REFUSED: a cpu_numerics_env map needs the rev12 entry')
    args.revision = revision
    return args


def frozen_roots(roots, basis_path):
    """The frozen root record the entry reads, the CL94 shape (seg_tool.do_frozen / remote_formal_start): one row per root, in root order."""
    return {'schema': 'cl94-frozen-roots-v1', 'roots': [{'root_id': r['root_id'], 'artifact_sha256': r['artifact_sha256'], 'h5_name': '0.h5', 'file_list_sha256': r['file_list_sha256'],
                                                         'acceptance': {'state': r['acceptance_state'], 'basis': {'path': basis_path, 'sha256': r['basis']['sha256']}}} for r in roots]}


def check_paths():
    for path in (DDIR, WD):
        segs = path.strip('/').split('/')
        if any(s.lower() in FORBIDDEN_SEGMENTS for s in segs):
            sys.exit('STOP: %s has a dev/val/validation path segment' % path)
        if not path.startswith(SPACE_PATH + '/') or path.startswith('/mnt/evo'):
            sys.exit('STOP: %s is not on the /home output disk' % path)


def read_h5_stat(lists):
    """h5_stat_241.txt: 40 lines 'size mtime name' in expected_h5 order; sizes equal to the 139 source (h5_stat_139.txt)."""
    if not os.path.isfile(H5_STAT):
        sys.exit('STOP: %s missing (CL125 part A writes it after verify 40/40 OK)' % H5_STAT)
    h5_stat = open(H5_STAT, 'rb').read().decode('utf-8')
    if H5_STAT_SHA is not None and sha(h5_stat.encode('utf-8')) != H5_STAT_SHA:  # CL128: the CL125 file is bound by its manifest SHA
        sys.exit('STOP: %s is not the CL125 h5_stat_241.txt (%s)' % (H5_STAT, H5_STAT_SHA))
    rows = [l.split() for l in h5_stat.splitlines()]
    if len(lists) != 40 or len(rows) != 40 or [r[2] if len(r) == 3 else None for r in rows] != lists:
        sys.exit('STOP: h5_stat_241.txt does not list the 40 files of expected_h5.sha256 in order')
    src = {l.split()[2]: l.split()[0] for l in open(H5_STAT_139, encoding='utf-8').read().splitlines()}
    bad = [r[2] for r in rows if src.get(r[2]) != r[0]]
    if bad:
        sys.exit('STOP: sizes on 241 differ from 139 for %s' % bad[:3])
    return h5_stat


def build(args, h5_stat=None):
    check_paths()
    template = json.loads(read_bound(TEMPLATE, TEMPLATE_SHA))
    start = json.loads(read_bound(PAYLOAD_JSON, PAYLOAD_JSON_SHA))
    addendum = base64.b64decode(start['payload_fields']['static']['FREEZE_EQUIVALENCE_ADDENDUM_v1_SIGNED.md']['b64'])
    expected_h5 = read_bound(EXPECTED_H5, EXPECTED_H5_SHA).decode('utf-8')
    lists = [l.split(None, 1)[1].strip() for l in expected_h5.splitlines() if l.strip()]
    if h5_stat is None:
        h5_stat = read_h5_stat(lists)
    table = {'${project_root}': P, '${deploy_dir}': DDIR, '${run_id}': RUN_ID}
    doc = substitute(template, table)
    if '${' in json.dumps(doc):
        sys.exit('STOP: a placeholder is left')
    if doc['mps_name'] != MPS_NAME:
        sys.exit('STOP: the template mps_name is %r' % doc['mps_name'])
    entry_code = {n: sha(open(os.path.join(SRC[args.revision], n), 'rb').read()) for n in ENTRY_FILES}
    base_common = dict(doc['fields'])
    base_common.update(seed=SEED, first_seed_lineage_sha256=args.first_seed_lineage_sha256, data_order_seed=args.data_order_seed,
                       exp_name='cl125-formal-s%d-v1' % SEED, write_domain=WD, entry_code_sha256=entry_code,
                       local_budget={'quota_bytes': QUOTA, 'free_floor_bytes': FLOOR})
    if args.revision == 'rev12':
        base_common['cpu_numerics_env'] = args.cpu
    application = None
    variants = {}
    for bus in args.buses:
        index = GPUS_241[bus]
        common = dict(base_common, gpu_bus_id=bus)
        missing = sorted(k for k, v in common.items() if v is None and k not in ('ledger_endpoint', 'gpu_allocator_limit_mib', 'cpu_numerics_env'))
        if missing:
            sys.exit('STOP: still null: %s' % missing)
        run = dict(doc['runs'][0], id=RUN_ID, env=dict(doc['runs'][0]['env'], CUDA_VISIBLE_DEVICES=str(index), PYTHONHASHSEED=str(SEED)))
        gpu = dict(doc['gpu_target'], bus_id=bus, index=index, name='NVIDIA GeForce RTX 5090', visible=str(index))
        payload = {'schema': 'cl123-formal-local-job-payload-v1', 'entry_revision': args.revision, 'host': '10.4.42.241', 'hostname': 'newslab-server-241',
                   'common': common, 'roots': doc['roots'], 'samples': doc['samples'], 'batch': doc['batch'], 'target_epochs': doc['target_epochs'],
                   'runs': [run], 'steps': [{'id': RUN_ID, 'kind': 'run'}], 'gpu_target': gpu, 'decisions': doc['decisions'], 'wait': doc['wait'], 'caps': doc['caps'],
                   'mps_name': doc['mps_name'], 'rng_sources': doc['rng_sources'], 'ledger': None, 'parent': None, 'deploy_dir': DDIR, 'write_domain': WD, 'interpreter': PY,
                   'template': entry_template(args.revision),
                   'corun': {'min_free_mib': MIN_FREE_MIB, 'bus_order': list(args.buses), 'fallback_bus': args.buses[0],
                             'rule': 'start when the bound card has memory.total - memory.used >= min_free_mib and no end state; others on the card do not make the job wait; none qualifying at start -> the first allowed card is bound and the job waits (wait.limit)',
                             'ruling': 'RULINGS_2026-11-10_1401_corun.md c4ffd585faa6496d514c9d31d2de8e06866428974836569233c97165229b9df7',
                             'start_record': 'job/start_gpu.txt (written by the start script: the card picked, both cards memory.used/memory.total and the number of compute processes on each)'},
                   'rulings': {'data_order_seed': args.data_order_seed, 'cpu_numerics_env': args.cpu, 'gpu_bus_id': bus, 'gpu_bus_allowed': list(args.buses),
                               'first_seed_lineage_sha256': args.first_seed_lineage_sha256, 'entry_revision': args.revision},
                   'local_budget_basis': {'quota_bytes': 'the seed-1 formal reservation (job_payload runs[0].reservation, 4 GiB)',
                                          'free_floor_bytes': 'the CL118/CL123 floor on a shared data disk, applied to the output disk /home (sdb1) of 241'}}
        app = {'schema': 'cl99-formal-run-application-v1', 'stage_name': 'autobot_training', 'formal_stage_cap_bytes': common['formal_stage_cap_bytes'],
               'decisions': doc['decisions'], 'preregistered_recovery_reasons': common['preregistered_recovery_reasons'],
               'runs': [{'run_identity': RUN_ID, 'output_dir': WD + '/' + RUN_ID, 'devices': run['devices'], 'budget_reservation_bytes': run['reservation'],
                         'budget_save_hard_limit_bytes': common['budget_save_hard_limit_bytes'], 'budget_log_reserve_bytes': common['budget_log_reserve_bytes'],
                         'budget_recovery_copy_reserve_bytes': common['budget_recovery_copy_reserve_bytes'],
                         'budget_failure_retention_reserve_bytes': common['budget_failure_retention_reserve_bytes'],
                         'budget_verification_reserve_bytes': common['budget_verification_reserve_bytes'], 'controlled_stop': {'control_path': run['control_path']},
                         'load_num_workers': common['load_num_workers'], 'gpu_allocator_limit_mib': common['gpu_allocator_limit_mib'], 'seed': SEED}]}
        if application is not None and jbytes(app) != jbytes(application):
            sys.exit('STOP: formal_application differs between cards')
        application = app
        variants[bus] = {'index': index, 'payload': payload}
    roots_doc = frozen_roots(doc['roots'], DDIR + '/frozen/FREEZE_EQUIVALENCE_ADDENDUM_v1_SIGNED.md')
    files = {'frozen/formal_application.json': jbytes(application), 'frozen/frozen_roots.json': jbytes(roots_doc),
             'frozen/FREEZE_EQUIVALENCE_ADDENDUM_v1_SIGNED.md': addendum}
    frozen_sha = {'FREEZE_EQUIVALENCE_ADDENDUM_v1_SIGNED.md': sha(addendum), 'formal_application.json': sha(files['frozen/formal_application.json']),
                  'frozen_h_manifest.jsonl': FROZEN_MANIFEST_SHA, 'frozen_roots.json': sha(files['frozen/frozen_roots.json'])}
    for bus, v in variants.items():
        v['files'] = {'job/job_payload.json': jbytes(v['payload'])}
        v['files']['job/job.json'] = jbytes({'schema': 'cl99-formal-job-v1', 'frozen_sha': frozen_sha, 'job_payload_sha256': sha(v['files']['job/job_payload.json'])})
    for n in ENTRY_FILES:
        files[n] = open(os.path.join(SRC[args.revision], n), 'rb').read()
    files['job_formal_local.py'] = open(JOB, 'rb').read()
    want_lists = {l.split(None, 1)[1].strip(): l.split(None, 1)[0] for l in expected_h5.splitlines() if l.strip() and l.strip().endswith('file_list.pkl')}
    for r in doc['roots']:  # the bound file_list SHAs are the CL118 expected ones
        name = r['h5_dir'].rsplit('/', 1)[1] + '/file_list.pkl'
        if want_lists.get(name) != r['file_list_sha256']:
            sys.exit('STOP: %s: template %s, CL118 %s' % (name, r['file_list_sha256'], want_lists.get(name)))
    header = {'P': P, 'DDIR': DDIR, 'WD': WD, 'PY': PY, 'H5DIR': P + '/data/h5_trainorder', 'VERIFY': VERIFY, 'FROZEN_SRC': FROZEN_MANIFEST_SRC,
              'SPACE_PATH': SPACE_PATH, 'FLOOR': str(FLOOR), 'QUOTA': str(QUOTA)}
    return variants, files, frozen_sha, want_lists, h5_stat, header


def body(variants, files, frozen_sha, want_lists, h5_stat, frozen_manifest_sha=FROZEN_MANIFEST_SHA):
    """The script after its header.  The control flow is the same whatever the header's paths; the local tests render it with temporary
    paths and their own small data blocks (H5 stat lines, file_list SHAs, frozen manifest SHA), since 481 GB cannot be made locally."""
    cands = ' '.join('%s=%d' % (bus, v['index']) for bus, v in variants.items())  # in the ruling's order (GPU1 first)
    first_bus = next(iter(variants))  # CL128: bound when no allowed card qualifies (GPU1 when it is allowed)
    out = ['echo "=== gpu (checked first)"; nvidia-smi < /dev/null 2>&1 | head -30',
           'nvidia-smi --query-gpu=index,pci.bus_id,uuid,memory.used --format=csv < /dev/null 2>&1; nvidia-smi --query-compute-apps=gpu_uuid,pid,process_name,used_memory --format=csv < /dev/null 2>&1',
           'echo "=== host"; hostname < /dev/null; date -Is < /dev/null',
           'echo "=== seed 2 before (CL129, read only: ps of its job pid %d)"; ps -o pid,etime,stat,cmd -p %d < /dev/null || echo "seed-2 job pid %d not listed"' % (SEED2_JOB_PID, SEED2_JOB_PID, SEED2_JOB_PID),
           'echo "=== 1 target directories"',
           'if [ -e "$DDIR" ] || [ -e "$WD" ]; then echo "STOP: target directory already exists: $DDIR or $WD"; echo "=== end"; exit 3; fi',
           'echo "=== 2 the card (CL128 co-run): allowed cards in order, the first with memory.total - memory.used >= %d MiB and no MPS; none -> bind %s and the job waits"' % (MIN_FREE_MIB, first_bus),
           'PICK=""; SNAP="min_free_mib=%d"' % MIN_FREE_MIB,
           'for cand in %s; do' % cands,
           '  want=${cand%=*}; idx=${cand#*=}',
           '  bus=$(nvidia-smi --id="$idx" --query-gpu=pci.bus_id --format=csv,noheader < /dev/null 2>/dev/null | tr -d \' \')',
           '  used=$(nvidia-smi --id="$idx" --query-gpu=memory.used --format=csv,noheader,nounits < /dev/null 2>/dev/null | tr -d \' \')',
           '  total=$(nvidia-smi --id="$idx" --query-gpu=memory.total --format=csv,noheader,nounits < /dev/null 2>/dev/null | tr -d \' \')',
           '  uuid=$(nvidia-smi --id="$idx" --query-gpu=uuid --format=csv,noheader < /dev/null 2>/dev/null | tr -d \' \')',
           '  napps=$(nvidia-smi --query-compute-apps=gpu_uuid --format=csv,noheader < /dev/null 2>/dev/null | tr -d \' \' | grep -c "^$uuid$")',
           '  mps_apps=$(nvidia-smi --query-compute-apps=gpu_uuid,process_name --format=csv,noheader < /dev/null 2>/dev/null | tr -d \' \' | grep "^$uuid," | grep -c "%s")' % MPS_NAME,
           '  mps_rows=$(nvidia-smi < /dev/null 2>/dev/null | sed -n \'/Processes:/,$p\' | grep -E "^[|][[:space:]]*$idx[[:space:]]+[^[:space:]]+[[:space:]]+[^[:space:]]+[[:space:]]+[0-9]+[[:space:]]" | grep -cE "^[|][[:space:]]*[0-9]+[[:space:]]+[^[:space:]]+[[:space:]]+[^[:space:]]+[[:space:]]+[0-9]+[[:space:]]+[^[:space:]]*M|%s")' % MPS_NAME,
           '  free=""; case "$used$total" in ""|*[!0-9]*) ;; *) if [ -n "$used" ] && [ -n "$total" ]; then free=$((total - used)); fi;; esac',
           '  line="gpu$idx bus=$bus used_mib=$used total_mib=$total free_mib=$free compute_apps=$napps mps_apps=$mps_apps mps_rows=$mps_rows"; echo "$line"; SNAP="$SNAP"$\'\\n\'"$line"',
           '  if [ "$bus" != "$want" ]; then echo "STOP: card $idx is on bus $bus, the ruling names $want"; echo "=== end"; exit 3; fi',
           '  if [ -z "$PICK" ] && [ -n "$free" ] && [ "$free" -ge %d ] && [ "$mps_apps" -eq 0 ] && [ "$mps_rows" -eq 0 ]; then PICK=$want; echo "gpu$idx qualifies"; elif [ -z "$PICK" ]; then echo "gpu$idx does not qualify"; fi' % MIN_FREE_MIB,
           'done',
           'if [ -n "$PICK" ]; then REASON=qualified; else PICK=%s; REASON=none_qualified_bound_first_card_job_waits; echo "no allowed card qualifies (not a stop): bound to $PICK, the job waits for >= %d MiB free"; fi' % (first_bus, MIN_FREE_MIB),
           'SNAP="$SNAP"$\'\\n\'"picked_bus=$PICK reason=$REASON"',
           'echo "picked_bus=$PICK reason=$REASON"',
           'echo "=== 3 space on the output disk"; df -B1 "$SPACE_PATH" < /dev/null',
           'AVAIL=$(df -B1 --output=avail "$SPACE_PATH" < /dev/null | tail -1 | tr -d \' \'); echo "avail=$AVAIL floor=$FLOOR quota=$QUOTA"',
           'if [ -z "$AVAIL" ] || [ "$AVAIL" -lt "$FLOOR" ]; then echo "STOP: available space below the floor"; echo "=== end"; exit 3; fi',
           'if [ $((AVAIL - QUOTA)) -lt "$FLOOR" ]; then echo "STOP: available space minus the quota is below the floor (the entry would refuse)"; echo "=== end"; exit 3; fi',
           'echo "=== 4 H5: CL125 verify.txt 40/40 OK, and size + mtime of the 40 files as recorded in h5_stat_241.txt (no SHA of 481 GB at start)"',
           'ok=$(grep -c \': OK$\' "$VERIFY" < /dev/null); lines=$(wc -l < "$VERIFY"); echo "verify ok=$ok lines=$lines"',
           'if [ "$ok" != 40 ] || [ "$lines" != 40 ]; then echo "STOP: verify.txt is not 40/40 OK"; echo "=== end"; exit 3; fi',
           "STAT_WANT=$(cat <<'STAT_EOF'\n%sSTAT_EOF\n)" % h5_stat,
           'STAT_NOW=$(cd "$H5DIR" && stat -c \'%%s %%Y %%n\' %s < /dev/null)' % ' '.join(l.split()[2] for l in h5_stat.splitlines()),
           'if [ "$STAT_NOW" != "$STAT_WANT" ]; then echo "STOP: size or mtime of the H5 files differs from the h5_stat_241 record"; diff <(echo "$STAT_WANT") <(echo "$STAT_NOW") < /dev/null | head -20; echo "=== end"; exit 3; fi',
           'echo "h5 stat: 40 files as recorded"',
           'echo "=== 5 file_list.pkl SHA-256 (20 roots)"']
    out.append("LISTS_WANT=$(cat <<'LIST_EOF'\n%sLIST_EOF\n)" % ''.join('%s  %s\n' % (want_lists[n], n) for n in sorted(want_lists)))
    out.append('LISTS_NOW=$(cd "$H5DIR" && sha256sum %s < /dev/null | sed \'s/ [*]/  /\')' % ' '.join(sorted(want_lists)))  # one line format on every coreutils build
    out.append('if [ "$LISTS_NOW" != "$LISTS_WANT" ]; then echo "STOP: a file_list.pkl differs"; echo "=== end"; exit 3; fi')
    out.append('echo "file_list.pkl: 20/20 as bound"')
    out.append('echo "=== 6 the frozen H manifest source (CL107 deploy copied by CL116)"')
    out.append('fm=$(sha256sum "$FROZEN_SRC" < /dev/null | cut -c1-64); echo "frozen_src=$fm"')
    out.append('if [ "$fm" != "%s" ]; then echo "STOP: the frozen H manifest source differs"; echo "=== end"; exit 3; fi' % frozen_manifest_sha)
    out.append('echo "=== 7 deploy (first write)"')
    out.append('mkdir -p "$WD" "$(dirname "$DDIR")" < /dev/null && mkdir "$DDIR" "$DDIR/frozen" "$DDIR/configs" "$DDIR/logs" "$DDIR/job" "$DDIR/control" < /dev/null || { echo "STOP: mkdir"; echo "=== end"; exit 3; }')
    for name, data in sorted(files.items()):
        out.append('base64 -d > "$DDIR/%s" <<\'B64_EOF\'\n%sB64_EOF' % (name, base64.encodebytes(data).decode('ascii')))
    out.append('case "$PICK" in')
    for bus, v in variants.items():
        f = v['files']
        out.append('%s)' % bus)
        for name in sorted(f):
            out.append('base64 -d > "$DDIR/%s" <<\'B64_EOF\'\n%sB64_EOF' % (name, base64.encodebytes(f[name]).decode('ascii')))
        out.append('PSHA=%s; JSHA=%s ;;' % (sha(f['job/job_payload.json']), sha(f['job/job.json'])))
    out.append('*) echo "STOP: no payload for $PICK"; echo "=== end"; exit 3 ;;')
    out.append('esac')
    out.append('cp "$FROZEN_SRC" "$DDIR/frozen/frozen_h_manifest.jsonl" < /dev/null')
    want = dict(('%s' % n, sha(d)) for n, d in files.items())
    want['frozen/frozen_h_manifest.jsonl'] = frozen_manifest_sha
    out.append("DEPLOY_WANT=$(cat <<'SHA_EOF'\n%sSHA_EOF\n)" % ''.join('%s  %s\n' % (want[n], n) for n in sorted(want)))
    out.append('DEPLOY_NOW=$(cd "$DDIR" && sha256sum %s < /dev/null | sed \'s/ [*]/  /\')' % ' '.join(sorted(want)))
    out.append('JOB_NOW=$(cd "$DDIR" && sha256sum job/job.json job/job_payload.json < /dev/null | sed \'s/ [*]/  /\')')
    out.append('JOB_WANT=$(printf \'%s  job/job.json\\n%s  job/job_payload.json\' "$JSHA" "$PSHA")')
    out.append('if [ "$DEPLOY_NOW" != "$DEPLOY_WANT" ] || [ "$JOB_NOW" != "$JOB_WANT" ]; then echo "STOP: deployed bytes differ (the directory is left for audit; no job started)"; echo "=== end"; exit 3; fi')
    out.append('printf \'%s\\n\' "$SNAP" > "$DDIR/job/start_gpu.txt" < /dev/null || { echo "STOP: start_gpu.txt"; echo "=== end"; exit 3; }')  # CL128: the start record of the cards
    out.append('chmod 0444 "$DDIR"/*.py "$DDIR"/frozen/* "$DDIR"/job/*.json "$DDIR/job/start_gpu.txt" < /dev/null')
    out.append('echo "deployed: %d files + job pair as bound; card $PICK; payload $PSHA; job $JSHA"' % len(want))
    out.append('echo "--- job/start_gpu.txt"; cat "$DDIR/job/start_gpu.txt" < /dev/null')
    out.append('echo "=== 8 start the job, detached (nohup setsid; stdin /dev/null)"')
    out.append('cd "$DDIR" || { echo "STOP: cd"; echo "=== end"; exit 3; }')
    out.append('nohup setsid env -u ATEN_CPU_CAPABILITY -u MKL_CBWR "$PY" -B -I -S "$DDIR/job_formal_local.py" "$DDIR/job/job_payload.json" "$PSHA" "$DDIR/job/job.json" "$JSHA" < /dev/null > "$DDIR/job/job.out" 2> "$DDIR/job/job.err" &')
    out.append('JPID=$!; echo "job_pid=$JPID"; echo "$JPID" > "$DDIR/job/job.pid"')
    out.append('sleep 10 < /dev/null')
    out.append('echo "=== after 10 s"; ps -o pid,pgid,sid,etime,stat,cmd -u "$(id -un)" < /dev/null | grep -E \'job_formal_local|train_entry|entry_launcher\' | grep -v grep')
    out.append('echo "--- STATUS (job.out tail)"; tail -c 6000 "$DDIR/job/job.out" < /dev/null; echo; echo "--- job.err tail"; tail -c 2000 "$DDIR/job/job.err" < /dev/null; [ -e "$DDIR/job/terminal.json" ] && cat "$DDIR/job/terminal.json" < /dev/null || echo "terminal.json not present"')
    out.append('echo "=== seed 2 after (CL129, read only: ps of its job pid %d)"; ps -o pid,etime,stat,cmd -p %d < /dev/null || echo "seed-2 job pid %d not listed"' % (SEED2_JOB_PID, SEED2_JOB_PID, SEED2_JOB_PID))
    out.append('echo "=== end"')
    return '\n'.join(out) + '\n'


def head(vars_):
    lines = ['#!/usr/bin/env bash', '# CL129 seed-3 formal start on 241 GPU0 (from CL128/CL125): seed 20261008, one-shot; checks, deploys, starts job_formal_local.py detached.',
             'set -u', 'export LC_ALL=C']
    lines += ['%s=%s' % (k, vars_[k]) for k in ('P', 'DDIR', 'WD', 'PY', 'H5DIR', 'VERIFY', 'FROZEN_SRC', 'SPACE_PATH', 'FLOOR', 'QUOTA')]
    return '\n'.join(lines) + '\n'


def main(argv=None):
    args = parse_args(argv)
    variants, files, frozen_sha, want_lists, h5_stat, header = build(args)
    out = os.path.join(args.out_root, RUN_ID)
    os.makedirs(out, exist_ok=False)
    text = head(header) + body(variants, files, frozen_sha, want_lists, h5_stat)
    if DENY_ALL.search(text):  # kept free of the CL123 sandbox wrapper's deny words, as every CL123 script
        sys.exit('STOP: the start script trips the wrapper deny pattern')
    made = {}
    items = [('formal_application.json', files['frozen/formal_application.json']), ('frozen_roots.json', files['frozen/frozen_roots.json'])]
    for bus, v in variants.items():
        items += [('job_payload.%s.json' % bus.replace(':', '_'), v['files']['job/job_payload.json']), ('job.%s.json' % bus.replace(':', '_'), v['files']['job/job.json'])]
    items.append(('start_241.sh', text.encode('utf-8')))
    for name, data in items:
        with open(os.path.join(out, name), 'xb') as handle:
            handle.write(data)
        made[name] = sha(data)
    record = {'rulings': {'data_order_seed': args.data_order_seed, 'cpu_numerics_env': args.cpu, 'gpu_bus_allowed': list(args.buses),
                          'first_seed_lineage_sha256': args.first_seed_lineage_sha256, 'entry_revision': args.revision},
              'files_sha256': made, 'h5_stat_241_sha256': sha(h5_stat.encode('utf-8')),
              'body_sha256': sha(body(variants, files, frozen_sha, want_lists, h5_stat).encode('utf-8')),
              'run_id': RUN_ID, 'deploy_dir': DDIR, 'write_domain': WD, 'notice': 'prepared only; run_formal_241.py needs EXPECTED_START_SHA written after approval'}
    with open(os.path.join(out, 'MADE.json'), 'xb') as handle:
        handle.write(jbytes(record))
    for name, digest in sorted(made.items()):
        print('%s %s' % (digest, name))
    return 0


if __name__ == '__main__':
    sys.exit(main())

"""CL123 W9: the formal payload for seed 2 (20261007) on 10.4.42.139, and the one-shot start script.  PREPARED ONLY: nothing here is run
on a server, and the three rulings are the user's.  Every one must be given on the command line; a missing or malformed one is refused.

  python -B formal_139/make_formal_payload_139.py --data-order-seed {20261006|20261007} --cpu-numerics-env {null|JSON map}
                                                  --gpu-bus 00000000:01:00.0 --first-seed-lineage-sha256 <64 hex> [--entry-revision rev11|rev12]
-> formal_139/out/formal-s20261007-v1/ {job_payload.json, job.json, formal_application.json, frozen_roots.json, start_139.sh, MADE.json}, exclusively.

--first-seed-lineage-sha256 is a fourth input the entry itself requires for any seed other than 20261006 (rev11 entry_config.check_seed and
formal_problems): the SHA of the seed-1 main-chain RUN_LINEAGE.jsonl.  Which state of that file (seed 1 is still running) is the user's.
--entry-revision defaults to rev11 for a null cpu_numerics_env (the sandbox-tested entry) and must be rev12 for a map.

Paths (the proposal, REPORT_CL123 section 6): project root /mnt/wd/thsxw/unitraj_av2_v1 (the CL118 copy); deploy dir
<root>/code/task_CL123_formal_s20261007; write domain <root>/runtime/task_CL123_formal_s20261007; run identity formal-s20261007-v1.
Local budget: quota 4,294,967,296 B (= the seed-1 reservation); floor 150,000,000,000 B (= the CL118 floor on /mnt/wd)."""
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
TEMPLATE = os.path.join(T5, 'cl117_port_entry', 'formal_template_rev11.json')
TEMPLATE_SHA = '41aa785d7f2eaf8f657e70d86071ba871ec8322b4724cc1aeeb7abd882ed4775'
PAYLOAD_JSON = os.path.join(T5, 'cl107_formal_v3', 'evidence', 'formal', 'attempt_01', 'PAYLOAD.json')
PAYLOAD_JSON_SHA = 'e222075394798db547fcc7301914707e7dce61118f5cd9d7c99dc925828601af'
EXPECTED_H5 = os.path.join(T5, 'cl118_transfer_243_to_139', 'tool', 'expected_h5.sha256')
EXPECTED_H5_SHA = '5c3b7347f79ea67460312e352522546d30c3f7d58bfe99a4ad9999e7236857db'
H5_STAT = os.path.join(TASK, 'evidence', 'h5_stat_139.txt')  # W8: size and mtime of the 40 files, read after CL118 ended
SRC = {'rev11': os.path.join(T5, 'cl117_port_entry', 'rev11', 'src'), 'rev12': os.path.join(TASK, 'rev12', 'src')}
JOB = os.path.join(HERE, 'job_formal_local.py')
ENTRY_FILES = ('entry_budget.py', 'entry_checkpoint.py', 'entry_config.py', 'entry_determinism.py', 'entry_env.py', 'entry_launcher.py', 'entry_ledger.py',
               'entry_lr_adapter.py', 'entry_samples.py', 'entry_stop.py', 'entry_verification.py', 'lineage_check.py', 'train_entry.py')
SEED = 20261007
RUN_ID = 'formal-s20261007-v1'
P = '/mnt/wd/thsxw/unitraj_av2_v1'
DDIR = P + '/code/task_CL123_formal_s20261007'
WD = P + '/runtime/task_CL123_formal_s20261007'
PY = P + '/env/miniforge3/envs/unitraj_cu128/bin/python'
QUOTA = 4_294_967_296
FLOOR = 150_000_000_000
GPUS_139 = {'00000000:01:00.0': 0}  # CL123 sandbox_log #3: 139 has one card
FROZEN_MANIFEST_SRC = P + '/code/task_CL107_formal_v3/frozen/frozen_h_manifest.jsonl'  # the CL118 copy of the seed-1 deploy, read only
FROZEN_MANIFEST_SHA = 'b7f960c464738ae31cb6e056e40384ed58268460a2c4a4ba26c4a1897e41ba51'  # CL107 job.json frozen_sha
VERIFY = '/mnt/wd/thsxw/cl118_transfer/verify.txt'
CPU_KEYS = ('ATEN_CPU_CAPABILITY', 'MKL_CBWR')
CPU_CAPS = ('avx2', 'avx512', 'default')
sys.path.insert(0, os.path.join(TASK, 'sandbox_tool'))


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
    out = subprocess.run([sys.executable, '-B', '-c', code, SRC[revision]], capture_output=True, check=True, stdin=subprocess.DEVNULL)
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


def parse_args(argv):
    ap = argparse.ArgumentParser(description='CL123 formal payload for seed 20261007 on 139 (prepared only)')
    ap.add_argument('--data-order-seed', required=True, type=int, help='D2: 20261006 (the seed-1 order) or 20261007 (its own order)')
    ap.add_argument('--cpu-numerics-env', required=True, help='null, or a JSON map of ATEN_CPU_CAPABILITY / MKL_CBWR')
    ap.add_argument('--gpu-bus', required=True, help='the PCI bus id of the card, e.g. 00000000:01:00.0')
    ap.add_argument('--first-seed-lineage-sha256', required=True, help='SHA-256 of the seed-1 RUN_LINEAGE.jsonl the entry is to record')
    ap.add_argument('--entry-revision', choices=('rev11', 'rev12'))
    ap.add_argument('--out-root', default=os.path.join(HERE, 'out'))
    args = ap.parse_args(argv)
    if args.data_order_seed not in (20261006, 20261007):
        raise SystemExit('REFUSED: --data-order-seed must be 20261006 or 20261007')
    if args.gpu_bus not in GPUS_139:
        raise SystemExit('REFUSED: --gpu-bus %s is not a card of 139 (%s)' % (args.gpu_bus, sorted(GPUS_139)))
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


def build(args):
    template = json.loads(read_bound(TEMPLATE, TEMPLATE_SHA))
    start = json.loads(read_bound(PAYLOAD_JSON, PAYLOAD_JSON_SHA))
    addendum = base64.b64decode(start['payload_fields']['static']['FREEZE_EQUIVALENCE_ADDENDUM_v1_SIGNED.md']['b64'])
    expected_h5 = read_bound(EXPECTED_H5, EXPECTED_H5_SHA).decode('utf-8')
    h5_stat = open(H5_STAT, 'rb').read().decode('utf-8')
    table = {'${project_root}': P, '${deploy_dir}': DDIR, '${run_id}': RUN_ID}
    doc = substitute(template, table)
    if '${' in json.dumps(doc):
        sys.exit('STOP: a placeholder is left')
    index = GPUS_139[args.gpu_bus]
    entry_code = {n: sha(open(os.path.join(SRC[args.revision], n), 'rb').read()) for n in ENTRY_FILES}
    common = dict(doc['fields'])
    common.update(seed=SEED, first_seed_lineage_sha256=args.first_seed_lineage_sha256, data_order_seed=args.data_order_seed, gpu_bus_id=args.gpu_bus,
                  exp_name='cl123-formal-s%d-v1' % SEED, write_domain=WD, entry_code_sha256=entry_code,
                  local_budget={'quota_bytes': QUOTA, 'free_floor_bytes': FLOOR})
    if args.revision == 'rev12':
        common['cpu_numerics_env'] = args.cpu
    missing = sorted(k for k, v in common.items() if v is None and k not in ('ledger_endpoint', 'gpu_allocator_limit_mib', 'cpu_numerics_env'))
    if missing:
        sys.exit('STOP: still null: %s' % missing)
    run = dict(doc['runs'][0], id=RUN_ID, env=dict(doc['runs'][0]['env'], CUDA_VISIBLE_DEVICES=str(index), PYTHONHASHSEED=str(SEED)))
    gpu = dict(doc['gpu_target'], bus_id=args.gpu_bus, index=index, name='NVIDIA GeForce RTX 5090', visible=str(index))
    payload = {'schema': 'cl123-formal-local-job-payload-v1', 'entry_revision': args.revision, 'host': '10.4.42.139', 'hostname': 'newslab-server139',
               'common': common, 'roots': doc['roots'], 'samples': doc['samples'], 'batch': doc['batch'], 'target_epochs': doc['target_epochs'],
               'runs': [run], 'steps': [{'id': RUN_ID, 'kind': 'run'}], 'gpu_target': gpu, 'decisions': doc['decisions'], 'wait': doc['wait'], 'caps': doc['caps'],
               'mps_name': doc['mps_name'], 'rng_sources': doc['rng_sources'], 'ledger': None, 'parent': None, 'deploy_dir': DDIR, 'write_domain': WD, 'interpreter': PY,
               'template': entry_template(args.revision),
               'rulings': {'data_order_seed': args.data_order_seed, 'cpu_numerics_env': args.cpu, 'gpu_bus_id': args.gpu_bus,
                           'first_seed_lineage_sha256': args.first_seed_lineage_sha256, 'entry_revision': args.revision},
               'local_budget_basis': {'quota_bytes': 'the seed-1 formal reservation (job_payload runs[0].reservation, 4 GiB)', 'free_floor_bytes': 'the CL118 floor on /mnt/wd'}}
    application = {'schema': 'cl99-formal-run-application-v1', 'stage_name': 'autobot_training', 'formal_stage_cap_bytes': common['formal_stage_cap_bytes'],
                   'decisions': doc['decisions'], 'preregistered_recovery_reasons': common['preregistered_recovery_reasons'],
                   'runs': [{'run_identity': RUN_ID, 'output_dir': WD + '/' + RUN_ID, 'devices': run['devices'], 'budget_reservation_bytes': run['reservation'],
                             'budget_save_hard_limit_bytes': common['budget_save_hard_limit_bytes'], 'budget_log_reserve_bytes': common['budget_log_reserve_bytes'],
                             'budget_recovery_copy_reserve_bytes': common['budget_recovery_copy_reserve_bytes'],
                             'budget_failure_retention_reserve_bytes': common['budget_failure_retention_reserve_bytes'],
                             'budget_verification_reserve_bytes': common['budget_verification_reserve_bytes'], 'controlled_stop': {'control_path': run['control_path']},
                             'load_num_workers': common['load_num_workers'], 'gpu_allocator_limit_mib': common['gpu_allocator_limit_mib'], 'seed': SEED}]}
    roots_doc = frozen_roots(doc['roots'], DDIR + '/frozen/FREEZE_EQUIVALENCE_ADDENDUM_v1_SIGNED.md')
    files = {'job/job_payload.json': jbytes(payload), 'frozen/formal_application.json': jbytes(application), 'frozen/frozen_roots.json': jbytes(roots_doc),
             'frozen/FREEZE_EQUIVALENCE_ADDENDUM_v1_SIGNED.md': addendum}
    frozen_sha = {'FREEZE_EQUIVALENCE_ADDENDUM_v1_SIGNED.md': sha(addendum), 'formal_application.json': sha(files['frozen/formal_application.json']),
                  'frozen_h_manifest.jsonl': FROZEN_MANIFEST_SHA, 'frozen_roots.json': sha(files['frozen/frozen_roots.json'])}
    files['job/job.json'] = jbytes({'schema': 'cl99-formal-job-v1', 'frozen_sha': frozen_sha, 'job_payload_sha256': sha(files['job/job_payload.json'])})
    for n in ENTRY_FILES:
        files[n] = open(os.path.join(SRC[args.revision], n), 'rb').read()
    files['job_formal_local.py'] = open(JOB, 'rb').read()
    lists = [l.split(None, 1)[1].strip() for l in expected_h5.splitlines() if l.strip()]
    want_lists = {l.split(None, 1)[1].strip(): l.split(None, 1)[0] for l in expected_h5.splitlines() if l.strip() and l.strip().endswith('file_list.pkl')}
    for r in doc['roots']:  # the bound file_list SHAs are the CL118 expected ones
        name = r['h5_dir'].rsplit('/', 1)[1] + '/file_list.pkl'
        if want_lists.get(name) != r['file_list_sha256']:
            sys.exit('STOP: %s: template %s, CL118 %s' % (name, r['file_list_sha256'], want_lists.get(name)))
    if len(lists) != 40 or [l.split()[2] for l in h5_stat.splitlines()] != lists:
        sys.exit('STOP: h5_stat_139.txt does not list the 40 files of expected_h5.sha256 in order')
    header = {'P': P, 'DDIR': DDIR, 'WD': WD, 'PY': PY, 'H5DIR': P + '/data/h5_trainorder', 'VERIFY': VERIFY, 'FROZEN_SRC': FROZEN_MANIFEST_SRC,
              'FLOOR': str(FLOOR), 'QUOTA': str(QUOTA), 'BUS': args.gpu_bus, 'GPU_INDEX': str(index)}
    return payload, files, frozen_sha, want_lists, h5_stat, header


def body(files, frozen_sha, want_lists, h5_stat, frozen_manifest_sha=FROZEN_MANIFEST_SHA):
    """The script after its header.  The control flow is the same whatever the header's paths; the local tests render it with temporary
    paths and their own small data blocks (H5 stat lines, file_list SHAs, frozen manifest SHA), since 481 GB cannot be made locally."""
    psha, jsha = sha(files['job/job_payload.json']), sha(files['job/job.json'])
    out = ['echo "=== gpu (checked first)"; nvidia-smi < /dev/null 2>&1 | head -30',
           'nvidia-smi --query-gpu=index,pci.bus_id,uuid,memory.used --format=csv < /dev/null 2>&1; nvidia-smi --query-compute-apps=gpu_uuid,pid,process_name,used_memory --format=csv < /dev/null 2>&1',
           'echo "=== host"; hostname; date -Is',
           'echo "=== 1 target directories"',
           'if [ -e "$DDIR" ] || [ -e "$WD" ]; then echo "STOP: target directory already exists: $DDIR or $WD"; echo "=== end"; exit 3; fi',
           'echo "=== 2 the card (used < 1000 MiB and no compute process)"',
           'bus=$(nvidia-smi --id="$GPU_INDEX" --query-gpu=pci.bus_id --format=csv,noheader < /dev/null 2>/dev/null | tr -d \' \')',
           'used=$(nvidia-smi --id="$GPU_INDEX" --query-gpu=memory.used --format=csv,noheader,nounits < /dev/null 2>/dev/null | tr -d \' \')',
           'uuid=$(nvidia-smi --id="$GPU_INDEX" --query-gpu=uuid --format=csv,noheader < /dev/null 2>/dev/null | tr -d \' \')',
           'napps=$(nvidia-smi --query-compute-apps=gpu_uuid --format=csv,noheader < /dev/null 2>/dev/null | tr -d \' \' | grep -c "^$uuid$")',
           'echo "gpu$GPU_INDEX bus=$bus used_mib=$used compute_apps=$napps"',
           'if [ "$bus" != "$BUS" ]; then echo "STOP: card $GPU_INDEX is on bus $bus, the ruling names $BUS"; echo "=== end"; exit 3; fi',
           'if [ -z "$used" ] || [ "$used" -ge 1000 ] || [ "$napps" -ne 0 ]; then echo "STOP: GPU not idle"; echo "=== end"; exit 3; fi',
           'echo "=== 3 space"; df -B1 "$P" < /dev/null',
           'AVAIL=$(df -B1 --output=avail "$P" < /dev/null | tail -1 | tr -d \' \'); echo "avail=$AVAIL floor=$FLOOR quota=$QUOTA"',
           'if [ -z "$AVAIL" ] || [ "$AVAIL" -lt "$FLOOR" ]; then echo "STOP: available space below the floor"; echo "=== end"; exit 3; fi',
           'if [ $((AVAIL - QUOTA)) -lt "$FLOOR" ]; then echo "STOP: available space minus the quota is below the floor (the entry would refuse)"; echo "=== end"; exit 3; fi',
           'echo "=== 4 H5: CL118 verify.txt 40/40 OK, and size + mtime of the 40 files as recorded in W8 (no SHA of 481 GB at start)"',
           'ok=$(grep -c \': OK$\' "$VERIFY" < /dev/null); lines=$(wc -l < "$VERIFY"); echo "verify ok=$ok lines=$lines"',
           'if [ "$ok" != 40 ] || [ "$lines" != 40 ]; then echo "STOP: verify.txt is not 40/40 OK"; echo "=== end"; exit 3; fi',
           "STAT_WANT=$(cat <<'STAT_EOF'\n%sSTAT_EOF\n)" % h5_stat,
           'STAT_NOW=$(cd "$H5DIR" && stat -c \'%%s %%Y %%n\' %s < /dev/null)' % ' '.join(l.split()[2] for l in h5_stat.splitlines()),
           'if [ "$STAT_NOW" != "$STAT_WANT" ]; then echo "STOP: size or mtime of the H5 files differs from the W8 record"; diff <(echo "$STAT_WANT") <(echo "$STAT_NOW") < /dev/null | head -20; echo "=== end"; exit 3; fi',
           'echo "h5 stat: 40 files as recorded"',
           'echo "=== 5 file_list.pkl SHA-256 (20 roots)"']
    out.append("LISTS_WANT=$(cat <<'LIST_EOF'\n%sLIST_EOF\n)" % ''.join('%s  %s\n' % (want_lists[n], n) for n in sorted(want_lists)))
    out.append('LISTS_NOW=$(cd "$H5DIR" && sha256sum %s < /dev/null | sed \'s/ [*]/  /\')' % ' '.join(sorted(want_lists)))  # one line format on every coreutils build
    out.append('if [ "$LISTS_NOW" != "$LISTS_WANT" ]; then echo "STOP: a file_list.pkl differs"; echo "=== end"; exit 3; fi')
    out.append('echo "file_list.pkl: 20/20 as bound"')
    out.append('echo "=== 6 the frozen H manifest source (CL107 deploy copied by CL118)"')
    out.append('fm=$(sha256sum "$FROZEN_SRC" < /dev/null | cut -c1-64); echo "frozen_src=$fm"')
    out.append('if [ "$fm" != "%s" ]; then echo "STOP: the frozen H manifest source differs"; echo "=== end"; exit 3; fi' % frozen_manifest_sha)
    out.append('echo "=== 7 deploy (first write)"')
    out.append('mkdir -p "$WD" && mkdir "$DDIR" "$DDIR/frozen" "$DDIR/configs" "$DDIR/logs" "$DDIR/job" "$DDIR/control" || { echo "STOP: mkdir"; echo "=== end"; exit 3; }')
    for name, data in sorted(files.items()):
        out.append('base64 -d > "$DDIR/%s" <<\'B64_EOF\'\n%sB64_EOF' % (name, base64.encodebytes(data).decode('ascii')))
    out.append('cp "$FROZEN_SRC" "$DDIR/frozen/frozen_h_manifest.jsonl" < /dev/null')
    want = dict(('%s' % n, sha(d)) for n, d in files.items())
    want['frozen/frozen_h_manifest.jsonl'] = frozen_manifest_sha
    out.append("DEPLOY_WANT=$(cat <<'SHA_EOF'\n%sSHA_EOF\n)" % ''.join('%s  %s\n' % (want[n], n) for n in sorted(want)))
    out.append('DEPLOY_NOW=$(cd "$DDIR" && sha256sum %s < /dev/null | sed \'s/ [*]/  /\')' % ' '.join(sorted(want)))
    out.append('if [ "$DEPLOY_NOW" != "$DEPLOY_WANT" ]; then echo "STOP: deployed bytes differ (the directory is left for audit; no job started)"; echo "=== end"; exit 3; fi')
    out.append('chmod 0444 "$DDIR"/*.py "$DDIR"/frozen/* "$DDIR"/job/*.json < /dev/null')
    out.append('echo "deployed: %d files as bound; payload %s; job %s"' % (len(want), psha, jsha))
    out.append('echo "=== 8 start the job, detached (nohup setsid; stdin /dev/null)"')
    out.append('cd "$DDIR" || { echo "STOP: cd"; echo "=== end"; exit 3; }')
    out.append('nohup setsid env -u ATEN_CPU_CAPABILITY -u MKL_CBWR "$PY" -B -I -S "$DDIR/job_formal_local.py" "$DDIR/job/job_payload.json" %s "$DDIR/job/job.json" %s < /dev/null > "$DDIR/job/job.out" 2> "$DDIR/job/job.err" &' % (psha, jsha))
    out.append('JPID=$!; echo "job_pid=$JPID"; echo "$JPID" > "$DDIR/job/job.pid"')
    out.append('sleep 10')
    out.append('echo "=== after 10 s"; ps -o pid,pgid,sid,etime,stat,cmd -u "$(id -un)" < /dev/null | grep -E \'job_formal_local|train_entry|entry_launcher\' | grep -v grep')
    out.append('echo "--- STATUS (job.out tail)"; tail -3 "$DDIR/job/job.out" < /dev/null; [ -e "$DDIR/job/terminal.json" ] && cat "$DDIR/job/terminal.json" < /dev/null || echo "terminal.json not present"')
    out.append('echo "=== end"')
    return '\n'.join(out) + '\n'


def head(vars_):
    lines = ['#!/usr/bin/env bash', '# CL123 formal start on 139: seed 20261007, one-shot; checks, deploys, starts job_formal_local.py detached.  Prepared only.',
             'set -u', 'export LC_ALL=C']
    lines += ['%s=%s' % (k, vars_[k]) for k in ('P', 'DDIR', 'WD', 'PY', 'H5DIR', 'VERIFY', 'FROZEN_SRC', 'FLOOR', 'QUOTA', 'BUS', 'GPU_INDEX')]
    return '\n'.join(lines) + '\n'


def main(argv=None):
    args = parse_args(argv)
    payload, files, frozen_sha, want_lists, h5_stat, header = build(args)
    out = os.path.join(args.out_root, RUN_ID)
    os.makedirs(out, exist_ok=False)
    text = head(header) + body(files, frozen_sha, want_lists, h5_stat)
    import sandbox_ssh
    if sandbox_ssh.DENY_ALL.search(text):  # kept free of the sandbox wrapper's deny words, as every CL123 script
        sys.exit('STOP: the start script trips the wrapper deny pattern')
    made = {}
    for name, data in (('job_payload.json', files['job/job_payload.json']), ('job.json', files['job/job.json']), ('formal_application.json', files['frozen/formal_application.json']),
                       ('frozen_roots.json', files['frozen/frozen_roots.json']), ('start_139.sh', text.encode('utf-8'))):
        with open(os.path.join(out, name), 'xb') as handle:
            handle.write(data)
        made[name] = sha(data)
    record = {'rulings': payload['rulings'], 'files_sha256': made, 'body_sha256': sha(body(files, frozen_sha, want_lists, h5_stat).encode('utf-8')),
              'run_id': RUN_ID, 'deploy_dir': DDIR, 'write_domain': WD, 'notice': 'prepared only; run_formal_139.py needs EXPECTED_START_SHA written after approval'}
    with open(os.path.join(out, 'MADE.json'), 'xb') as handle:
        handle.write(jbytes(record))
    for name, digest in sorted(made.items()):
        print('%s %s' % (digest, name))
    return 0


if __name__ == '__main__':
    sys.exit(main())

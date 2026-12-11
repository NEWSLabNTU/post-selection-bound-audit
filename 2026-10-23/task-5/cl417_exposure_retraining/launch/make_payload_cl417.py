"""CL417: the formal payloads for the two exposure arms M_X and M_Y, seed 20261007, made with the seed-2 (CL128 co-run) rules.

Source: CL128 `formal_241_corun/make_formal_payload_241.py` (imported as `base`; its generic functions are reused unchanged).  What changes:
  * host constants for 243 (project root /mnt/disk1/thsxw/unitraj_av2_v1, one card 00000000:01:00.0, output disk /mnt/disk1 because
    243's /home is full), run identity and output paths under the reserved CL417 roots;
  * the filtered list and what derives from it: cache_path and h5_dir point at the arm's inputs (filtered file_list.pkl + symlink 0.h5),
    h5_path_map maps the formal prefix onto them (the seed-2 mechanism), h_count / file_list_sha256 / samples / frozen H manifest are
    the arm's (P1_P2_RESULT.json, 3012b9d0...).
Every rule of the seed-2 launch is kept: GPU gate 16384 MiB free and no MPS, wait 86,400 s / 1,800 s, others continue_disclose, local budget
4 GiB / floor 150 GB, rev11 entry and job_formal_local.py byte-identical, data_order_seed 20261007, first-seed lineage 2f8657ae...

  python -B make_payload_cl417.py --arm {mx|my} [--host 243]
-> out/<run_id>/ {job_payload.json, job.json, formal_application.json, frozen_roots.json, start_243.sh, MADE.json}.  PREPARED ONLY."""
import argparse
import base64
import importlib.util
import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
TASK = os.path.dirname(HERE)
T5 = os.path.dirname(TASK)
BASE_PATH = os.path.join(T5, 'cl128_seed2_launch_241', 'formal_241_corun', 'make_formal_payload_241.py')
spec = importlib.util.spec_from_file_location('base', BASE_PATH)
base = importlib.util.module_from_spec(spec)
spec.loader.exec_module(base)

P1_RESULT = os.path.join(TASK, 'lists', 'P1_P2_RESULT.json')
P1_RESULT_SHA = '3012b9d0b12479edce7cc24c6979d44719cb14564dc1169c60038ee531fb467d'
H5_STAT = os.path.join(HERE, 'h5_stat_243.txt')
H5_STAT_SHA = 'eb26eae393d6277ad0c44aebdfe6e6c7ae15db598376654587bdbced29a8afb3'
JOB = os.path.join(HERE, 'job_formal_local.py')
JOB_SHA = 'a85d4d20af7cbe8af762a93c7770564a80494d8bd482c35ac987870bb3f8e533'  # = CL128 bound job (SHA256SUMS_CL128.txt line 24)
SEED = 20261007
FIRST_SEED_LINEAGE = '2f8657aec1e959f6984f796f2942dd343f009938dfcf4ce1ffa52afe2bb99337'  # seed-2 payload rulings
FORMAL_PREFIX = '/mnt/disk1/thsxw/unitraj_av2_v1'
HOSTS = {'243': {'host': '10.4.42.243', 'hostname': 'newslab-server243', 'P': '/mnt/disk1/thsxw/unitraj_av2_v1', 'cl417': '/mnt/disk1/thsxw/cl417_exposure',
                 'space_path': '/mnt/disk1/thsxw', 'gpus': {'00000000:01:00.0': 0}, 'order': ('00000000:01:00.0',),
                 'data_dir': '/mnt/disk1/thsxw/unitraj_av2_v1/data/h5_trainorder'},
         # supplement 04: 241, data copied from 243 into evo (roots that do not fit go to /home, see PLACEMENT); outputs on /home as seed 2
         '241': {'host': '10.4.42.241', 'hostname': 'newslab-server-241', 'P': '/mnt/evo/thsxw/unitraj_av2_v1', 'cl417': '/home/thsxw/cl417_exposure',
                 'space_path': '/home/thsxw', 'gpus': {'00000000:04:00.0': 1, '00000000:02:00.0': 0}, 'order': ('00000000:04:00.0', '00000000:02:00.0'),
                 'data_dir': '/mnt/evo/thsxw/cl417_exposure/h5_trainorder'}}
PLACEMENT = os.path.join(HERE, 'placement_241.json')  # optional {root_id: data dir} for roots not in data_dir
ARMS = {'mx': 'M_X', 'my': 'M_Y'}
T8 = json.load(open(os.path.join(T5, 'cl107_formal_v3', 'T8_ROOTS_V3.json'), encoding='utf-8'))
FORMAL_LISTS = {r['root_id']: r['file_list_sha256'] for r in T8['roots']}


def build(arm, hostkey, bus=None, smoke=False, smoke_tag='', arm_dir=None, version='v1'):
    h = HOSTS[hostkey]
    P, A = h['P'], h['cl417'] + '/' + (arm_dir or arm)  # supplement 07: restart roots mx_r2 / my_r2 (all data on evo)
    run_id = 'cl417-%s-s%d-%s' % (arm, SEED, version)
    ddir, wd, inputs = A + '/code', A + '/runtime', A + '/inputs'
    if smoke:  # start check: same inputs and config, its own disposable run identity and output paths
        run_id = 'cl417-%s-smoke%s-s%d-%s' % (arm, smoke_tag, SEED, version)
        S = h['cl417'] + '/smoke/' + (arm_dir or arm) + (('_' + smoke_tag) if smoke_tag else '')
        ddir, wd = S + '/code', S + '/runtime'
    for path in (ddir, wd):
        if any(s.lower() in base.FORBIDDEN_SEGMENTS for s in path.strip('/').split('/')) or not path.startswith(h['space_path'] + '/'):
            sys.exit('STOP: %s is not an allowed output path' % path)
    p1 = json.loads(base.read_bound(P1_RESULT, P1_RESULT_SHA))['arms'][ARMS[arm]]
    template = json.loads(base.read_bound(base.TEMPLATE, base.TEMPLATE_SHA))
    start = json.loads(base.read_bound(base.PAYLOAD_JSON, base.PAYLOAD_JSON_SHA))
    addendum = base64.b64decode(start['payload_fields']['static']['FREEZE_EQUIVALENCE_ADDENDUM_v1_SIGNED.md']['b64'])
    base.read_bound(JOB, JOB_SHA)
    doc = base.substitute(template, {'${project_root}': P, '${deploy_dir}': ddir, '${run_id}': run_id})
    if '${' in json.dumps(doc) or doc['mps_name'] != base.MPS_NAME:
        sys.exit('STOP: template placeholder or mps_name')
    roots = []
    for r in doc['roots']:
        f = p1['roots'][r['root_id']]
        if f['formal_h_count'] != r['h_count'] or f['h_count'] <= 0:
            sys.exit('STOP: %s counts' % r['root_id'])
        roots.append(dict(r, h5_dir=inputs + '/data/h5_trainorder/' + r['root_id'], h_count=f['h_count'], file_list_sha256=f['file_list_sha256']))
    if sum(r['h_count'] for r in roots) != p1['N']:
        sys.exit('STOP: N')
    entry_code = {n: base.sha(open(os.path.join(base.SRC['rev11'], n), 'rb').read()) for n in base.ENTRY_FILES}
    common = dict(doc['fields'])
    common.update(seed=SEED, first_seed_lineage_sha256=FIRST_SEED_LINEAGE, data_order_seed=SEED, exp_name=run_id, write_domain=wd,
                  entry_code_sha256=entry_code, local_budget={'quota_bytes': base.QUOTA, 'free_floor_bytes': base.FLOOR},
                  cache_path=inputs + '/data', h5_path_map={'from_prefix': FORMAL_PREFIX, 'to_prefix': inputs})
    bus = bus or h['order'][0]
    if bus not in h['gpus']:
        sys.exit('STOP: bus %s is not a card of %s' % (bus, hostkey))
    index = h['gpus'][bus]
    common['gpu_bus_id'] = bus
    order = [bus]
    missing = sorted(k for k, v in common.items() if v is None and k not in ('ledger_endpoint', 'gpu_allocator_limit_mib', 'cpu_numerics_env'))
    if missing:
        sys.exit('STOP: still null: %s' % missing)
    run = dict(doc['runs'][0], id=run_id, env=dict(doc['runs'][0]['env'], CUDA_VISIBLE_DEVICES=str(index), PYTHONHASHSEED=str(SEED)))
    gpu = dict(doc['gpu_target'], bus_id=bus, index=index, name='NVIDIA GeForce RTX 5090', visible=str(index))
    payload = {'schema': 'cl123-formal-local-job-payload-v1', 'entry_revision': 'rev11', 'host': h['host'], 'hostname': h['hostname'],
               'common': common, 'roots': roots, 'samples': p1['N'], 'batch': doc['batch'], 'target_epochs': doc['target_epochs'],
               'runs': [run], 'steps': [{'id': run_id, 'kind': 'run'}], 'gpu_target': gpu, 'decisions': doc['decisions'], 'wait': doc['wait'], 'caps': doc['caps'],
               'mps_name': doc['mps_name'], 'rng_sources': doc['rng_sources'], 'ledger': None, 'parent': None, 'deploy_dir': ddir, 'write_domain': wd,
               'interpreter': P + '/env/miniforge3/envs/unitraj_cu128/bin/python', 'template': base.entry_template('rev11'),
               'corun': {'min_free_mib': base.MIN_FREE_MIB, 'bus_order': order, 'fallback_bus': bus,
                         'rule': 'start when the bound card has memory.total - memory.used >= min_free_mib and no end state; others on the card do not make the job wait; none qualifying at start -> the first allowed card is bound and the job waits (wait.limit)',
                         'ruling': 'RULINGS_2026-11-10_1401_corun.md c4ffd585faa6496d514c9d31d2de8e06866428974836569233c97165229b9df7 (seed-2 rule, applied unchanged by CL417)',
                         'start_record': 'job/start_gpu.txt (written by the start script: the card, its memory.used/memory.total and the number of compute processes)'},
               'rulings': {'data_order_seed': SEED, 'cpu_numerics_env': None, 'gpu_bus_id': bus, 'gpu_bus_allowed': order,
                           'first_seed_lineage_sha256': FIRST_SEED_LINEAGE, 'entry_revision': 'rev11'},
               'local_budget_basis': {'quota_bytes': 'the seed-1 formal reservation (4 GiB), as for seed 2',
                                      'free_floor_bytes': 'the CL118/CL123 floor, as for seed 2, applied to the output disk /mnt/disk1 of 243'},
               'cl417': {'arm': ARMS[arm], 'p1_result_sha256': P1_RESULT_SHA, 'inputs': inputs, 'filtered_frozen_h_manifest_sha256': p1['frozen_manifest_sha256']}}
    app = {'schema': 'cl99-formal-run-application-v1', 'stage_name': 'autobot_training', 'formal_stage_cap_bytes': common['formal_stage_cap_bytes'],
           'decisions': doc['decisions'], 'preregistered_recovery_reasons': common['preregistered_recovery_reasons'],
           'runs': [{'run_identity': run_id, 'output_dir': wd + '/' + run_id, 'devices': run['devices'], 'budget_reservation_bytes': run['reservation'],
                     'budget_save_hard_limit_bytes': common['budget_save_hard_limit_bytes'], 'budget_log_reserve_bytes': common['budget_log_reserve_bytes'],
                     'budget_recovery_copy_reserve_bytes': common['budget_recovery_copy_reserve_bytes'],
                     'budget_failure_retention_reserve_bytes': common['budget_failure_retention_reserve_bytes'],
                     'budget_verification_reserve_bytes': common['budget_verification_reserve_bytes'], 'controlled_stop': {'control_path': run['control_path']},
                     'load_num_workers': common['load_num_workers'], 'gpu_allocator_limit_mib': common['gpu_allocator_limit_mib'], 'seed': SEED}]}
    roots_doc = base.frozen_roots(roots, ddir + '/frozen/FREEZE_EQUIVALENCE_ADDENDUM_v1_SIGNED.md')
    files = {'frozen/formal_application.json': base.jbytes(app), 'frozen/frozen_roots.json': base.jbytes(roots_doc),
             'frozen/FREEZE_EQUIVALENCE_ADDENDUM_v1_SIGNED.md': addendum, 'job_formal_local.py': open(JOB, 'rb').read()}
    for n in base.ENTRY_FILES:
        files[n] = open(os.path.join(base.SRC['rev11'], n), 'rb').read()
    frozen_sha = {'FREEZE_EQUIVALENCE_ADDENDUM_v1_SIGNED.md': base.sha(addendum), 'formal_application.json': base.sha(files['frozen/formal_application.json']),
                  'frozen_h_manifest.jsonl': p1['frozen_manifest_sha256'], 'frozen_roots.json': base.sha(files['frozen/frozen_roots.json'])}
    job_payload = base.jbytes(payload)
    job = base.jbytes({'schema': 'cl99-formal-job-v1', 'frozen_sha': frozen_sha, 'job_payload_sha256': base.sha(job_payload)})
    return {'run_id': run_id, 'payload': payload, 'job_payload': job_payload, 'job': job, 'files': files, 'frozen_sha': frozen_sha, 'roots': roots,
            'P': P, 'DDIR': ddir, 'WD': wd, 'INPUTS': inputs, 'space_path': h['space_path'], 'bus': bus, 'index': index, 'p1': p1,
            'host': hostkey, 'data_dir': h['data_dir']}


def start_script(b):
    """Same order and STOP rules as the CL128 start script; step 4 binds the 20 formal 0.h5 by size + mtime (243 is their origin, there is
    no transfer verify file) and the arm's 20 symlinks by target; step 5 both the formal and the filtered file_list SHAs."""
    h5_stat = base.read_bound(H5_STAT, H5_STAT_SHA).decode()
    names = [l.split()[2] for l in h5_stat.splitlines()]
    formal_lists = ''.join('%s  %s/file_list.pkl\n' % (FORMAL_LISTS[rid], rid) for rid in sorted(FORMAL_LISTS))
    arm_lists = ''.join('%s  %s/file_list.pkl\n' % (r['file_list_sha256'], r['root_id']) for r in sorted(b['roots'], key=lambda r: r['root_id']))
    loc = dict((n.split('/')[0], b['data_dir']) for n in names)
    if b['host'] == '241' and os.path.exists(PLACEMENT):
        loc.update(json.load(open(PLACEMENT, encoding='utf-8')))
    links = ''.join('%s/data/h5_trainorder/%s %s/%s\n' % (b['INPUTS'], n, loc[n.split('/')[0]], n) for n in names)
    stat_now = '; '.join("stat -c '%%s %%Y %s' %s/%s < /dev/null" % (n, loc[n.split('/')[0]], n) for n in names)
    fl_now = '; '.join('echo "$(sha256sum < %s/%s/file_list.pkl | cut -c1-64)  %s/file_list.pkl"' % (loc[r], r, r) for r in sorted(FORMAL_LISTS))
    o = ['#!/usr/bin/env bash', '# CL417 %s on %s, seed 20261007: checks, deploys, starts job_formal_local.py detached (CL128 rules). PREPARED ONLY.' % (b['run_id'], b['host']),
         'set -u', 'export LC_ALL=C']
    o += ['%s=%s' % kv for kv in (('P', b['P']), ('DDIR', b['DDIR']), ('WD', b['WD']), ('INPUTS', b['INPUTS']), ('PY', b['payload']['interpreter']),
                                   ('SPACE_PATH', b['space_path']), ('FLOOR', str(base.FLOOR)), ('QUOTA', str(base.QUOTA)))]
    o += ['echo "=== gpu (checked first)"; nvidia-smi < /dev/null 2>&1 | head -30', 'echo "=== host"; hostname < /dev/null; date -Is < /dev/null',
          'echo "=== 1 target directories"',
          'if [ -e "$DDIR" ] || [ -e "$WD" ]; then echo "STOP: target directory already exists: $DDIR or $WD"; echo "=== end"; exit 3; fi',
          'echo "=== 2 the card (CL128 co-run rule): free >= %d MiB and no MPS, else bound and the job waits"' % base.MIN_FREE_MIB,
          'idx=%d; want=%s' % (b['index'], b['bus']),
          "bus=$(nvidia-smi --id=$idx --query-gpu=pci.bus_id --format=csv,noheader < /dev/null | tr -d ' ')",
          "used=$(nvidia-smi --id=$idx --query-gpu=memory.used --format=csv,noheader,nounits < /dev/null | tr -d ' ')",
          "total=$(nvidia-smi --id=$idx --query-gpu=memory.total --format=csv,noheader,nounits < /dev/null | tr -d ' ')",
          "napps=$(nvidia-smi --query-compute-apps=pid --format=csv,noheader < /dev/null | grep -c .)",
          "mps=$(nvidia-smi < /dev/null | sed -n '/Processes:/,$p' | grep -cE ' M |%s')" % base.MPS_NAME,
          'free=$((total - used)); SNAP="min_free_mib=%d gpu$idx bus=$bus used_mib=$used total_mib=$total free_mib=$free compute_apps=$napps mps=$mps"; echo "$SNAP"' % base.MIN_FREE_MIB,
          'if [ "$bus" != "$want" ]; then echo "STOP: card $idx is on bus $bus, not $want"; echo "=== end"; exit 3; fi',
          'if [ "$free" -ge %d ] && [ "$mps" -eq 0 ]; then REASON=qualified; else REASON=none_qualified_bound_first_card_job_waits; fi; SNAP="$SNAP picked_bus=$want reason=$REASON"; echo "reason=$REASON"' % base.MIN_FREE_MIB,
          'echo "=== 3 space on the output disk"; AVAIL=$(df -B1 --output=avail "$SPACE_PATH" < /dev/null | tail -1 | tr -d \' \'); echo "avail=$AVAIL floor=$FLOOR quota=$QUOTA"',
          'if [ -z "$AVAIL" ] || [ $((AVAIL - QUOTA)) -lt "$FLOOR" ]; then echo "STOP: space"; echo "=== end"; exit 3; fi',
          'echo "=== 4 formal H5 size + mtime, and the arm symlinks"',
          "STAT_WANT=$(cat <<'STAT_EOF'\n%sSTAT_EOF\n)" % h5_stat,
          'STAT_NOW=$(%s)' % stat_now,
          'if [ "$STAT_NOW" != "$STAT_WANT" ]; then echo "STOP: formal H5 size or mtime differs"; echo "=== end"; exit 3; fi',
          "LINKS=$(cat <<'LINK_EOF'\n%sLINK_EOF\n)" % links,
          'nbad=$(echo "$LINKS" | while read l t; do [ -z "$l" ] && continue; { [ -L "$l" ] && [ "$(readlink "$l")" = "$t" ]; } || echo BAD; done | grep -c BAD); echo "bad_links=$nbad"',
          'if [ "$nbad" != 0 ]; then echo "STOP: a symlink differs"; echo "=== end"; exit 3; fi',
          'echo "=== 5 file_list.pkl SHA-256: 20 formal + 20 filtered"',
          "FL_WANT=$(cat <<'FL_EOF'\n%sFL_EOF\n)" % formal_lists,
          "AL_WANT=$(cat <<'AL_EOF'\n%sAL_EOF\n)" % arm_lists,
          'FL_NOW=$(%s); AL_NOW=' % fl_now + '$(cd "$INPUTS/data/h5_trainorder" && sha256sum */file_list.pkl < /dev/null | sed \'s/ [*]/  /\')',
          'if [ "$FL_NOW" != "$FL_WANT" ] || [ "$AL_NOW" != "$AL_WANT" ]; then echo "STOP: a file_list.pkl differs"; echo "=== end"; exit 3; fi',
          'echo "=== 6 the arm frozen H manifest"; fm=$(sha256sum "$INPUTS/frozen/frozen_h_manifest.jsonl" < /dev/null | cut -c1-64); echo "manifest=$fm"',
          'if [ "$fm" != "%s" ]; then echo "STOP: arm manifest differs"; echo "=== end"; exit 3; fi' % b['frozen_sha']['frozen_h_manifest.jsonl'],
          'echo "=== 7 deploy (first write)"',
          'mkdir -p "$WD" "$(dirname "$DDIR")" < /dev/null && mkdir "$DDIR" "$DDIR/frozen" "$DDIR/configs" "$DDIR/logs" "$DDIR/job" "$DDIR/control" < /dev/null || { echo "STOP: mkdir"; echo "=== end"; exit 3; }']
    files = dict(b['files'])
    files['job/job_payload.json'] = b['job_payload']
    files['job/job.json'] = b['job']
    for name, data in sorted(files.items()):
        o.append('base64 -d > "$DDIR/%s" <<\'B64_EOF\'\n%sB64_EOF' % (name, base64.encodebytes(data).decode('ascii')))
    o.append('cp "$INPUTS/frozen/frozen_h_manifest.jsonl" "$DDIR/frozen/frozen_h_manifest.jsonl" < /dev/null')
    want = {n: base.sha(d) for n, d in files.items()}
    want['frozen/frozen_h_manifest.jsonl'] = b['frozen_sha']['frozen_h_manifest.jsonl']
    o.append("DEPLOY_WANT=$(cat <<'SHA_EOF'\n%sSHA_EOF\n)" % ''.join('%s  %s\n' % (want[n], n) for n in sorted(want)))
    o.append('DEPLOY_NOW=$(cd "$DDIR" && sha256sum %s < /dev/null | sed \'s/ [*]/  /\')' % ' '.join(sorted(want)))
    o.append('if [ "$DEPLOY_NOW" != "$DEPLOY_WANT" ]; then echo "STOP: deployed bytes differ (left for audit; no job started)"; echo "=== end"; exit 3; fi')
    o.append('printf \'%s\\n\' "$SNAP" > "$DDIR/job/start_gpu.txt" < /dev/null')
    o.append('chmod 0444 "$DDIR"/*.py "$DDIR"/frozen/* "$DDIR"/job/*.json "$DDIR/job/start_gpu.txt" < /dev/null')
    o.append('echo "=== 8 start the job, detached (nohup setsid; stdin /dev/null)"; cd "$DDIR" || exit 3')
    o.append('nohup setsid env -u ATEN_CPU_CAPABILITY -u MKL_CBWR "$PY" -B -I -S "$DDIR/job_formal_local.py" "$DDIR/job/job_payload.json" %s "$DDIR/job/job.json" %s < /dev/null > "$DDIR/job/job.out" 2> "$DDIR/job/job.err" &'
             % (want['job/job_payload.json'], want['job/job.json']))
    o.append('JPID=$!; echo "job_pid=$JPID"; echo "$JPID" > "$DDIR/job/job.pid"; sleep 10 < /dev/null')
    o.append('ps -o pid,pgid,sid,etime,stat,cmd -u "$(id -un)" < /dev/null | grep -E \'job_formal_local|train_entry|entry_launcher\' | grep -v grep; tail -c 4000 "$DDIR/job/job.out"; tail -c 2000 "$DDIR/job/job.err"')
    o.append('echo "=== end"')
    return '\n'.join(o) + '\n'


def main(argv=None):
    ap = argparse.ArgumentParser()
    ap.add_argument('--arm', required=True, choices=sorted(ARMS))
    ap.add_argument('--host', default='243', choices=sorted(HOSTS))
    ap.add_argument('--arm-dir', help='arm root folder name under the CL417 root (default: the arm)')
    ap.add_argument('--version', default='v1', help='run identity version suffix')
    ap.add_argument('--placement', help='placement JSON to use instead of placement_241.json')
    ap.add_argument('--smoke-tag', default='', help='distinct smoke attempt name, e.g. b3')
    ap.add_argument('--by-bus', action='store_true', help='write under out_root/host/<bus>/ (one start script per allowed card, as seed 2)')
    ap.add_argument('--smoke', action='store_true', help='start-check variant: run identity and output paths under smoke/')
    ap.add_argument('--bus', help='the one card this arm is bound to (241: not the card CL308 uses)')
    ap.add_argument('--out-root', default=os.path.join(HERE, 'out'))
    a = ap.parse_args(argv)
    if a.placement:
        global PLACEMENT
        PLACEMENT = os.path.abspath(a.placement)
    b = build(a.arm, a.host, a.bus, a.smoke, a.smoke_tag, a.arm_dir, a.version)
    text = start_script(b)
    if base.DENY_ALL.search(text):
        sys.exit('STOP: deny word in start script')
    out = os.path.join(a.out_root, a.host, b['bus'].replace(':', '_'), b['run_id']) if a.by_bus else os.path.join(a.out_root, a.host, b['run_id'])
    os.makedirs(out, exist_ok=False)
    made = {}
    for name, data in (('job_payload.json', b['job_payload']), ('job.json', b['job']), ('formal_application.json', b['files']['frozen/formal_application.json']),
                       ('frozen_roots.json', b['files']['frozen/frozen_roots.json']), ('start_%s.sh' % a.host, text.encode())):
        with open(os.path.join(out, name), 'xb') as fh:
            fh.write(data)
        made[name] = base.sha(data)
    with open(os.path.join(out, 'MADE.json'), 'xb') as fh:
        fh.write(base.jbytes({'run_id': b['run_id'], 'host': a.host, 'files_sha256': made,
                              'notice': 'prepared only; launch waits for the user machine choice (CL417 supplement 01)'}))
    for n, s in sorted(made.items()):
        print(s, n)


if __name__ == '__main__':
    sys.exit(main())

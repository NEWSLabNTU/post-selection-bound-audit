"""CL548 package: facts re-derived from named local files of this task.  Expected for every item: equal, as written here.
  A  the two payloads inside migrate are the two delivered Python files
  B  the per-batch table inside release is the AutoBot reference's (20 batches, 705,832)
  C  the common part is the same in the five switch scripts
  D  package bytes are those that were rehearsed
  E  the MIG card: the four entry functions that see the card are the same in entry and entry_v2, the MIG rank of the DDP test ended rc 0
  F  every rehearsal the package relies on ended 0 different
Listed, not judged: every line of the package and of what runs now that counts or selects processes; the root file system's two readings."""
import ast
import datetime
import hashlib
import json
import pathlib
import re

H = pathlib.Path(__file__).resolve().parent.parent
count = [0]
bad = []


def check(name, ok, seen):
    count[0] += 1
    print('%s %s | observed %s' % ('OK  ' if ok else 'DIFF', name, seen))
    if not ok:
        bad.append(name)


def text(rel):
    return (H / rel).read_text(encoding='utf-8', errors='replace').replace('\r', '')


migrate = text('remote/migrate_v3_2_r2.sh').split('\n')
for tag, rel in (('HEX_DAEMON', 'remote/formal_daemon_v3_2.py'), ('HEX_CONFIG', 'remote/make_config_v2.py')):
    a = [i for i, l in enumerate(migrate) if ("<<'%s'" % tag) in l]
    b = migrate.index(tag)
    got = bytes.fromhex(''.join(migrate[a[0] + 1:b]))
    check('A %s is %s' % (tag, rel), got == (H / rel).read_bytes(), hashlib.sha256(got).hexdigest())

release = text('remote/release_hold_r2.sh')
table = {b: int(c) for b, c in re.findall(r'^\s+(\d{4})\) echo (\d+) ;;$', release, re.M)}
ref = json.loads(text('records/s11_fixtures/home/thsxw/wf_train/refs/autobot_formal-s20261007-v1.json'))
auto = {re.search(r'batch-(\d{4})', r['root_id']).group(1): r['h_count'] for r in ref['fields']['train_roots']['value']}
check('B release table equals AutoBot', table == auto and len(table) == 20, (len(table), sum(table.values())))
check('B the sum is 705832', sum(table.values()) == 705832, sum(table.values()))

parts = {}
for rel in ('migrate_v3_2_r2', 'stop_v3_1_r2', 'start_v3_2_r2', 'switch_check_v3_2_r2', 'release_hold_r2'):
    t = text('remote/%s.sh' % rel)
    parts[rel] = hashlib.sha256(t[t.index('# ---- common part'):t.index('# ---- end of the common part')].encode()).hexdigest()
check('C one common part in five scripts', len(set(parts.values())) == 1, sorted(set(parts.values())))

for pins in ('records/s15_rehearsal_before.sha256', 'records/s16_counts_before.sha256', 'records/s16_watch_before.sha256',
             'records/s17_round_age_before.sha256'):
    rows = [l.split(None, 1) for l in text(pins).split('\n') if l.strip()]
    differ = [f for h, f in rows if hashlib.sha256((H / f.lstrip('*')).read_bytes()).hexdigest() != h]
    check('D %s' % pins, not differ, (len(rows), differ))


def function(rel, name):
    found = [n for n in ast.walk(ast.parse(text(rel))) if isinstance(n, ast.FunctionDef) and n.name == name]
    return ast.dump(found[0]) if len(found) == 1 else None


for module, name in (('train_entry', 'check_gpu_bus'), ('train_entry', 'load_runtime'), ('train_entry', 'resolve_model_config'),
                     ('entry_env', 'import_report')):
    a, b = function('entry/%s.py' % module, name), function('entry_v2/%s.py' % module, name)
    check('E %s is the same in entry and entry_v2' % name, a is not None and a == b, '')
check('E entry_v2 run_inner calls check_gpu_bus', "id='check_gpu_bus'" in (function('entry_v2/train_entry.py', 'run_inner') or ''), '')
cfg = json.loads(text('records/s11_fixtures/home/thsxw/wf_train/configs/ddpt_ddp3_s20261006_rank1.json'))['fields']
check('E that rank was the MIG instance', cfg['required_process_env']['value']['CUDA_VISIBLE_DEVICES'].startswith('MIG-1f985427')
      and cfg['gpu_bus_id']['value'] == '00000000:01:00.0', cfg['gpu_bus_id']['value'])
result = [json.loads(l) for l in text('raw/ddptest/ddpt_ddp3_s20261006_rank1.out').split('\n') if l.startswith('{')]
check('E it ended with exit code 0', bool(result) and result[-1].get('exit_code') == 0, result[-1].get('status') if result else None)

for rel, head, n in (('s15_rehearsal_switch_2', 'PACKAGE_REHEARSAL', 'cases=76'), ('s15_rehearsal_release_2', 'PACKAGE_REHEARSAL', 'cases=34'),
                     ('s15_rehearsal_other_2', 'PACKAGE_REHEARSAL', 'cases=21'), ('s15_chain_launch_1', 'CHAIN_REHEARSAL', 'items=46'),
                     ('s15_chain_checker_refuses_1', 'CHAIN_REHEARSAL', 'items=29'), ('s15_chain_freeze_fails_1', 'CHAIN_REHEARSAL', 'items=25'),
                     ('s16_chain_freeze_fails_2', 'CHAIN_REHEARSAL', 'items=25'), ('s16_counts_2', 'COUNT_REHEARSAL', 'items=32'),
                     ('s16_watch_drill_2', 'WATCH_DRILL', 'items=71'), ('s15_transport_1', 'TRANSPORT', 'items=9'),
                     ('s17_round_age_drill_1', 'ROUND_AGE_DRILL', 'items=5'), ('s17_package_facts_judge_1', 'PACKAGE_FACTS', 'items=39')):
    last = [l for l in text('records/%s.txt' % rel).split('\n') if l.startswith(head + ' ')]
    check('F %s' % rel, len(last) == 1 and n in last[0] and 'differences=0' in last[0], last)

SELECT = re.compile(r'pgrep|\bnprocs [\'"$]|\broots [\'"(]|/proc/[^ ]*cmdline|compute-apps|\btasklist\'|kill -TERM|\bpids\(\'|pkill|killall')
FILES = ['remote/formal_daemon_v3_2.py', 'remote/migrate_v3_2_r2.sh', 'remote/stop_v3_1_r2.sh', 'remote/start_v3_2_r2.sh',
         'remote/switch_check_v3_2_r2.sh', 'remote/release_hold_r2.sh', 'remote/stop_pilot2_monitor_v2.sh', 'remote/watch_probe_v5_1.py',
         'remote/watch_launch_v4_1.sh', 'checks/s11_acceptance_compare_142_v3.sh', 'checks/s15_root_space_142_v1.sh',
         'checks/s11_local_processes_v2.py', 'checks/s07_local_processes_v1.py', 'checks/s17_local_status_v1.py',
         'checks/s11_hold_look_142_v1.sh', 'checks/s06_acceptance_compare_142_v2.sh', 'remote/repack_daemon.sh', 'remote/pipeline_local.sh',
         'remote/make_frozen.py', 'remote/make_config_v2.py', 'remote/launch_preconditions_v1.py', 'remote/hold_sums_v1.sh']
sites = 0
for rel in FILES:
    for n, l in enumerate(text(rel).split('\n'), 1):
        if SELECT.search(l):
            sites += 1
            print('SITE %s:%d %s' % (rel, n, l.strip()[:190]))
print('SITES files=%d lines=%d' % (len(FILES), sites))

readings = []
for rel, pattern in (('records/s15_root_space_142_1.txt', r'^SPACE / / \d+ (\d+) '), ('records/s17_package_facts_142_1.txt', r'^AVAIL / (\d+)$')):
    t = text(rel)
    readings.append((datetime.datetime.fromisoformat(re.search(r'^NOW (\S+)', t, re.M).group(1)), int(re.search(pattern, t, re.M).group(1))))
(t0, v0), (t1, v1) = readings
hours = (t1 - t0).total_seconds() / 3600
print('ROOT_SPACE from=%s %d to=%s %d change=%d hours=%.4f' % (t0.isoformat(), v0, t1.isoformat(), v1, v1 - v0, hours))
if v1 < v0:
    rate = (v0 - v1) / hours
    print('ROOT_SPACE_IF_LINEAR bytes_per_hour=%d hours_left=%.2f reaches_zero=%s'
          % (rate, v1 / rate, (t1 + datetime.timedelta(hours=v1 / rate)).isoformat(timespec='minutes')))
print('PACKAGE_EVIDENCE items=%d differences=%d %s' % (count[0], len(bad), bad))
raise SystemExit(1 if bad else 0)

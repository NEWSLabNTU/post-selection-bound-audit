"""Generate review copies and exact diffs from the two bound consumers."""

import difflib
import hashlib
import json
from pathlib import Path


OUT = Path(__file__).resolve().parent
ROOT = OUT.parents[3]
CHECKS = 'cl417_exposure_retraining/checks/ab_shared_gpu_bindings/'
JOB = ROOT / 'cl417_exposure_retraining/launch/job_formal_local.py'
WATCH = ROOT / (CHECKS + 'shadow/watch_shared.py')
START = ROOT / (CHECKS + 'shadow/start_241.sh')
CODE = ROOT / (CHECKS + 'shadow/code_pins.json')
PINS = {
    JOB: 'a85d4d20af7cbe8af762a93c7770564a80494d8bd482c35ac987870bb3f8e533',
    WATCH: '5991ba697ffa5a960342a86b620c74f52d980ed65db962bafba8f23a9726cfc9',
    START: 'e758393f7b08f44d5b9d8a94007033e2a7c0719c84c1da303b34de1a526a7365',
    CODE: '1c6c70dc9007af25cbb14e64c94c885f08f22fa9e45166db84c5877a26b1f742',
}


def digest(data):
    return hashlib.sha256(data).hexdigest()


def original(path):
    raw = path.read_bytes()
    if digest(raw) != PINS[path]:
        raise ValueError(f'pinned source changed: {path}')
    return raw.decode().replace('\r\n', '\n')


def swap(source, old, new):
    if source.count(old) != 1:
        raise ValueError(f'expected exactly one source anchor: {old[:100]}')
    return source.replace(old, new, 1)


def section(source, first, after, new):
    start = source.index(first)
    return swap(source, source[start:source.index(after, start)], new)


def job_copy(source):
    source = swap(source, 'import selectors\n', 'import runpy\nimport selectors\n')
    source = section(source, 'def gpu_owner(', 'def card_check(', '')
    source = swap(source, 'def card_check(run, run_pid=None):', 'def card_check(run, run_pid=None, sampler=None):')
    source = swap(source, "    env = run['env']\n    try:\n", "    env = run['env']\n    apps, pairs = [], {}\n    try:\n")
    source = swap(source, "        apps = [[f.strip() for f in x.split(',', 3)] for x in gpu_lines(GPU_APPS, raw, 'apps') if x.strip()]\n",
                  "        app_lines, pairs = BRIDGE.app_bracket(lambda: gpu_lines(GPU_APPS, raw, 'apps'), card['uuid'])\n"
                  "        apps = SHADOW['app_rows'](app_lines)\n")
    source = swap(source, "                    row['uids'] = gpu_owner(int(pid), target)\n",
                  "                    row['uids'] = BRIDGE.owner(pairs.get(int(pid), (None, None)), int(pid))\n")
    source = section(source, '    if run_pid is not None and mine:', "    for state in ('query_unknown'", '''    if run_pid is not None and mine:
        attribution = {row[1]: claim for row, claim in sampler.attribute(apps, pairs)}
        for row in mine:
            claim = attribution.get(row['pid'])
            kind = claim.kind if claim else 'UNKNOWN'
            if kind in ('ENTRY', 'TREE'):
                row['class'] = 'run_leftover'
            elif kind == 'OTHER':
                row['class'] = 'same_account_other'
            else:
                row['class'] = 'UNKNOWN'
                row['attribution_reason'] = claim.reason if claim else 'attribution unavailable'
                row['identity'] = claim.identity if claim else {}
                stops.setdefault('ownership_unknown', []).append('unattributed process %s' % row['pid'])
        mine = [r for r in mine if r['class'] == 'run_leftover']
    for r in processes:
        r.setdefault('class', 'UNKNOWN' if r['uids'] is None else ('own_account' if r in mine else 'other_account'))
    if mine:
        stops.setdefault('own_process', []).append('%d processes of %s on the target card' % (len(mine), 'this run' if run_pid is not None else 'this account'))
''')
    source = swap(source, "'own_process', 'owner_unknown'):\n", "'own_process', 'owner_unknown', 'ownership_unknown'):\n")
    source = swap(source, "r.get('class') != 'own_account'", "r.get('class') in ('other_account', 'same_account_other')")
    source = swap(source, '''    def read_vm_hwm(self):
''', '''    def bind_entry(self, pid):
        self.pid = pid
        inner = BRIDGE.inner(pid)
        self.anchor = (pid, inner) if inner is not None else None

    def attribute(self, apps, pairs):
        return BRIDGE.claims(self.anchor, pairs, apps, self.card_uuid, entry_cache=self.entry_cache,
                             confirmed_tree=self.confirmed_tree)

    def read_vm_hwm(self):
''')
    source = swap(source, '        self.pid = None\n', '''        self.pid = None
        self.anchor = None
        self.entry_cache = []
        self.confirmed_tree = {}
        self.unattributed_count = 0
''')
    source = swap(source, "            apps = [[f.strip() for f in x.split(',', 3)] for x in gpu_lines(GPU_APPS, {}, 'apps') if x.strip()]\n",
                  "            app_lines, pairs = BRIDGE.app_bracket(lambda: gpu_lines(GPU_APPS, {}, 'apps'), self.card_uuid)\n"
                  "            apps = SHADOW['app_rows'](app_lines)\n")
    source = section(source, '        mine = [f for f in apps', '        memory = None', '''        closed = self.attribute(apps, pairs)
        mine = [raw for raw, claim in closed if claim.kind == 'ENTRY']
        others = [raw for raw, claim in closed if claim.kind == 'OTHER']
        leftovers = [raw[1] for raw, claim in closed if claim.kind == 'TREE']
        if leftovers:
            emit('gpu_own_tree', run=self.run_id, pids=leftovers, perf_s=row['perf_s'])
        target_lines = [line for line in app_lines if line.split(',', 1)[0].strip() == self.card_uuid]
        for (_, claim), original_line in zip(closed, target_lines, strict=True):
            if claim.kind == 'UNKNOWN':
                self.unattributed_count += 1
                emit('gpu_unattributed', row, raw_gpu_row=original_line, identity=claim.identity, reason=claim.reason)
        for uuid, other_pid, memory, name in others:
            uids = sorted(set(pairs[int(other_pid)][0].uids))
            self.others_count += 1
            if len(self.others) < OTHERS_KEPT:
                self.others.append({'pid': other_pid, 'memory_mib': memory, 'name': name, 'uids': uids, 'elapsed_s': row['elapsed_s'], 'perf_s': row['perf_s']})
            emit('gpu_other', run=self.run_id, pid=other_pid, memory_mib=memory, name=name, uids=uids, perf_s=row['perf_s'])
''')
    source = swap(source, "'others_seen_count': self.others_count, 'vm_hwm_kib_last_seen': self.vm_hwm_kib}",
                  "'others_seen_count': self.others_count, 'unattributed_sightings': self.unattributed_count,\n"
                  "                'co_run_evidence_incomplete': bool(self.unattributed_count), 'exclusive_use_inferred': False,\n"
                  "                'vm_hwm_kib_last_seen': self.vm_hwm_kib}")
    start_log = "    emit('step_start', id=step_id, argv=argv, wait_seconds=limit, monotonic_s=time.monotonic(), perf_counter_s=time.perf_counter())\n"
    source = swap(source, start_log, '')
    source = swap(source, '        proc = subprocess.Popen(argv, stdin=subprocess.DEVNULL, stdout=out_fd, stderr=err_fd, cwd=DDIR, start_new_session=True, close_fds=True, env=env)\n',
                  "        with SHADOW['launch_gate'](SHADOW_ROOT):\n" + '        ' + start_log +
                  '            proc = subprocess.Popen(argv, stdin=subprocess.DEVNULL, stdout=out_fd, stderr=err_fd, cwd=DDIR, start_new_session=True, close_fds=True, env=env)\n'
                  '            if sampler is not None:\n                sampler.bind_entry(proc.pid)\n')
    source = swap(source, '    after = card_check(run, run_pid=pid)\n', '    after = card_check(run, run_pid=pid, sampler=sampler)\n')
    source = swap(source, "bool(after['processes'] and not after['stops'])", "bool(after['others_on_card'] and not after['stops'])")
    source = swap(source, "'memory': memory, 'disturbed': disturbed,", "'memory': memory, 'unattributed_sightings': sampler.unattributed_count, 'disturbed': disturbed,")
    source = swap(source, "'affected_epochs': affected, 'others_policy': policy}\n", "'affected_epochs': affected, 'others_policy': policy, 'unattributed_sightings': sampler.unattributed_count}\n")
    return swap(source, "if __name__ == '__main__':\n    main()", """if __name__ == '__main__':
    SHADOW_ROOT = os.environ['CL417_SHADOW_ROOT']
    SHADOW = runpy.run_path(os.path.join(SHADOW_ROOT, 'control', 'shadow_proc.py'))
    BRIDGE = SHADOW['Bridge'](SHADOW_ROOT)
    main()""")


def watcher_copy(source):
    source = swap(source, 'import hashlib, json, os, re, signal, stat, subprocess, sys, time',
                  'import hashlib, json, os, re, runpy, signal, stat, subprocess, sys, time')
    source = swap(source, '    table = smi([])\n',
                  "    table, pairs = BRIDGE.bracket(lambda: smi([]), lambda raw: SHADOW['table_pids'](raw, CARDS.values()))\n")
    source = swap(source, "            uid = os.stat('/proc/%d' % pid).st_uid\n", "            uid = BRIDGE.owner(pairs.get(pid, (None, None)), pid, watcher=True)\n")
    return swap(source, "if __name__ == '__main__':\n    main()", """if __name__ == '__main__':
    SHADOW = runpy.run_path(os.path.join(H, 'control', 'shadow_proc.py'))
    BRIDGE = SHADOW['Bridge'](H)
    main()""")


def start_copy(source):
    source = swap(source, 'nohup setsid env -u', '''exec 9< "$ROOT/control/launch_gate.lock" || exit 3
/usr/bin/flock -x 9 || exit 3
if [[ -e "$ROOT/control/launch_hold.json" || -L "$ROOT/control/launch_hold.json" ]]; then
    echo "STOP: shadow launch hold latched"
    exit 3
fi
nohup setsid env -u''')
    source = swap(source, '2> "$DDIR/job/job.err" &', '2> "$DDIR/job/job.err" 9<&- &')
    return swap(source, 'echo "$JPID" > "$DDIR/job/job.pid"; sleep 10',
                'echo "$JPID" > "$DDIR/job/job.pid"; exec 9<&-; sleep 10')


def store(name, data):
    with (OUT / name).open('xb') as f:
        f.write(data)
    return digest(data)


def main():
    generated = {}
    for path, transform in ((JOB, job_copy), (WATCH, watcher_copy), (START, start_copy)):
        base = original(path)
        revised = transform(base)
        if path.suffix == '.py':
            compile(revised, path.name, 'exec')
        generated[path.name] = store(path.name, revised.encode())
        delta = ''.join(difflib.unified_diff(base.splitlines(True), revised.splitlines(True),
                                             fromfile=path.relative_to(ROOT).as_posix(), tofile='integration_r2/' + path.name))
        generated[path.name + '.diff'] = store(path.name + '.diff', delta.encode())
    pins = json.loads(original(CODE))
    pins['job_formal_local.py'] = generated['job_formal_local.py']
    generated['code_pins.json'] = store('code_pins.json', (json.dumps(pins, indent=2, sort_keys=True) + '\n').encode())
    print(json.dumps(generated, sort_keys=True))


if __name__ == '__main__':
    main()

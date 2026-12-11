"""CL555 ruling 2: build probe v5.2, watcher v5.3, alarm v3 and local process check v3 by asserted replacements.  Nothing is run or sent.
Reason first: checks/s18_watch_v5_3.reason.txt.  Deadlines and counts: records/s18_deadlines_1.txt (checks/s18_derive_deadlines_v1_1.py).
Every old fragment must occur exactly once; outputs are exclusive creates; each output gets a unified diff against its predecessor in
records/s18_v53_<name>.diff, and its SHA-256 is printed.
usage (from the task directory): python -B checks/s18_make_watch_v5_3.py"""
import ast
import difflib
import hashlib
import pathlib
import re

H = pathlib.Path(__file__).resolve().parent.parent


def digest(text):
    return hashlib.sha256(text.encode('utf-8')).hexdigest()


def derive(src, dst, pairs):
    old = (H / src).read_bytes().decode('utf-8')
    assert '\r' not in old, src
    new = old
    for a, b in pairs:
        assert new.count(a) == 1, (src, a[:90], new.count(a))
        new = new.replace(a, b)
    assert '\r' not in new and not re.search(r'@[A-Z0-9_]+@', new), dst
    ast.parse(new)
    with open(H / dst, 'xb') as f:
        f.write(new.encode('utf-8'))
    with open(H / ('records/s18_v53_%s.diff' % pathlib.PurePosixPath(dst).name), 'x', encoding='utf-8', newline='\n') as f:
        f.write('\n'.join(difflib.unified_diff(old.splitlines(), new.splitlines(), src, dst, lineterm='')) + '\n')
    print('GENERATED %s %s (from %s %s)' % (digest(new), dst, digest(old), src))


deadlines = (H / 'records/s18_deadlines_1.txt').read_bytes().decode('utf-8')
C = {k: int(v) for k, v in re.findall(r'^CONST ([A-Z_]+) (\d+)$', deadlines, re.M)}
assert sorted(C) == sorted(['D_SUMS', 'D_FREEZE', 'D_LAUNCH', 'D_FIRST_STEP', 'D_STALL', 'D_STATE', 'STALE_DEFAULT', 'ROUND_AGE_MAX',
                            'AGAIN_EVERY', 'MISMATCH_READINGS']), C
stale = re.search(r"ap\.add_argument\('--stale', type=float, default=([\d.]+)\)", (H / 'checks/s13_watch_alarm_v2_1.py').read_text(encoding='utf-8'))
assert int(float(stale.group(1))) == C['STALE_DEFAULT'], (stale.group(1), C['STALE_DEFAULT'])
print('DEADLINES %s records/s18_deadlines_1.txt %s' % (digest(deadlines), ' '.join('%s=%d' % kv for kv in sorted(C.items()))))

# ---- 1. probe v5.2 (sealed A1, A2): only fields added
derive('remote/watch_probe_v5_1.py', 'remote/watch_probe_v5_2.py', [
    ('"""CL528 package: the remote half of watcher v5.1: one read-only reading of 142 for the v3.2 layout.\n',
     '"""CL555 ruling 2: the remote half of watcher v5.3 (probe v5.2): one read-only reading of 142 for the v3.2 layout.  NOT approved, NOT sent.\n'),
    ("Reads named paths of this task only: no recursion, and of processes only our own account's (pgrep -u thsxw).\"\"\"\n",
     "Reads named paths of this task only: no recursion, and of processes only our own account's (pgrep -u thsxw).\n"
     "v5.2 (CL555 ruling 2, sealed items A1 and A2) only adds fields; every v5.1 count, pgrep pattern and field is unchanged:\n"
     "  server_epoch (142's clock at the start of the reading), gpu_list (the lines of the nvidia-smi -L v5.1 already ran), ecc_gpu0 (GPU 0's\n"
     "  volatile ECC totals; a failed query is kept as a string), state_mtime, timing (per run in the state: its run_dir found one level deep\n"
     "  as the daemon finds it, then mtime and bytes of timing_rank0.jsonl), log_last_epoch (the daemon log's own stamp of its last line),\n"
     "  finished (runs whose state is finished).\"\"\"\n"),
    ('import json\nimport os\nimport re\nimport subprocess\n',
     'import datetime\nimport glob\nimport json\nimport os\nimport re\nimport subprocess\nimport time\n'),
    ("SUMS = T + '/repack/lzf/SHA256SUMS_LZF.txt'\n",
     "SUMS = T + '/repack/lzf/SHA256SUMS_LZF.txt'\n"
     "ECC_FIELDS = 'index,ecc.errors.uncorrected.volatile.total,ecc.errors.corrected.volatile.total,ecc.mode.current'  # to be confirmed on 142 (A3)\n"),
    ("def main():\n"
     "    subprocess.run(['nvidia-smi', '-L'], stdout=subprocess.PIPE, stderr=subprocess.PIPE, timeout=30, check=True)\n"
     "    d = {}\n",
     "def mtime(path):\n"
     "    try:\n"
     "        return os.stat(path).st_mtime\n"
     "    except FileNotFoundError:\n"
     "        return None\n"
     "\n\n"
     "def timing(out, rid):\n"
     "    \"\"\"v5.2: the daemon's run_dir (formal_daemon_v3_2.py:238-240: glob <out>/<run>/runs/*/, first match) and its timing_rank0.jsonl.\"\"\"\n"
     "    if not re.match(r'^formal-s\\d+-v\\d+$', rid):\n"
     "        return 'unexpected run id'\n"
     "    found = glob.glob(out + '/%s/runs/*/' % rid)\n"
     "    row = {'dirs': len(found), 'mtime': None, 'bytes': None}\n"
     "    if found:\n"
     "        try:\n"
     "            v = os.stat(found[0] + 'timing_rank0.jsonl')\n"
     "        except FileNotFoundError:\n"
     "            return row\n"
     "        row['mtime'], row['bytes'] = v.st_mtime, v.st_size\n"
     "    return row\n"
     "\n\n"
     "def line_epoch(line):\n"
     "    \"\"\"v5.2: the daemon log's own stamp (%Y-%m-%dT%H:%M:%S%z, formal_daemon_v3_2.py:47) as an epoch, or None.\"\"\"\n"
     "    try:\n"
     "        return datetime.datetime.strptime(line.split(' ', 1)[0], '%Y-%m-%dT%H:%M:%S%z').timestamp()\n"
     "    except ValueError:\n"
     "        return None\n"
     "\n\n"
     "def ecc0():\n"
     "    \"\"\"v5.2: GPU 0's volatile ECC totals.  Any failure is returned as a string and never fails the reading (sealed item A1).\"\"\"\n"
     "    try:\n"
     "        p = subprocess.run(['nvidia-smi', '-i', '0', '--query-gpu=' + ECC_FIELDS, '--format=csv,noheader,nounits'],\n"
     "                           stdout=subprocess.PIPE, stderr=subprocess.PIPE, timeout=20)\n"
     "        text = p.stdout.decode('utf-8', 'replace').strip()\n"
     "        parts = [x.strip() for x in text.split(',')]\n"
     "        if p.returncode != 0 or len(parts) != 4 or parts[0] != '0':\n"
     "            return 'unexpected answer: rc %d, %r, %r' % (p.returncode, text[:160], p.stderr.decode('utf-8', 'replace').strip()[:160])\n"
     "        return {'uncorrected': int(parts[1]), 'corrected': int(parts[2]), 'mode': parts[3]}\n"
     "    except Exception as exc:\n"
     "        return 'query failed: %r' % (exc,)\n"
     "\n\n"
     "def main():\n"
     "    server_epoch = time.time()\n"
     "    listed = subprocess.run(['nvidia-smi', '-L'], stdout=subprocess.PIPE, stderr=subprocess.PIPE, timeout=30, check=True)\n"
     "    d = {'server_epoch': server_epoch, 'gpu_list': listed.stdout.decode('utf-8', 'replace').splitlines(), 'ecc_gpu0': ecc0()}\n"),
    ("    d['last'] = lines[-1][:240] if lines else ''\n",
     "    d['last'] = lines[-1][:240] if lines else ''\n"
     "    d['log_last_epoch'] = line_epoch(lines[-1]) if lines else None\n"),
    ("    d['state_readable'] = state is not None\n",
     "    d['state_readable'] = state is not None\n"
     "    d['state_mtime'] = mtime(R + '/daemon_state.json')\n"),
    ("        runs[rid] = info.get('state')\n",
     "        runs[rid] = info.get('state')\n"
     "    d['finished'] = sorted(r for r, s in runs.items() if s == 'finished')\n"
     "    d['timing'] = {r: timing(OUT, r) for r in runs}\n"),
])

# ---- 2. watcher v5.3: loads probe v5.2, otherwise v5.2
derive('remote/watch_v5_2.py', 'remote/watch_v5_3.py', [
    ('"""CL528 package: local watcher v5.2 for the v3.2 layout (supersedes watch_launch_v4_1.sh once v3.2 runs).  NOT approved, NOT started.\n',
     '"""CL555 ruling 2: local watcher v5.3 for the v3.2 layout (supersedes watch_v5_2.py; sends probe v5.2).  NOT approved, NOT started.\n'),
    ('  python -B -u remote/watch_v5_2.py --log', '  python -B -u remote/watch_v5_3.py --log'),
    ('checks/s13_watch_alarm_v2_1.py turns rounds into wake-ups.', 'checks/s18_watch_alarm_v3.py turns rounds into wake-ups.'),
    ('A second watcher on the same log is refused through the pid file only: use one pid file name per start."""\n',
     'v5.3 differs from v5.2 only in the probe it sends: remote/watch_probe_v5_2.py (the counts of v5.1 plus read-only fields).\n'
     'A second watcher on the same log is NOT refused: the pid file only records one start (correcting v5.2\'s header, as\n'
     'REPORT_CL471_PACKAGE_DEFECTS_STOP_20261123.md section 6 item 4 says); alarm v3 raises duplicate_seq when two instances write one log.\n'
     'Use one pid file name per start."""\n'),
    ("(HERE / 'watch_probe_v5_1.py')", "(HERE / 'watch_probe_v5_2.py')"),
])

# ---- 3. alarm v3 (sealed B1-B11): only additions
derive('checks/s13_watch_alarm_v2_1.py', 'checks/s18_watch_alarm_v3.py', [
    ('"""CL528 package: local, read-only alarm over watcher v5.1\'s log (supersedes s09_log_alarm_v1.py once v3.2 runs).  NOT approved, NOT started.\n',
     '"""CL555 ruling 2: local, read-only alarm v3 over watcher v5.3\'s log (supersedes checks/s13_watch_alarm_v2_1.py).  NOT approved, NOT started.\n'),
    ('usage: python -B -u checks/s13_watch_alarm_v2_1.py --log', 'usage: python -B -u checks/s18_watch_alarm_v3.py --log'),
    ('Exit 12: an unreadable round line.  Exit 0 only with --until-idle (drills).',
     'Exit 12: an unreadable round line, or (v3, B8) --after beyond the newest seq of a\nnon-empty log.  Exit 0 only with --until-idle (drills).'),
    ('Not seen: a hung training (no new steps), a non-finite loss between two status lines (10 epochs), anything between two rounds that leaves no trace."""\n',
     'v3 (CL555 ruling 2; sealed items B1-B11 of records/s18_own_judgment_before_agents.md), judged only on rounds of probe v5.2 (they carry\n'
     'server_epoch): sums_overdue, freeze_overdue, launch_overdue, first_step_overdue (B1, each once; per run for the first step),\n'
     'training_stalled (B2), trainers_mismatch on two good readings in a row (B3), seed_finished (B4), third_seed_1000_steps (B5),\n'
     'daemon_pid_changed (B6), state_stale outside the freeze and launch windows (B10), ecc_uncorrected_grew and gpu_list_changed (B11);\n'
     'probe_fields_missing when a round without server_epoch follows one with it.  On every round: duplicate_seq (B7; the seq given is then the\n'
     'largest seq so far) and unreadable_again every AGAIN_EVERY failed readings after the second (B9).  D_*: records/s18_deadlines_1.txt.\n'
     'Not seen: a non-finite loss between two status lines (10 epochs), anything between two rounds that leaves no trace, a different loop\n'
     'error inside a streak, a stalled transfer or repack before the release, a failing ECC query (recorded, never a wake)."""\n'),
    ("SEEDS = FIRST + ('20261008',)\n",
     "SEEDS = FIRST + ('20261008',)\n"
     "# v3 deadlines (seconds) and counts, copied by checks/s18_make_watch_v5_3.py from records/s18_deadlines_1.txt\n"
     "D_SUMS = %d  # B1: hold gone -> SHA256SUMS_LZF present\n"
     "D_FREEZE = %d  # B1: sums -> prepared\n"
     "D_LAUNCH = %d  # B1: prepared -> a run in the state\n"
     "D_FIRST_STEP = %d  # B1: a run first seen -> its timing_rank0.jsonl exists\n"
     "D_STALL = %d  # B2: a running run's timing file unchanged for longer\n"
     "D_STATE = %d  # B10: daemon present and its state file unchanged for longer\n"
     "AGAIN_EVERY = %d  # B9: failed readings after the second\n"
     "MISMATCH_READINGS = %d  # B3: good readings in a row\n"
     "THIRD_RUN = re.compile(r'^formal-s20261008-v\\d+$')  # B5\n"
     % (C['D_SUMS'], C['D_FREEZE'], C['D_LAUNCH'], C['D_FIRST_STEP'], C['D_STALL'], C['D_STATE'], C['AGAIN_EVERY'], C['MISMATCH_READINGS'])),
    ("def replay(rows):\n"
     "    \"\"\"[(seq, sorted events)] for every round.  Pure: the same rows always give the same events.\"\"\"\n"
     "    prev, held, erroring, failures = None, set(), False, 0\n"
     "    out = []\n"
     "    for row in rows:\n"
     "        events = set()\n"
     "        d = row.get('data')\n"
     "        if d is None:\n"
     "            failures += 1\n"
     "            if failures == 2:\n"
     "                events.add('unreadable_twice')\n"
     "        else:\n"
     "            failures = 0\n"
     "            events |= changes(prev, d)\n"
     "            now = standing(d)\n"
     "            events |= now - held\n"
     "            held = now\n",
     "def running(d):\n"
     "    return sorted(r for r, s in d['runs'].items() if s == 'running')\n"
     "\n\n"
     "def has_step(d, rid):\n"
     "    t = d['timing'].get(rid)\n"
     "    return isinstance(t, dict) and t['mtime'] is not None\n"
     "\n\n"
     "def watch3(prev, d, t):\n"
     "    \"\"\"v3 (sealed B1-B6, B10, B11) on one good round of probe v5.2: (events that wake each time, standing conditions).\n"
     "    t carries what earlier rounds showed; a deadline starts at the server_epoch of the first round that showed the stage before it.\"\"\"\n"
     "    now, out, cond = d['server_epoch'], set(), set()\n"
     "    if not d['hold'] and t['hold_gone'] is None:\n"
     "        t['hold_gone'] = now\n"
     "    if d['sums'] and t['sums'] is None:\n"
     "        t['sums'] = now\n"
     "    if d['prepared'] and t['prepared'] is None:\n"
     "        t['prepared'] = now\n"
     "    for rid in d['runs']:\n"
     "        t['seen'].setdefault(rid, now)\n"
     "    if t['hold_gone'] is not None and not d['sums'] and now - t['hold_gone'] > D_SUMS and 'sums_overdue' not in t['fired']:\n"
     "        out.add('sums_overdue')\n"
     "    if t['sums'] is not None and not d['prepared'] and now - t['sums'] > D_FREEZE and 'freeze_overdue' not in t['fired']:\n"
     "        out.add('freeze_overdue')\n"
     "    if t['prepared'] is not None and not d['runs'] and now - t['prepared'] > D_LAUNCH and 'launch_overdue' not in t['fired']:\n"
     "        out.add('launch_overdue')\n"
     "    t['fired'].update(out)\n"
     "    for rid in running(d):\n"
     "        if not has_step(d, rid) and now - t['seen'][rid] > D_FIRST_STEP and rid not in t['late_runs']:\n"
     "            t['late_runs'].update([rid])\n"
     "            out.add('first_step_overdue')\n"
     "    stalled = {rid for rid in running(d) if has_step(d, rid) and now - d['timing'][rid]['mtime'] > D_STALL}\n"
     "    if stalled - t['stalled']:\n"
     "        out.add('training_stalled')\n"
     "    t['stalled'] = stalled\n"
     "    if set(d['finished']) - {r for r, s in (prev['runs'] if prev else {}).items() if s == 'finished'}:\n"
     "        out.add('seed_finished')\n"
     "    if prev and prev['daemon'] and d['daemon'] and sorted(prev['daemon']) != sorted(d['daemon']):\n"
     "        out.add('daemon_pid_changed')\n"
     "    ecc = d['ecc_gpu0']\n"
     "    if isinstance(ecc, dict):\n"
     "        if t['ecc'] is not None and ecc['uncorrected'] > t['ecc']:\n"
     "            out.add('ecc_uncorrected_grew')\n"
     "        t['ecc'] = ecc['uncorrected']\n"
     "    if t['gpus'] is not None and d['gpu_list'] != t['gpus']:\n"
     "        out.add('gpu_list_changed')\n"
     "    t['gpus'] = d['gpu_list']\n"
     "    t['mismatch'] = t['mismatch'] + 1 if len(running(d)) != d['trainers'] else 0\n"
     "    if t['mismatch'] >= MISMATCH_READINGS:\n"
     "        cond.add('trainers_mismatch')\n"
     "    if any(THIRD_RUN.match(r) for r in d['first1000']):\n"
     "        cond.add('third_seed_1000_steps')\n"
     "    window = (d['sums'] and not d['prepared']) or (d['prepared'] and not d['runs'])\n"
     "    if d['daemon'] and d['state_mtime'] is not None and not window and now - d['state_mtime'] > D_STATE:\n"
     "        cond.add('state_stale')\n"
     "    return out, cond\n"
     "\n\n"
     "def replay(rows):\n"
     "    \"\"\"[(seq, sorted events)] for every round.  Pure: the same rows always give the same events.\n"
     "    v3: the seq given is the largest seq so far, so a repeated or lower seq (a second watcher on the log) comes after what was already\n"
     "    acknowledged and raises duplicate_seq (B7); the v3 events are judged only on rounds that carry server_epoch (probe v5.2).\"\"\"\n"
     "    prev, held, erroring, failures = None, set(), False, 0\n"
     "    t = {'hold_gone': None, 'sums': None, 'prepared': None, 'seen': {}, 'fired': set(), 'late_runs': set(), 'stalled': set(),\n"
     "         'ecc': None, 'gpus': None, 'mismatch': 0, 'v52': False}\n"
     "    top = None\n"
     "    out = []\n"
     "    for row in rows:\n"
     "        events = set()\n"
     "        if top is not None and row['seq'] <= top:\n"
     "            events.add('duplicate_seq')\n"
     "        top = row['seq'] if top is None else max(top, row['seq'])\n"
     "        d = row.get('data')\n"
     "        if d is None:\n"
     "            failures += 1\n"
     "            if failures == 2:\n"
     "                events.add('unreadable_twice')\n"
     "            elif failures > 2 and (failures - 2) % AGAIN_EVERY == 0:\n"
     "                events.add('unreadable_again')\n"
     "        else:\n"
     "            failures = 0\n"
     "            events |= changes(prev, d)\n"
     "            now = standing(d)\n"
     "            if 'server_epoch' in d:\n"
     "                t['v52'] = True\n"
     "                woke, cond = watch3(prev, d, t)\n"
     "                events |= woke\n"
     "                now |= cond\n"
     "            elif t['v52']:\n"
     "                now.add('probe_fields_missing')\n"
     "            events |= now - held\n"
     "            held = now\n"),
    ("        out.append((row['seq'], sorted(events)))\n", "        out.append((top, sorted(events)))\n"),
    ("            print('%s EVENT seq=%d bad_round %r' % (stamp(), a.after, exc), flush=True)\n            return 12\n",
     "            print('%s EVENT seq=%d bad_round %r' % (stamp(), a.after, exc), flush=True)\n            return 12\n"
     "        if rows and a.after > result[-1][0]:  # v3, B8: never accept an --after that silently skips everything\n"
     "            print('%s EVENT seq=%d after_beyond_log newest=%d' % (stamp(), a.after, result[-1][0]), flush=True)\n"
     "            return 12\n"),
])

# ---- 4. local process check v3 (sealed D1)
derive('checks/s11_local_processes_v2.py', 'checks/s18_local_processes_v3.py', [
    ('"""CL528 package: local process check for watcher v5 and alarm v2 (both python.exe) plus the transfer loop.\n'
     'usage: python checks/s11_local_processes_v2.py WATCHER_PID_FILE ALARM_PID_FILE\n'
     'Only `tasklist` (image names and pids).  The transfer loop stays an inference, through s07_local_processes_v1.py run unchanged."""\n',
     '"""CL555 ruling 2: local process check v3 for watcher v5.3 and alarm v3 (both python.exe) plus the transfer loop.  NOT approved.\n'
     'usage: python checks/s18_local_processes_v3.py WATCHER_PID_FILE ALARM_PID_FILE\n'
     'The watcher is judged by the epoch of the newest complete ROUND line in the log named by the LOG line of its pid file (fresh when at most\n'
     'ROUND_AGE_MAX seconds old; sealed item D1, CL548 section 1 last item), never by the log\'s modification time, and tasklist must show its\n'
     'recorded pid as a python.exe.  The alarm is judged by tasklist only.  tasklist gives image names and pids, no command lines: a reused\n'
     'pid is not told apart.  Rows of a second writer (a seq not above every earlier one) are counted, not attributed.\n'
     'The transfer loop stays an inference, through s07_local_processes_v1.py run unchanged."""\n'),
    ('import csv\nimport io\nimport pathlib\nimport re\nimport subprocess\nimport sys\n',
     'import csv\nimport io\nimport json\nimport pathlib\nimport re\nimport subprocess\nimport sys\nimport time\n'),
    ("H = pathlib.Path(__file__).resolve().parent.parent\n"
     "p = subprocess.run([sys.executable, str(H / 'checks/s07_local_processes_v1.py')], stdout=subprocess.PIPE, stderr=subprocess.PIPE, timeout=200)\n"
     "if p.returncode:\n"
     "    print('S07_ERROR rc=%d' % p.returncode)\n"
     "    raise SystemExit(4)\n"
     "for line in p.stdout.decode('utf-8', 'replace').splitlines():\n"
     "    if line.startswith(('NOW', 'LOG pipeline', 'PIPELINE')):\n"
     "        print(line)\n"
     "t = subprocess.run(['tasklist', '/FI', 'IMAGENAME eq python.exe', '/FO', 'CSV', '/NH'], stdout=subprocess.PIPE, stderr=subprocess.PIPE, timeout=90)\n"
     "if t.returncode:\n"
     "    print('TASKLIST_ERROR rc=%d' % t.returncode)\n"
     "    raise SystemExit(4)\n"
     "pids = {int(r[1]) for r in csv.reader(io.StringIO(t.stdout.decode('oem', 'replace'))) if len(r) >= 2 and r[0].lower() == 'python.exe'}\n"
     "for tag, rel in (('WATCHER_V5', sys.argv[1]), ('ALARM_V2', sys.argv[2])):\n"
     "    m = re.search(r'^WINPID (\\d+)\\s*$', (H / rel).read_text(encoding='utf-8'), re.M)\n"
     "    print('%s recorded_pid=%s is_python_now=%s' % (tag, m and m.group(1), bool(m) and int(m.group(1)) in pids))\n",
     "H = pathlib.Path(__file__).resolve().parent.parent\n"
     "S07 = H / 'checks/s07_local_processes_v1.py'\n"
     "ROUND_AGE_MAX = %d  # seconds (sealed D1); copied by checks/s18_make_watch_v5_3.py from records/s18_deadlines_1.txt\n"
     "\n\n"
     "def tasklist_pids():\n"
     "    \"\"\"(tasklist rc, pids of the python.exe processes now): image names and pids only.\"\"\"\n"
     "    t = subprocess.run(['tasklist', '/FI', 'IMAGENAME eq python.exe', '/FO', 'CSV', '/NH'], stdout=subprocess.PIPE, stderr=subprocess.PIPE, timeout=90)\n"
     "    return t.returncode, {int(r[1]) for r in csv.reader(io.StringIO(t.stdout.decode('oem', 'replace'))) if len(r) >= 2 and r[0].lower() == 'python.exe'}\n"
     "\n\n"
     "def newest_round(log):\n"
     "    \"\"\"(newest complete ROUND row or None, rows whose seq is not above every earlier seq, unreadable ROUND lines).  Never the mtime.\"\"\"\n"
     "    if log is None or not log.is_file():\n"
     "        return None, 0, 0\n"
     "    text = log.read_text(encoding='utf-8', errors='replace')\n"
     "    newest, top, lower, bad = None, None, 0, 0\n"
     "    for line in text[:text.rfind('\\n') + 1].splitlines():\n"
     "        if not line.startswith('ROUND '):\n"
     "            continue\n"
     "        try:\n"
     "            row = json.loads(line[6:])\n"
     "            seq, epoch = int(row['seq']), float(row['epoch'])\n"
     "        except (ValueError, KeyError, TypeError):\n"
     "            bad += 1\n"
     "            continue\n"
     "        if top is not None and seq <= top:\n"
     "            lower += 1\n"
     "        top = seq if top is None else max(top, seq)\n"
     "        newest = dict(row, seq=seq, epoch=epoch)\n"
     "    return newest, lower, bad\n"
     "\n\n"
     "def main(argv):\n"
     "    p = subprocess.run([sys.executable, str(S07)], stdout=subprocess.PIPE, stderr=subprocess.PIPE, timeout=200)\n"
     "    if p.returncode:\n"
     "        print('S07_ERROR rc=%%d' %% p.returncode)\n"
     "        return 4\n"
     "    for line in p.stdout.decode('utf-8', 'replace').splitlines():\n"
     "        if line.startswith(('NOW', 'LOG pipeline', 'PIPELINE')):\n"
     "            print(line)\n"
     "    rc, pids = tasklist_pids()\n"
     "    if rc:\n"
     "        print('TASKLIST_ERROR rc=%%d' %% rc)\n"
     "        return 4\n"
     "    alive, log = {}, None\n"
     "    for tag, rel in (('WATCHER_V53', argv[0]), ('ALARM_V3', argv[1])):\n"
     "        text = (H / rel).read_text(encoding='utf-8')\n"
     "        m = re.search(r'^WINPID (\\d+)\\s*$', text, re.M)\n"
     "        alive[tag] = bool(m) and int(m.group(1)) in pids\n"
     "        print('%%s recorded_pid=%%s is_python_now=%%s' %% (tag, m and m.group(1), alive[tag]))\n"
     "        if tag == 'WATCHER_V53':\n"
     "            named = re.search(r'^LOG (.+?)\\s*$', text, re.M)\n"
     "            log = H / named.group(1) if named else None\n"
     "    row, lower, bad = newest_round(log)\n"
     "    age = time.time() - row['epoch'] if row else None\n"
     "    fresh = age is not None and age <= ROUND_AGE_MAX\n"
     "    print('WATCHER_V53_ROUND log=%%s newest_seq=%%s newest_at=%%s age_s=%%s fresh=%%s lower_or_repeated_seq=%%d unreadable_round_lines=%%d'\n"
     "          %% (log, row and row['seq'], row and row.get('at'), 'none' if age is None else '%%.0f' %% age, fresh, lower, bad))\n"
     "    print('WATCHER_V53 alive=%%s (a python.exe at its recorded pid and its newest round at most %%d s old)'\n"
     "          %% (alive['WATCHER_V53'] and fresh, ROUND_AGE_MAX))\n"
     "    print('ALARM_V3 alive=%%s (tasklist only)' %% alive['ALARM_V3'])\n"
     "    return 0\n"
     "\n\n"
     "if __name__ == '__main__':\n"
     "    raise SystemExit(main(sys.argv[1:]))\n" % C['ROUND_AGE_MAX']),
])

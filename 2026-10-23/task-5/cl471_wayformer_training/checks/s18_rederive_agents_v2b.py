"""v2b (CL565 D1; reason: checks/s18_rederive_agents_v2.reason.txt; v2 did not compile).  CL555 section 5: re-derive, by this saved script, every conclusion of the three subagents that the delivery uses.  Fixed before its run.
Reads named files of this task only.  Prints one line per item and a last line REDERIVE items=N differences=K.
Not compared: the wording of the drafts, the design choices (those are reviewed, not re-derived)."""
import hashlib
import math
import pathlib
import re

H = pathlib.Path(__file__).resolve().parent.parent
bad, n = [], [0]


def item(name, ok, seen=''):
    n[0] += 1
    print('%s %s | observed %s' % ('OK  ' if ok else 'DIFF', name, str(seen)[:300]))
    if not ok:
        bad.append(name)


def text(rel):
    return (H / rel).read_text(encoding='utf-8', errors='replace').replace('\r\n', '\n')


def sha(rel):
    return hashlib.sha256((H / rel).read_bytes()).hexdigest()


# A  every file the agents name, with the SHA they report
CLAIMED = {
    'checks/s18_watch_v5_3.reason.txt': '917805119a9af3ba7fa64d36a18777c3347738f2f8e22db5fdf03400ef63e622',
    'checks/s18_derive_deadlines_v1.py': 'cb168a186931ea4e7487029106026d968a53785a9633109bb8b5afd4e4c15067',
    'checks/s18_derive_deadlines_v1_1.reason.txt': 'b9517c94035d921d03b219805f2166fc53038c0fd59a73f3c0d589bcf85012d2',
    'checks/s18_derive_deadlines_v1_1.py': '3c184744f6b226087a110e8ad73163fab36a12391ee299c173cb0b9c0582f358',
    'records/s18_deadlines_1.txt': '00938f8e9287e5053a392814e0f3a6bb4c8dd96bd40d91ceaf3c18f04abfe045',
    'checks/s18_make_watch_v5_3.py': 'd1027b9fe7ee57931c791a5fa8428bb50fc46c187b50346b586d70e607ddd78f',
    'remote/watch_probe_v5_2.py': '8de9295ad05cc5282852577b278b12a8f740f910dc176e8dcafaa0f33b476c8b',
    'remote/watch_v5_3.py': '24fd4a62a6157a6a506be5842523bc8351a3e75553862b067509ae65645a8f69',
    'checks/s18_watch_alarm_v3.py': '7db45ff24a289da75742efad0542f5fa2dec4038e1796f49263298f60047e2dc',
    'checks/s18_local_processes_v3.py': '4d1c97fb98f041c6d6c657505a0478bcc1fa131adc1e6a86052d727ce8b9d084',
    'checks/s18_compile_watch_v1.py': '21142de2a85a6f8bd41e97d8dd8ce3ccbbeb50161e1ad1cd78b2ae8b95534645',
    'checks/s18_drill_watch_v3.py': 'a9c7d9fe1fcc0ae4e54f7ffbff43c646beb4f2b485031a6a9925b38e42c9212d',
    'records/s18_watch_drill_3.txt': '596dc781ed0fed954318d17ee5ea79ec04949887b9807cdc139cc70018cf28c9',
    'records/s18_count_table_draft.md': 'f367b54cc0ee82eaa63369de9ac0f40bac9a9b450d9950b63cf3e24d23846d49',
    'records/s18_step_table_draft.md': '32665e3c2b08708613d62629772c6b87ca99fc66b8652787c7a77c154f6fcaa3',
    'checks/s18_verify_tables_v1.py': '84f7a4111382c4b9580b5d2e11f8c3ac1e28e3c42a67e7a2d605c06b14cd5c69',
    'records/s18_verify_tables_1.txt': 'aa79435e390d25af8a3c9c5b9ca66e8a80217b4e33f5eb06eb915ab145e5d8af',
    'records/s18_prereqs_draft.md': '3ccb9226cc4c4fcb7bd9ab95b95cbb3f75c088402f79dee26f371272d0033e28',
    'checks/s18_verify_prereqs_v1.py': 'a6f81576a08f259cc15934ee28616bad4f212baf0a39fc1e20ea9b016f8c16b3',
    'records/s18_verify_prereqs_1.txt': 'e94a13e8ef5849fbe7312706b205e7cafc28bf25d77c5dd868d781f73e5bd848',
}
for rel, want in CLAIMED.items():
    item('A sha %s' % rel, (H / rel).is_file() and sha(rel) == want, sha(rel)[:16] if (H / rel).is_file() else 'absent')
for rel, line in (('records/s18_watch_drill_v3.sha256', 'checks/s18_drill_watch_v3.py'), ('records/s18_verify_tables_v1.sha256', 'checks/s18_verify_tables_v1.py'),
                  ('records/s18_verify_prereqs_v1.sha256', 'checks/s18_verify_prereqs_v1.py')):
    m = re.search(r'([0-9a-f]{64})\s+\*?\S*%s' % re.escape(line.split('/')[-1]), text(rel))
    item('A check fixed before its run: %s' % line, bool(m) and m.group(1) == sha(line), m and m.group(1)[:16])

# B  the probe's ECC query is the one confirmed read-only on 142
probe, probe1 = text('remote/watch_probe_v5_2.py'), text('remote/watch_probe_v5_1.py')
f2 = re.search(r"^ECC_FIELDS = '([^']+)'", probe, re.M).group(1)
q = re.search(r'^nvidia-smi -i 0 --query-gpu=(\S+) ', text('checks/s18_ecc_query_142_v1.sh'), re.M).group(1)
rec = text('records/s18_ecc_query_142_1.txt')
item('B ECC fields of the probe = the fields queried read-only on 142', f2 == q, (f2, q))
item('B 142 answered that query for GPU 0 with rc 0 and four columns', bool(re.search(r'^0, \d+, \d+, Enabled\nrc=0$', rec, re.M)), re.findall(r'^0, .*$', rec, re.M))
item('B ssh log of that query: rc 0', '[ssh_log] #124 host=10.2.15.142 rc=0' in rec)

# C  probe v5.2 keeps every code line of v5.1 (all but the docstring and the nvidia-smi -L line it now assigns)
body1 = probe1.split('"""', 2)[2].splitlines()
missing = [x for x in body1 if x.strip() and x not in probe.splitlines()]
item('C every code line of probe v5.1 is in v5.2, except the nvidia-smi -L call and d = {}', sorted(m.strip() for m in missing) ==
     sorted(["subprocess.run(['nvidia-smi', '-L'], stdout=subprocess.PIPE, stderr=subprocess.PIPE, timeout=30, check=True)", 'd = {}']), missing)
item('C the probe writes nothing: no open for writing, no os.remove/rename/mkdir', not re.search(r"open\([^)]*['\"][wax]|os\.(remove|unlink|rename|replace|mkdir|makedirs|rmdir)\(", probe))

# D  watcher v5.3 = v5.2 but its docstring and the probe file name
w2, w3 = text('remote/watch_v5_2.py'), text('remote/watch_v5_3.py')
c2, c3 = w2.split('"""', 2)[2], w3.split('"""', 2)[2]
item('D watcher v5.3 code = v5.2 code with watch_probe_v5_1.py -> watch_probe_v5_2.py', c3 == c2.replace("'watch_probe_v5_1.py'", "'watch_probe_v5_2.py'") and c3 != c2)

# E  deadlines recomputed here from the records, then compared with the alarm's and the process check's constants
m = re.search(r'^LZF_BYTES 20 (\d+)$', text('records/s18_measure_142_1.txt'), re.M)
nbytes = int(m.group(1))
m = re.search(r'^HASH_1GIB start=([\d.]+) end=([\d.]+) pipe_rc=0 0$', text('records/s18_measure_hash_142_2.txt'), re.M)
hash_s = nbytes / ((1 << 30) / (float(m.group(2)) - float(m.group(1))))
meas = text('records/s18_measure_142_1.txt')
gaps = []
for block in meas.split('\nRUN ')[1:]:
    spans = re.findall(r'^TIMING timing_rank0\.jsonl rows=\d+ span_s=([\d.]+) ', block, re.M)
    mt = re.search(r"^MTIMES \{.*'run_record\.json': (\d+),.*'timing_rank0\.jsonl': (\d+)", block, re.M)
    if spans and mt:
        gaps.append(int(mt.group(2)) - float(spans[0]) - int(mt.group(1)))
start_gap = max(gaps)
iv = int(re.search(r'^CONDITION_INTERVALS max=(\d+) over_720=0$', text('records/s18_condition_intervals_1.txt'), re.M).group(1))
ceil600 = lambda s: int(math.ceil(s / 600.0) * 600)
mine = {'D_SUMS': ceil600(2 * (120 + hash_s)), 'D_FREEZE': ceil600(720 + 2 * hash_s), 'D_LAUNCH': ceil600(2 * 2 * 60 + 2 * 1800),
        'D_FIRST_STEP': ceil600(1.5 * (2 * hash_s + start_gap)), 'D_STALL': 2 * 600, 'D_STATE': 2 * 720, 'STALE_DEFAULT': 2 * (600 + 60)}
print('INPUTS bytes=%d hash_s=%.1f start_gap_s=%.2f (runs=%d) neighbour_interval_max=%d' % (nbytes, hash_s, start_gap, len(gaps), iv))
alarm = text('checks/s18_watch_alarm_v3.py')
for k, v in mine.items():
    if k == 'STALE_DEFAULT':
        a = re.search(r"^    ap\.add_argument\('--stale', type=float, default=(\d+)\.0\)$", alarm, re.M)
    else:
        a = re.search(r'^%s = (\d+)' % k, alarm, re.M)
    item('E %s recomputed %d = alarm constant' % (k, v), bool(a) and int(a.group(1)) == v, a and a.group(1))
procs = text('checks/s18_local_processes_v3.py')
a = re.search(r'^ROUND_AGE_MAX = (\d+)', procs, re.M)
item('E ROUND_AGE_MAX of the process check = 900 (15 minutes, sealed D1)', bool(a) and int(a.group(1)) == 900, a and a.group(1))
item('E the 720 s bound covers every measured interval between waiting lines', iv <= 720, iv)

# F  results of the agents' own checks
item('F drill v3: 163 items, 0 different', text('records/s18_watch_drill_3.txt').rstrip().endswith('WATCH_DRILL items=163 differences=0 []'))
vt = text('records/s18_verify_tables_1.txt')
item('F tables check: last line', vt.rstrip().splitlines()[-1].startswith('TABLES citations=410 fragments=426 differences=2'), vt.rstrip().splitlines()[-1])
ct, st = text('records/s18_count_table_draft.md').splitlines(), text('records/s18_step_table_draft.md').splitlines()
item('F tables check: the two differences are the legend examples (count draft line 8, step draft line 3), not table rows',
     '«…»' in ct[7] and '«…»' in st[2] and not ct[7].startswith('|') and not st[2].startswith('|'), (ct[7][:80], st[2][:80]))
item('F prerequisites check: 147 citations, 195 fragments, 0 different', 'PREREQS citations=147 fragments=195 differences=0' in text('records/s18_verify_prereqs_1.txt'))

# G  facts the delivery takes from the agents, read at the cited lines
es, te, fd = text('entry/entry_samples.py').splitlines(), text('entry/train_entry.py').splitlines(), text('remote/formal_daemon_v3_2.py').splitlines()
item('G the entry hashes each 0.h5 in check_read_binding (entry_samples.py:83, :120)', es[82].startswith('def check_read_binding')
     and es[99].strip() == 'for root in roots:' and "expected = os.path.join(root['h5_dir'], str(frozen.get('h5_name')))" in es[113]
     and 'sha256_file(expected)' in es[119], (es[99].strip(), es[113].strip()[:90], es[119].strip()[:60]))
item('G build_data calls check_read_binding (train_entry.py:591)', 'check_read_binding' in te[590], te[590][:100])
item('G two card_idle calls before the first launch (formal_daemon_v3_2.py:328), each card_state runs nvidia-smi twice (:80, :84)',
     'card_idle(c) for _, c in FIRST' in fd[327] and 'smi(' in fd[79] and 'smi(' in fd[83], (fd[327].strip(), fd[79].strip()[:50], fd[83].strip()[:50]))
item('G make_frozen and make_config are run without a timeout (formal_daemon_v3_2.py:116, :150-152); the checker has 1800 s (:183)',
     'timeout' not in fd[115] and 'timeout' not in ''.join(fd[149:152]) and 'timeout=1800' in fd[182])
print('REDERIVE items=%d differences=%d %s' % (n[0], len(bad), bad))
raise SystemExit(1 if bad else 0)

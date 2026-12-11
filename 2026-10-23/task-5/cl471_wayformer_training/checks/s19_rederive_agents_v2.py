"""v2 (reason: checks/s19_rederive_agents_v2.reason.txt).  CL565 section 4: re-derive, by this saved script, the conclusions of the two subagents of this round that the delivery uses.  Fixed
before its run.  Reads named files of this task only.  Prints one line per item and REDERIVE items=N differences=K.
Not compared: wording of the tables, design choices (those are reviewed, not re-derived)."""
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


CLAIMED = {
    'checks/s19_watch_v5_4.reason.txt': '6419d3a69c5ab83ca8aa4516854ee055216d2146a716d7bca46fc1b4a8f1d0e3',
    'checks/s19_derive_deadlines_v2.py': 'd400018939efbc07f7f59a908d63d1589e751e9e738256fb7c199c6d249c461f',
    'records/s19_deadlines_2.txt': '6adc92f14df7e847822bf93e8107671a40d81aabd1d668308578321618cd0f16',
    'checks/s19_make_watch_v5_4.py': '42b13d59a01b3345082215296295723efc266cac0a62d98619d3a961a8e92c16',
    'remote/watch_probe_v5_3.py': 'ad0662e95a45e71bbbbd074c0678a114c5c91ce29d82bb7f3ad5a8b785a212d8',
    'remote/watch_v5_4.py': '2dedeedeac4cb679890863736eef8f7426925e07dc07434ca30444f135e8c88f',
    'checks/s19_watch_alarm_v3_1.py': '10d84668f28868252f73bd90ba9d211a058c1eaa64bba4d1bf685cb604e5f0aa',
    'checks/s19_compile_watch_v2.py': 'b9bd7c59cf2da13a1108de9ce788a2bdd1793b89e6301b719b4036cb76eed37a',
    'checks/s19_build_drill_v4.py': 'a726fab48528bb605fae30b7ec06f9d5b907a3c8c9816a845256c1ec3c2bab87',
    'checks/s19_drill_watch_v4.py': 'a22c7282581856c339bfccfa81a27fbb0e67c8706c5b3a7b23b2f0b2b3505c85',
    'records/s19_watch_drill_4.txt': '356361136db7d3b5d6b91c6f847c3eb11921311bab9c613cb1e5809c97d05282',
    'records/s19_count_table_final.md': '8d79e071ee6a7b1b5d270906102553404523e61babb5d858ea2d915566cc22c6',
    'records/s19_step_table_final.md': '2cf49162d2077d01a6047066e89a6ce425d4fdf93eb4e87fcb67c68cfdda178a',
    'records/s19_prereqs_final.md': 'fc1eee2de2fa654aee1b4cdefa0172a96bfa6c90280cd939857aa8e5955a4ae0',
    'checks/s19_verify_final_tables_v1.py': '539545104867bdb4105079536e1b21c76779f5d0c5a15214a71feccb21a9d811',
    'records/s19_verify_final_tables_1.txt': '2456d38b91a26b395f88409f344d64b72db9f4c45a3e4803ddfa52b1766e830d',
}
for rel, want in CLAIMED.items():
    ok = (H / rel).is_file()
    item('A sha %s' % rel, ok and sha(rel) == want, sha(rel)[:16] if ok else 'absent')
for rel, script in (('records/s19_watch_drill_v4.sha256', 'checks/s19_drill_watch_v4.py'),
                    ('records/s19_verify_final_tables_v1.sha256', 'checks/s19_verify_final_tables_v1.py')):
    m = re.search(r'([0-9a-f]{64})\s+\*?\S*%s' % re.escape(script.split('/')[-1]), text(rel))
    item('A check fixed before its run: %s' % script, bool(m) and m.group(1) == sha(script), m and m.group(1)[:16])

probe, probe1 = text('remote/watch_probe_v5_3.py'), text('remote/watch_probe_v5_1.py')
q = re.search(r'^nvidia-smi --query-gpu=(\S+) ', text('checks/s19_ecc_query_142_v2.sh'), re.M).group(1)
item('B probe v5.3 asks exactly the ECC fields confirmed read-only on 142 without -i', ("'%s'" % q) in probe or ('--query-gpu=' + q) in probe, q)
rec = text('records/s19_ecc_query_142_2.txt')
item('B 142 answered one line per GPU, index order, rc 0', bool(re.search(r'^0, \d+, \d+, Enabled\n1, \d+, \d+, Enabled\nrc=0$', rec, re.M)), rec[:80])
body1 = probe1.split('"""', 2)[2].splitlines()
missing = sorted(x.strip() for x in body1 if x.strip() and x not in probe.splitlines())
item('C every code line of probe v5.1 is in v5.3, except the nvidia-smi -L call and d = {} (as in v5.2)', missing ==
     sorted(["subprocess.run(['nvidia-smi', '-L'], stdout=subprocess.PIPE, stderr=subprocess.PIPE, timeout=30, check=True)", 'd = {}']), missing)
item('C the probe writes nothing: no open for writing, no os.remove/rename/mkdir', not re.search(r"open\([^)]*['\"][wax]|os\.(remove|unlink|rename|replace|mkdir|makedirs|rmdir)\(", probe))
w4 = text('remote/watch_v5_4.py')
item('D watcher v5.4: --probe-sha256 required, exit 3 at start and 4 before a round on a mismatch, digest per row',
     "ap.add_argument('--probe-sha256', required=True" in w4 and 'return 3' in w4 and 'return 4' in w4 and "'probe_sha256_16'" in w4
     and "'watch_probe_v5_3.py'" in w4)

m = re.search(r'^LZF_BYTES 20 (\d+)$', text('records/s18_measure_142_1.txt'), re.M)
nbytes = int(m.group(1))
m = re.search(r'^HASH_1GIB start=([\d.]+) end=([\d.]+) pipe_rc=0 0$', text('records/s18_measure_hash_142_2.txt'), re.M)
hash_s = nbytes / ((1 << 30) / (float(m.group(2)) - float(m.group(1))))
gaps = []
for block in text('records/s18_measure_142_1.txt').split('\nRUN ')[1:]:
    spans = re.findall(r'^TIMING timing_rank0\.jsonl rows=\d+ span_s=([\d.]+) ', block, re.M)
    mt = re.search(r"^MTIMES \{.*'run_record\.json': (\d+),.*'timing_rank0\.jsonl': (\d+)", block, re.M)
    if spans and mt:
        gaps.append(int(mt.group(2)) - float(spans[0]) - int(mt.group(1)))
ceil600 = lambda s: int(math.ceil(s / 600.0) * 600)
d_launch = ceil600(2 * 2 * 60 + 2 * 1800)
mine = {'D_SUMS': ceil600(2 * (120 + hash_s)), 'D_FREEZE': ceil600(720 + 2 * hash_s), 'D_LAUNCH': d_launch,
        'D_FIRST_STEP': ceil600(1.5 * (2 * hash_s + max(gaps))), 'D_STALL': 2 * 600, 'D_STATE': 2 * 720,
        'D_RESTART': d_launch, 'D_THIRD': d_launch + 600}
alarm = text('checks/s19_watch_alarm_v3_1.py')
for k, v in mine.items():
    a = re.search(r'^%s = (\d+)' % k, alarm, re.M)
    item('E %s recomputed %d = alarm v3.1 constant' % (k, v), bool(a) and int(a.group(1)) == v, a and a.group(1))
a = re.search(r"^    ap\.add_argument\('--stale', type=float, default=(\d+)\.0\)$", alarm, re.M)
item('E stale default 1320 = 2 x (600 + 60)', bool(a) and int(a.group(1)) == 2 * (600 + 60), a and a.group(1))
item('E the daemon idle sleep is 600 s (the +600 of D_THIRD)', 'time.sleep(60 if young else 600)' in text('remote/formal_daemon_v3_2.py'))

item('F drill v4: 212 items, 0 different', text('records/s19_watch_drill_4.txt').rstrip().endswith('WATCH_DRILL items=212 differences=0 []'))
item('F final tables check: 880 citations, 985 fragments, 0 different',
     'FINAL_TABLES citations=880 fragments=985 differences=0' in text('records/s19_verify_final_tables_1.txt'))
for ev in ('restart_overdue', 'third_seed_overdue', 'no_run_left', 'old_probe'):
    item('G planned event %s exists in alarm v3.1' % ev, re.search(r"\.add\('%s'\)" % ev, alarm) is not None)
step = text('records/s19_step_table_final.md')
item('H step table: the ~193 GB restart condition (CL570 1)', '193' in step and 'entry_budget.py' in step)
item('H step table: recovery after a malformed ROUND line (CL570 2)', 'ALARM_V3-9' in step)
k1 = [x for x in step.splitlines() if x.startswith('| K1 |') and 'formal_tmp' in x]  # v2: the row, not the review id
item('H step table: the tempfile fallback as a known defect with the alarms that see it (CL570 3)', len(k1) == 1 and 'tmp3_low' in k1[0]
     and 'home_zero' in k1[0], [x[:80] for x in k1])
item('I step table: the four CL565 C1 cases', all(x in step for x in ('DRAFTS-12', 'DRAFTS-4', 'DRAFTS-11', 'DRAFTS-16')))
print('REDERIVE items=%d differences=%d %s' % (n[0], len(bad), bad))
raise SystemExit(1 if bad else 0)

"""CL471 supplement 05: machine-check the figures and SHA prefixes the report quotes against the files they come from."""
import hashlib
import pathlib
import re

H = pathlib.Path(__file__).resolve().parent.parent
R = H / 'raw/rehearsal_s05_20261122T190841/files'
rep = (H / 'REPORT_CL471_SUPPLEMENT_05.md').read_text(encoding='utf-8')
bad = []
n = 0


def check(name, ok):
    global n
    n += 1
    print('OK  ' if ok else 'DIFF', name)
    if not ok:
        bad.append(name)


def sha(p):
    return hashlib.sha256((H / p).read_bytes()).hexdigest()


def rec(p):
    return (H / 'records' / p).read_text(encoding='utf-8', errors='replace')


for p in ('remote/formal_daemon_v3.py', 'remote/launch_preconditions_v1.py', 'remote/watch_launch_v4.sh', 'ref241/configs/formal-s20261007-v1.json'):
    check('sha ' + p, sha(p) in rep)
check('prompt sha', hashlib.sha256((H.parent / 'cl498_cl471_daemon_v3/PROMPT_CL471_SUPPLEMENT_05_precondition_daemon_v3.md').read_bytes()).hexdigest().startswith('cbf5f31e'))
check('driver sha', sha('raw/rehearsal_s05_20261122T190841/files/driver.log').startswith('3ca40417') and '3ca40417' in rep)
check('tgz sha', sha('raw/rehearsal_s05_20261122T190841/raw_outputs.tgz').startswith('e0244b13') and 'e0244b13' in rep)
log = (R / 'driver.log').read_text(encoding='utf-8')
cases = [l for l in log.splitlines() if l.startswith('CASE ')]
check('49 cases all OK', len(cases) == 49 and not [l for l in cases if ' FAIL ' in l] and 'REHEARSAL_RESULT PASS cases=49 failed=0' in log)
check('18 dispatched negatives', sum(1 for l in cases if l.startswith('CASE M ') and 'spawned=0' in l) == 18)
check('B 5 reserved', log.count('"records": 705832, "output_root_exists": false') == 5)
check('B0', 'spawned=2 exit_codes=[6, 6] alerts=0 loop_errors=2 restarts=0' in log)
check('short counts', 'batch 0007 has 38062 records, AutoBot 38063' in log)
check('start and end', '19:08:46' in log and '19:24:48' in log)
u = rec('s05_unpack_and_compare_v1.txt')
check('live 205 identical', '205 lines before, 205 after, 0 only before, 0 only after' in u and 'unpacked 305 files' in u)
check('substitutions 3 and 4', 'make_frozen.py: 3' in u and 'make_config.py: 4' in u)
check('diff figures', 'hunks 6, added 93, removed 17' in rec('s05_citations_v1.txt'))
check('70 fields', '"config_fields_compared": 70' in (R / 'worlds/A_natural/w/logs/formal-s20261006-v1.preconditions.txt').read_text(encoding='utf-8'))
t = rec('s05_thresholds_v1.txt')
check('lines', 'HOME_LINE 82000000000' in t and 'TMP3_PER_BATCH 73000000000' in t and '8 batches left 862849018880' in t and '80.682' in t)
w = rec('s05_watcher_real_round_v1.txt')
check('19:05 readings', 'home_avail=311152459776' in w and 'tmp3_avail=4096046940160' in w and 'T19:05' in w)
check('watcher 16', 'WATCHER_TEST pass=16 fail=0' in rec('s05_test_watcher_v1.txt'))
rate = float(re.search(r'fastest decline between consecutive readings ([\d.]+)', t).group(1))
need = int(re.search(r'; need (\d+);', t).group(1)) / 1e9
eight = need + 8 * rate
check('8 h line about 647 GB (computed %.3f)' % eight, 646 < eight <= 648)
c = rec('s05_collect_142_v1.txt')
check('apparent 4.63 GB', 'apparent size of rehearsal: 4633448456' in c)
check('no leftovers', 'leftover rehearsal processes: 0' in c and 'checkpoints in rehearsal: 0; run roots: 0' in c and '0 train_entry, 0 formal daemon' in c)
check('CRLF 317', 'CRLF 317' in rec('s05_line_endings_v1.txt'))
check('scan 48/64', 'tool calls scanned 48 hits 64' in rec('s05_scan_commands.txt'))
for path in sorted(set(re.findall(r'`((?:records|checks|remote)\\[A-Za-z0-9_.]+)`', rep))):
    check('exists ' + path, (H / path.replace('\\', '/')).exists())
print('VERIFY_REPORT checked=%d differences=%d %s' % (n, len(bad), bad))
raise SystemExit(1 if bad else 0)

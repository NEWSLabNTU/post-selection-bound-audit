"""make_seed_r3.py (keeps the job order: formal before certificate, 06's check order) and test_set_r4.py (any number of new check jobs and carried files)."""
from pathlib import Path
H = Path(__file__).resolve().parent


def edit(src, dst, pairs):
    s = (H / src).read_bytes().decode('utf-8')
    for a, b in pairs:
        assert s.count(a) == 1, (s.count(a), a)
        s = s.replace(a, b)
    with open(H / dst, 'xb') as f:
        f.write(s.encode('utf-8'))


edit('make_seed_r2.py', 'make_seed_r3.py', [("json.dumps(config, indent=1, sort_keys=True)", "json.dumps(config, indent=1)"), ('make_seed_r2.py', 'make_seed_r3.py')])
edit('test_set_r3.py', 'test_set_r4.py', [
    ("def check(name, good, note=''):", "ORDER = [x.split() for x in (S / 'jobs' / CHECKS / 'ORDER.txt').read_text().splitlines()]\nPAIRS = [x.split() for x in (S / 'jobs' / CHECKS / 'PAIRS.txt').read_text().splitlines()]\nNEW, MIB = [x[0] for x in ORDER], {x[0]: x[2] for x in ORDER}\n\n\ndef check(name, good, note=''):"),
    ("for d in ('prod_r1/tools',", "for d in ('payload', 'prod_r1/payload', 'prod_r1/tools',"),
    ("    for x in ('cert_off', 'formal_batch64'):\n        d = ", "    for x in ('cert_off', 'formal_batch64'):\n        if 'gpu1_%s_%s' % (x, TAG) in NEW:\n            continue\n        d = "),
    ("'FILES_OK 13' in p.stdout", "'FILES_OK %d' % (3 + len(NEW) + 7 + CARRIED) in p.stdout"),
    ("S, TAG, PROG, BASH, W = ", "CARRIED = int(sys.argv[6]) if len(sys.argv) > 6 else 0          # files of this seed that are new on the server\nS, TAG, PROG, BASH, W = "),
    ("BASH_EXE WORK_DIR(new)  ", "BASH_EXE WORK_DIR(new) [CARRIED]  "),
    ("then three jobs run', len(sup) == 5 and p.stdout.count(' rc 0') == 6,", "then every job runs once', len(sup) == 2 + len(NEW) and p.stdout.count(' rc 0') == len(NEW) + len(PAIRS),"),
    ("x.endswith('--gpu-increment-mib 13312') for x in sup))", "x.endswith('--gpu-increment-mib ' + MIB[re.search(r'/([^/ ]+)\\.json ', x).group(1)]) for x in sup) and [re.search(r'/([^/ ]+)\\.json ', x).group(1) for x in sup] == [NEW[0]] * 2 + NEW)"),
    ("for k in ('K6b', 'K5', 'K6a')))\np = run", "for k in ('K6b', 'K5', 'K6a')) and sum('compare_ledgers.py originals' in x for x in c) == len(PAIRS) - 3)\np = run")])

"""Makes test_set_r5.py from exec/kit/test_set_r4.py: other file counts, and the cases for the second card and for what follows the production."""
import difflib
import hashlib
from pathlib import Path

H = Path(__file__).resolve().parent
b = (H.parent / 'kit/test_set_r4.py').read_bytes()
s = old = b.decode('utf-8')
NEW = '''
# ---- second card and what follows the production (kit08)
CHECKS0 = 'checks_gpu0_%s_w2' % TAG
FLAG = 'prod_r1/log/' + CHECKS0


def more(n):
    if n in (0, 1, 2):
        r = site(('k4_yes', 'k4_no', 'k4_wait')[n], [4, 0, 0], **({'k4': 1} if n == 1 else {}))
        unpack(r, 'START_CHECKS_%s.sh' % TAG.upper())
        if n < 2:
            for x in ('formal_off', 'cert_off'):
                d = r / 'lab/eval_4090_checks_20261212' / ('gpu1_%s_%s' % (x, TAG))
                d.mkdir(exist_ok=True)
                (d / 'LEDGER.jsonl').write_bytes(b'x\\n')
        else:
            (r / 'prod_r1/log' / CHECKS / 'CHAIN_DONE').write_text('x')
        p = run(r, 'tools/chain_checks_%s.sh' % TAG, CHECKS0)
        sup = [x for x in calls(r) if 'supervise' in x]
        check(('two-card control: both jobs on GPU0, both pairs, flag written', 'two-card control refused: no flag', 'GPU1 ledgers never came: no pair compared')[n],
              len(sup) == 3 and all(x.startswith('%d|GPU-24d17003' % seed) for x in sup) and [('formal_off' in x, 'cert_off' in x) for x in sup] == [(True, False), (True, False), (False, True)]
              and sum('compare_ledgers.py pair' in x for x in calls(r)) == (0 if n == 2 else 2) and (r / FLAG / 'K4_PASS.txt').exists() == (n == 0) and 'K4_JUDGE_EXIT %d' % (n > 0) in p.stdout, p.stdout + p.stderr)
    if n in (3, 4, 5):
        r = site(('second_yes', 'second_no', 'second_after_failure')[n - 3], [0, 0] if n < 5 else [0, 3, 0])
        unpack(r, 'START_PROD_%s.sh' % TAG.upper())
        (r / FLAG).mkdir(parents=True)
        if n != 4:
            (r / FLAG / 'K4_PASS.txt').write_text('x')
        p = run(r, 'tools/chain_prod_%s.sh' % TAG, PROD, 'GPU-911e7491-9515-5b40-860a-2a3e24c60be8')
        got = [(re.search(r'/prod_([a-z]+)_', x).group(1), x.split()[-1]) for x in calls(r) if 'supervise' in x]
        want = {3: [('formal', '0'), ('certificate', '8192')], 4: [('formal', '0'), ('certificate', '0')], 5: [('formal', '0'), ('certificate', '8192'), ('certificate', '0')]}[n]
        check(('the certificate uses the second card after the control', 'no flag, no second card', 'after a failed worker the certificate goes on with one card')[n - 3], got == want and 'CHAIN_COMPLETE' in p.stdout, str(got))
    if n == 10:
        r = site('readback_fails', [0, 0], rb=1)
        fill(r, 'START_PROD_%s.sh' % TAG.upper())
        run(r, 'tools/chain_prod_%s.sh' % TAG, PROD, 'GPU-911e7491-9515-5b40-860a-2a3e24c60be8')
        p = run(r, 'tools/readback_%s.sh' % TAG)
        (r / 'prod_r1/log' / PROD / 'readback.log').write_text(p.stdout)
        q = run(r, 'tools/after_prod_%s.sh' % TAG)
        check('must fail: a failed read-back is recorded as failed and nothing follows it', p.stdout.count('READBACK_EXIT 1') == 2 and q.returncode == 1 and 'was not read back' in q.stdout and not any('full_compare' in x for x in calls(r)), p.stdout + q.stdout)
    if n in (6, 7, 8, 9):
        name = ('after_good', 'after_not_read_back', 'after_compare_refused', 'after_nothing')[n - 6]
        r = site(name, [0, 0], **{8: {'full': 5}, 9: {'listed': '0 0'}}.get(n, {}))
        unpack(r, 'START_PROD_%s.sh' % TAG.upper())
        (r / 'prod_r1/log' / PROD / 'readback.log').write_bytes(('x prod_formal_%s READBACK_EXIT 0\\nx prod_certificate_%s READBACK_EXIT %d\\n' % (TAG, TAG, n == 7)).encode())
        (r / 'prod_r1' / ('cause_full_' + TAG) / 'run.sh').write_bytes(b'echo "CAUSE listed $(cat LISTED.txt)"\\n')
        p = run(r, 'tools/after_prod_%s.sh' % TAG)
        log = r / 'prod_r1' / ('cause_full_' + TAG) / 'RUN.log'
        ran = log.read_text() if log.exists() else ''
        c = calls(r) if (r / 'calls').exists() else []
        full = sum('full_compare_r2.py' in x for x in c)
        good = {6: p.returncode == 0 and full == 1 and ran == 'CAUSE listed 7\\n' and 'CAUSE_EXIT 0' in p.stdout, 7: p.returncode == 1 and full == 0 and not ran and 'STOPPED: prod_certificate' in p.stdout,
                8: p.returncode == 1 and full == 1 and not ran and 'STOPPED: full comparison' in p.stdout, 9: p.returncode == 0 and full == 1 and not ran and 'NOTHING_TO_TEST' in p.stdout}[n]
        check('after the production: ' + name, good, p.stdout + p.stderr + ran)


for f in [POOL.submit(more, n) for n in range(11)]:
    f.result()
'''
for x, y in [
    ("'FILES_OK %d' % (3 + len(NEW) + 7 + CARRIED)", "'FILES_OK %d' % (3 + len(NEW) + 7 + 4 + CARRIED)"),
    ("'FILES_OK 7' in p.stdout", "'FILES_OK 19' in p.stdout"),
    ("    k, digest, core, _ = line.split()\n", "    k, digest, core, _, _ = line.split()\n"),
    ("PAUSE=0').replace('sleep 10;', 'sleep 0;')", "PAUSE=0').replace('flock -n 9 ||', 'true ||').replace('sleep 10;', 'sleep 0;')"),
    (" *judge_float64*) exit", " *judge_k4*) if [ -f $R/k4 ] || [ ! -f \"$(echo \"$A\" | sed 's/.*judge_k4.py \\([^ ]*\\) .*/\\1/;s/K4f.json/K4f.rc/')\" ]; then exit 1; fi; echo x > \"${A##* }\"; exit 0;;\n"
     " *full_compare_r2*) exit $(cat $R/full 2>/dev/null || echo 0);;\n *listed_count*) cat $R/listed 2>/dev/null || echo 7 3;;\n *readback_ledger*) exit $(cat $R/rb 2>/dev/null || echo 0);;\n *judge_float64*) exit"),
    ("\n# the ledger program accepts the release of exactly these jobs\n", NEW + "\n# the ledger program accepts the release of exactly these jobs\n"),
    ("def unpack(root, which):", "def unpack(root, which):              # noqa"),
]:
    if s.count(x) != 1:
        raise SystemExit('%d times %r' % (s.count(x), x[:80]))
    s = s.replace(x, y)
# faster, same cases: each start script is unpacked in full (with its digests) once by the case that judges it and once for a pattern; the other sites get a copy; all groups at once
head, rest = s.split("# checks\nr = site('checks_good'")
first, tail = rest.split("def case(n):\n")
keep = [x for x in first.splitlines() if x.startswith("seed = ")]
assert len(keep) == 1
first = "r = site('checks_good'" + first.replace(keep[0] + '\n', '')
s = (head.replace('import re\nimport subprocess\nimport sys\n', 'import re\nimport shutil\nimport subprocess\nimport sys\nimport threading\n')
     + "seed = json.loads(PROG.parents[1].joinpath('jobs', 'gpu1_formal_off_%s.json' % TAG).read_text(encoding='utf-8'))['seed']\nLOCK, PATTERN = threading.Lock(), {}\n\n\n"
     + "def fill(root, which):\n    \"\"\"What unpack leaves, copied from one site where it ran.\"\"\"\n    with LOCK:\n        if which not in PATTERN:\n            t = site('pattern_' + which[:-3], [])\n            if unpack(t, which).returncode:\n"
     + "                raise SystemExit('pattern ' + which)\n            PATTERN[which] = t\n    shutil.copytree(PATTERN[which] / 'prod_r1', root / 'prod_r1', dirs_exist_ok=True)\n\n\n"
     + "def checks():\n" + ''.join('    ' + x + '\n' for x in first.rstrip('\n').split('\n')) + "\n\ndef case(n):\n" + tail)
a, b = s.split("def case(n):\n")
b = b.replace("        unpack(r, 'START_", "        fill(r, 'START_").replace("    p = unpack(r, 'START_PROD_%s.sh' % TAG.upper())\n", "    p = unpack(r, 'START_PROD_%s.sh' % TAG.upper()) if name == 'prod_both' else fill(r, 'START_PROD_%s.sh' % TAG.upper())\n")
s = a + "def case(n):\n" + b
for x, y in [("POOL = ThreadPoolExecutor(6)\nCHECK_CASES = [", "POOL = ThreadPoolExecutor(20)\nCHECK_CASES = [POOL.submit(checks)] + ["),
             ("for f in CHECK_CASES + [POOL.submit(prod, *x) for x in PRODS]:\n    f.result()\n", "PROD_CASES = [POOL.submit(prod, *x) for x in PRODS]\n"),
             ("for f in [POOL.submit(more, n) for n in range(11)]:\n    f.result()\n", "for f in CHECK_CASES + PROD_CASES + [POOL.submit(more, n) for n in range(11)]:\n    f.result()\n")]:
    if s.count(x) != 1:
        raise SystemExit('%d times %r' % (s.count(x), x[:80]))
    s = s.replace(x, y)
compile(s, 'test_set_r5.py', 'exec')
(H / 'test_set_r5.py').write_bytes(s.encode())
(H / 'DIFF_test_set_r5.py.txt').write_bytes(''.join(difflib.unified_diff(old.splitlines(True), s.splitlines(True), 'test_set_r4.py', 'test_set_r5.py', n=0)).encode())

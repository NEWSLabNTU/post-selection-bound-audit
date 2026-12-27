from pathlib import Path
p = Path(__file__).resolve().parents[1] / 'derive_test.py'
s = p.read_text(encoding='utf-8')
a = "compile(s, 'test_set_r5.py', 'exec')\n"
assert s.count(a) == 1
s = s.replace(a, '''# faster, same cases: each start script is unpacked in full (with its digests) once by the case that judges it and once for a pattern; the other sites get a copy; all groups at once
head, rest = s.split("# checks\\nr = site('checks_good'")
first, tail = rest.split("def case(n):\\n")
keep = [x for x in first.splitlines() if x.startswith("seed = ")]
assert len(keep) == 1
first = "r = site('checks_good'" + first.replace(keep[0] + '\\n', '')
s = (head.replace('import re\\nimport subprocess\\nimport sys\\n', 'import re\\nimport shutil\\nimport subprocess\\nimport sys\\nimport threading\\n')
     + "seed = json.loads((S / 'jobs' / CHECKS / 'x').parent.joinpath('ORDER.txt').exists() and PROG.parents[1].joinpath('jobs', 'gpu1_formal_off_%s.json' % TAG).read_text(encoding='utf-8'))['seed']\\nLOCK, PATTERN = threading.Lock(), {}\\n\\n\\n"
     + "def fill(root, which):\\n    \\"\\"\\"What unpack leaves, copied from one site where it ran.\\"\\"\\"\\n    with LOCK:\\n        if which not in PATTERN:\\n            t = site('pattern_' + which[:-3], [])\\n            if unpack(t, which).returncode:\\n"
     + "                raise SystemExit('pattern ' + which)\\n            PATTERN[which] = t\\n    shutil.copytree(PATTERN[which] / 'prod_r1', root / 'prod_r1', dirs_exist_ok=True)\\n\\n\\n"
     + "def checks():\\n" + ''.join('    ' + x + '\\n' for x in first.rstrip('\\n').split('\\n')) + "\\n\\ndef case(n):\\n" + tail)
a, b = s.split("def case(n):\\n")
b = b.replace("        unpack(r, 'START_", "        fill(r, 'START_").replace("    p = unpack(r, 'START_PROD_%s.sh' % TAG.upper())\\n", "    p = unpack(r, 'START_PROD_%s.sh' % TAG.upper()) if name == 'prod_both' else fill(r, 'START_PROD_%s.sh' % TAG.upper())\\n")
s = a + "def case(n):\\n" + b
for x, y in [("POOL = ThreadPoolExecutor(6)\\nCHECK_CASES = [", "POOL = ThreadPoolExecutor(20)\\nCHECK_CASES = [POOL.submit(checks)] + ["),
             ("for f in CHECK_CASES + [POOL.submit(prod, *x) for x in PRODS]:\\n    f.result()\\n", "PROD_CASES = [POOL.submit(prod, *x) for x in PRODS]\\n"),
             ("for f in [POOL.submit(more, n) for n in range(10)]:\\n    f.result()\\n", "for f in CHECK_CASES + PROD_CASES + [POOL.submit(more, n) for n in range(10)]:\\n    f.result()\\n")]:
    if s.count(x) != 1:
        raise SystemExit('%d times %r' % (s.count(x), x[:80]))
    s = s.replace(x, y)
''' + a)
s = s.replace("(S / 'jobs' / CHECKS / 'x').parent.joinpath('ORDER.txt').exists() and PROG", "PROG")
p.write_bytes(s.encode())

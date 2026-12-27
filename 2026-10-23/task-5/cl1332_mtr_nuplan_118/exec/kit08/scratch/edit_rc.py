from pathlib import Path
H = Path(__file__).resolve().parents[1]
p = H / 'derive_kit.py'
s = p.read_text(encoding='utf-8')
a = '     "  echo \\"$(date -Is) K4_JUDGE_EXIT $?\\"\\n"\n'
assert s.count(a) == 1, s.count(a)
s = s.replace(a, '     "  RC=$?\\n"\n     "  echo \\"$(date -Is) K4_JUDGE_EXIT $RC\\"\\n"\n')
b = '    ("def main(cfg_path, out):\\n", '
assert s.count(b) == 1, s.count(b)
s = s.replace(b, '''    ("'  echo \\"$(date -Is) %s READBACK_EXIT $?\\"' % k,", "'  RC=$?', '  echo \\"$(date -Is) %s READBACK_EXIT $RC\\"' % k,"),      # $(date) resets $? before it is printed\n''' + b)
p.write_bytes(s.encode())
q = H / 'derive_test.py'
t = q.read_text(encoding='utf-8')
c = " *listed_count*) cat $R/listed 2>/dev/null || echo 7 3;;\\n"
assert t.count(c) == 1, t.count(c)
t = t.replace(c, c + " *readback_ledger*) exit $(cat $R/rb 2>/dev/null || echo 0);;\\n")
d = "    if n in (6, 7, 8, 9):\n"
assert t.count(d) == 1
t = t.replace(d, '''    if n == 10:
        r = site('readback_fails', [0, 0], rb=1)
        fill(r, 'START_PROD_%s.sh' % TAG.upper())
        run(r, 'tools/chain_prod_%s.sh' % TAG, PROD, 'GPU-911e7491-9515-5b40-860a-2a3e24c60be8')
        p = run(r, 'tools/readback_%s.sh' % TAG)
        (r / 'prod_r1/log' / PROD / 'readback.log').write_text(p.stdout)
        q = run(r, 'tools/after_prod_%s.sh' % TAG)
        check('must fail: a failed read-back is recorded as failed and nothing follows it', p.stdout.count('READBACK_EXIT 1') == 2 and q.returncode == 1 and 'was not read back' in q.stdout and not any('full_compare' in x for x in calls(r)), p.stdout + q.stdout)
''' + d).replace('for n in range(10)]', 'for n in range(11)]')
q.write_bytes(t.encode())

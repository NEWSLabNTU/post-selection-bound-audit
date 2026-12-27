import sys
from pathlib import Path
p = Path(sys.argv[1])
t = p.read_text(encoding='utf-8')
def one(a, b):
    global t
    assert t.count(a) == 1, (t.count(a), a[:60])
    t = t.replace(a, b)
one("    for a, b in ((RP, r + '/prod_r1')", "    for a, b in (('PY=' + RPY, 'PY=\"bash %s/stub.sh\"' % r), (RP, r + '/prod_r1')")
t = t.replace("r / 'prod_r1/tools/readback_%s.sh' % TAG", "r / ('prod_r1/tools/readback_%s.sh' % TAG)")
# independent cases side by side
a = t.index("r = site('checks_failed_worker'")
b = t.index("# production\n")
cases = [c for c in t[a:b].split("r = site(") if c.strip()]
out = 'def case(n):\n'
for i, c in enumerate(cases):
    out += '    if n == %d:\n' % i + ''.join('        ' + x + '\n' if x else '\n' for x in ('r = site(' + c).rstrip('\n').split('\n'))
out += '\n\nPOOL = ThreadPoolExecutor(6)\nCHECK_CASES = [POOL.submit(case, n) for n in range(%d)]\n\n' % len(cases)
t = t[:a] + out + t[b:]
one("for name, codes, want, n in (('prod_both'", "def prod(name, codes, want, n):\n    r = site(name, codes)\nPRODS = (('prod_both'")
one("('prod_refused', [2, 0], 'CHAIN_STOPPED', 1)):\n    r = site(name, codes)\n", "('prod_refused', [2, 0], 'CHAIN_STOPPED', 1))\n@@BODY@@")
head, rest = t.split('@@BODY@@')
body, tail = rest.split("check('formal first, then certificate'", 1)
head = head.replace("def prod(name, codes, want, n):\n    r = site(name, codes)\n", '')
t = head + '\n\ndef prod(name, codes, want, n):\n    r = site(name, codes)\n' + body + '\n\nfor f in CHECK_CASES + [POOL.submit(prod, *x) for x in PRODS]:\n    f.result()\n' + "check('formal first, then certificate'" + tail
one('import sys\nfrom pathlib', 'import sys\nfrom concurrent.futures import ThreadPoolExecutor\nfrom pathlib')
Path(sys.argv[2]).write_bytes(t.encode('utf-8'))

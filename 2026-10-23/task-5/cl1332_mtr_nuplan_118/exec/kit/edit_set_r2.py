"""Writes make_set_r2.py from make_set.py: K7 pair, files that are new on the server, and a set without production start while no release exists.
usage: python -B edit_set_r2.py   (run in place; refuses to overwrite)"""
import hashlib
from pathlib import Path
HERE = Path(__file__).resolve().parent
raw = (HERE / 'make_set.py').read_bytes()
assert hashlib.sha256(raw).hexdigest().startswith('4fe0d200')
s = raw.decode('utf-8')
for a, b in (
    ("ledger program, the job files with their digests and the memory increments in MiB.\"\"\"",
     "ledger program, the job files with their digests and the memory increments in MiB.\nr2 of make_set.py: a seed whose files are not on the server yet lists them under \"carry\"; without \"release_doc\" no production start is written.\"\"\""),
    ("    put(out / 'jobs' / checks / 'PAIRS.txt', ''.join('%s pair %s %s\\n' % (k, name('formal_off'), name(x)) for k, x, _ in pairs))\n",
     "    k7 = 'K7 originals %s -\\n' % name('originals') if name('originals') in new_checks else ''\n    put(out / 'jobs' / checks / 'PAIRS.txt', ''.join('%s pair %s %s\\n' % (k, name('formal_off'), name(x)) for k, x, _ in pairs) + k7)\n"),
    ("    # start of the checks\n    files = {",
     "    extra = {}\n    for x in c.get('carry', []):\n        extra[x['to']] = (T5 / x['path']).read_bytes()\n        if sha(extra[x['to']]) != x['sha256']:\n            sys.exit('REFUSED: ' + x['to'])\n"
     "    first = [x for x in head if not (x.endswith('| sha256sum -c --quiet') and 'tools/' + prog in extra)] + ['test -f ' + x for x in c.get('must_exist', [])]\n\n    # start of the checks\n    files = dict(extra)\n    files.update({"),
    ("(out / ('tools/chain_checks_%s.sh' % tag)).read_bytes()}\n    for f in ('ORDER.txt', 'PAIRS.txt'):", "(out / ('tools/chain_checks_%s.sh' % tag)).read_bytes()})\n    for f in ('ORDER.txt', 'PAIRS.txt'):"),
    ("    s = head + ['test ! -e %s/%s' % (O, k) for k in new_checks]", "    s = first + ['test ! -e %s/%s' % (O, k) for k in new_checks]"),
    ("    # start of the production, from the release document\n    doc = ",
     "    # start of the production, from the release document\n    if not c['release_doc']:\n        print('NO_PRODUCTION_START no release document in the configuration')\n        return sums(out)\n    doc = "),
    ("    sums = ''.join(", "    sums(out)\n\n\ndef sums(out):\n    text = ''.join("),
    ("    put(out / 'SUMS.txt', sums)\n    print(sums, end='')\n", "    put(out / 'SUMS.txt', text)\n    print(text, end='')\n")):
    assert s.count(a) == 1, (s.count(a), a[:70])
    s = s.replace(a, b)
with open(HERE / 'make_set_r2.py', 'xb') as f:
    f.write(s.encode('utf-8'))
print(hashlib.sha256(s.encode('utf-8')).hexdigest())

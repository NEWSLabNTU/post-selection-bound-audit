"""First look, last answer: checks that could not fail are made strict. Rehearsal only, the programs of the read stay as they are.
Usage: edit21.py <folder with code/ and rehearsal/>"""
import os, sys
from pathlib import Path
R = Path(sys.argv[1])


def change(name, *pairs):
    p = R / name
    t = p.read_text('utf-8')
    for a, b in pairs:
        assert t.count(a) == 1, (name, t.count(a), a)
        t = t.replace(a, b)
    q = p.with_suffix('.new')
    q.write_text(t, 'utf-8', newline='\n')
    os.replace(q, p)


(R / 'rehearsal/programs41.py').write_text('''"""Which programs a stored output comes from: one digest over code/ and rehearsal/, then the digest of each program written for the parent.
Usage: programs41.py"""
import hashlib
import json
from pathlib import Path

Q = Path(__file__).resolve().parent.parent


def text():
    all_ = {p.relative_to(Q).as_posix(): hashlib.sha256(p.read_bytes()).hexdigest() for x in ('code', 'rehearsal') for p in (Q / x).rglob('*.py')}
    one = hashlib.sha256(json.dumps(all_, sort_keys=True).encode()).hexdigest()
    return 'programs %s  %d files' % (one, len(all_)) + ''.join('\\n  %s  %s' % (all_[k], k) for k in sorted(all_) if k.endswith('41.py'))


if __name__ == '__main__':
    print(text())
''', 'utf-8', newline='\n')
change('rehearsal/direct41.py', ("    data, run, out = sys.argv[1:4]\n", "    data, run, out = sys.argv[1:4]\n    import programs41\n    print(programs41.text(), flush=True)\n"))
change('rehearsal/hooks41.py',
       ("            with self.note.open('a') as f:\n                f.write(str(path) + '\\n')\n",
        "            seed, = [s for s, v in self.doc['labels']['seeds'].items() if str(path) in [e['path'] for e in v.values()]]\n"
        "            recorded = (Path(self.doc['root']) / 'admin' / ('ACCESS_%s.jsonl' % seed)).exists()\n"
        "            with self.note.open('a') as f:\n                f.write('%s %s\\n' % (path, 'recorded' if recorded else 'NOT RECORDED'))\n"),
       ("            from store41 import need\n            need(False, 'digest')\n        data = self.inner.get(path, pin)\n",
        "            import ledger41                              # one byte changed, given to the reader of the real files\n"
        "            data = bytearray(self.inner.get(path, pin))\n            data[len(data) // 2] ^= 1\n"
        "            copy = self.note.with_name('damaged_%d_%s' % (len(self.seen), Path(path).name))\n            copy.write_bytes(data)\n"
        "            return ledger41.Files().get(copy, pin)\n"
        "        data = self.inner.get(path, pin)\n"),
       ("                    raise MemoryError('made-up')\n", "                    raise MemoryError('made-up, in window %s' % ids[10])     # a name that must not reach any administrative file\n"))
change('rehearsal/run41.py',
       ("import issue41\n", "import issue41\nimport programs41\n"),
       ("import os\nimport socket\n", "import os\nimport re\nimport socket\n"),
       ("LOG = []\n", "LOG, HEARD = [], []                                      # HEARD: all that the entry itself said\n"),
       ("    out, err = p.communicate()\n    return p.returncode, [json.loads(x) for x in out.decode().splitlines()], err.decode()\n\n",
        "    out, err = p.communicate()\n    HEARD.extend((out, err))\n    return p.returncode, [json.loads(x) for x in out.decode().splitlines()], err.decode()\n\n\n"
        "def fractions(x, at):\n    \"\"\"Where a number that is not a whole one stands; in a text, one with three digits or more behind the point.\"\"\"\n"
        "    if isinstance(x, dict):\n        return {a for k, v in x.items() for a in fractions(v, k)}\n"
        "    if isinstance(x, list):\n        return {a for v in x for a in fractions(v, at)}\n"
        "    return {at} if isinstance(x, float) or isinstance(x, str) and re.search(r'\\d\\.\\d{3}', x) else set()\n\n"),
       ("    out, err = p.communicate()\n    return p.returncode, [json.loads(x) for x in out.decode().splitlines()], err.decode(), seen\n",
        "    out, err = p.communicate()\n    HEARD.extend((out, err))\n    return p.returncode, [json.loads(x) for x in out.decode().splitlines()], err.decode(), seen\n"),
       ("changes nothing' % seed, p.poll(), None)",
        "changes nothing' % seed,\n                          (p.poll(), sum(b'order taken' in q.read_bytes() for q in (root / 'admin').glob(seed + '_*.out'))), (None, 0))"),
       ("    print('==', name, flush=True)\n    made =", "    print('==', name, flush=True)\n    HEARD.clear()\n    made ="),
       ("    check('every label file opened at most once, and only behind an access record', (len(labels), len(set(labels)), sorted(ran)),\n",
        "    check('every label file opened at most once, and only when its access record was there', (len(labels), len({x for x in labels if x.endswith(' recorded')}), sorted(ran)),\n"),
       ("for p in (root / 'admin').glob(x))\n    ids =", "for p in (root / 'admin').glob(x)) + b''.join(HEARD)\n    ids ="),
       ("    if name in ('lasting', 'judged'):\n        check('what the last",
        "    if name in ('person', 'no_C'):\n        check('the damaged shard was refused by its digest', b'\"file_digest\"' in texts, True)\n"
        "    found = set()\n    for p in (root / 'admin').iterdir():\n"
        "        if p.suffix in ('.out', '.json', '.jsonl') and p.name != 'RELEASE.json':\n"
        "            found |= {(p.name.split('_')[0], k) for x in p.read_text('utf-8').splitlines() for k in fractions(json.loads(x), 'text')}\n"
        "    check('numbers that are not whole stand nowhere but here', found - {('EXIT', 'seconds'), ('PRELABEL', 'cuts')}, set())\n"
        "    if name in ('lasting', 'judged'):\n        check('what the last"),
       ("    base.mkdir(parents=True, exist_ok=True)\n    for name", "    base.mkdir(parents=True, exist_ok=True)\n    print(programs41.text(), flush=True)\n    for name"))
print('ok')

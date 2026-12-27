"""Second look, answer one: the state is written anew each time and whole; a seed whose process died can still be let through by a person;
'accept' needs F_product stored and, behind the acceptance, a verdict; a refusal says whether the labels were opened before.
Usage: edit18.py <folder with code/ and rehearsal/>"""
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


change('code/common41.py',
       ("def peak_mb():\n",
        "def whole(path, data):\n"
        '    """put(), but the name appears only when every byte is on the disk: a process that dies leaves no part under it."""\n'
        "    k = 1\n"
        "    while os.path.lexists(new := path.with_name('%s.new_%d' % (path.name, k))):\n"
        "        k += 1\n"
        "    if os.path.lexists(path):\n"
        "        raise FileExistsError(path.name)\n"
        "    pin = put(new, data)\n"
        "    os.rename(new, path)\n"
        "    sync(path.parent)\n"
        "    return pin\n\n\n"
        "def peak_mb():\n"),
       ("from store41 import POSIX, Refused, need, put, sha, wire\n", "from store41 import POSIX, Refused, need, put, sha, sync, wire\n"))
change('code/prelabel41.py', ("    put(r.path('PRELABEL', seed), wire(out))", "    c.whole(r.path('PRELABEL', seed), wire(out))"))
change('code/joint41.py', ("    put(r.path('JOINT', 'step', k), wire(", "    c.whole(r.path('JOINT', 'step', k), wire("))
change('code/parent41.py', ("    need(not begun or r.path('STATE', int(name)).exists(), 'attempt_consumed')",
                            "    need(not begun or any(r.admin.glob('STATE_%s_*.json' % name)), 'attempt_consumed')"))
change('code/seed41.py',
       ("  accept  a person has judged. Where a record stays open for good: the acceptance runs and names it. Where the acceptance refused:\n"
        "          the seed is handed over as it is, marked as judged; not offered where the acceptance gave no verdict\n",
        "  accept  a person has judged. Where a record stays open for good: the acceptance runs and names it; not offered while F_product is\n"
        "          open, for without it there is no joint step. Where the acceptance refused: the seed is handed over as it is, marked as\n"
        "          judged; not offered where the acceptance gave no verdict\n"),
       ("STATE_<seed>.json is written when all records are sealed, HANDED_<seed>.json last. If the process dies between the two, 'close' makes\n"
        "the hand-over from the sealed records and the state: no label, no ledger and no reader is touched.\n",
        "STATE_<seed>_<k>.json is written before a person is asked about open records and before every acceptance, HANDED_<seed>.json last. If\n"
        "the process dies between the two, 'close' makes the hand-over from the sealed records and the last state: no label, no ledger and no\n"
        "reader is touched. Where the acceptance refuses there, a person's 'accept' is orders/ORDER_<seed>_close.json, hold = the digest of that\n"
        "state. A seed that a person ended after its records were asked about can be closed the same way.\n"),
       ("Exit 0 done, 10 refused with nothing spent (with 'close': refused, nothing changed), 20 ended by an order.",
        "Exit 0 done, 10 refused with nothing spent by this start, 20 ended by an order."),
       ("    return p.returncode\n\n\nclass Seed:",
        "    said = p.stdout.decode('utf-8', 'replace').split('\\n')[-2:-1]                  # killed or broken off: no verdict, whatever the code\n"
        "    return p.returncode if p.returncode in (0, 1, 3) and said and said[0].startswith(('F ACCEPTED, C ', 'F REFUSED, C ')) else -1\n\n\nclass Seed:"),
       ("time.time(), 0, []\n        r, doc = self.r, rel.doc", "time.time(), 0, []\n        self.notes = 0\n        r, doc = self.r, rel.doc"),
       ("        return dict(release=self.r.rel.sha, seed=self.seed, handed=staged.handed(out), folders=[str(f) for f in self.folders], unannotated=self.truth.unannotated)\n",
        "        return dict(release=self.r.rel.sha, seed=self.seed, handed=staged.handed(out), folders=[str(f) for f in self.folders], unannotated=self.truth.unannotated,\n"
        "                    open=staged.unfinished(out))\n\n"
        "    def note(self, out):\n"
        "        self.notes += 1\n"
        "        try:\n"
        "            c.whole(self.r.path('STATE', self.seed, self.notes), wire(self.state(out)))\n"
        "        except OSError:                                  # no room: the process still has it all\n"
        "            pass\n"),
       ("                    x = self.wait('records_open', ('finish', 'accept', 'end'), open=",
        "                    self.note(out)\n"
        "                    x = self.wait('records_open', ('finish', 'accept', 'end') if staged.kept(out.receipts, 'F_product') else ('finish', 'end'), open="),
       ("            try:\n                put(self.r.path('STATE', self.seed), wire(self.state(out)))\n"
        "            except OSError:                              # there already, or no room: the process still has it all\n                pass\n",
        "            self.note(out)\n"),
       ("                put(self.r.path('HANDED', self.seed), wire(done))\n", "                c.whole(self.r.path('HANDED', self.seed), wire(done))\n"),
       ('    """The process of the read died after its last record. Nothing is computed; an acceptance that refuses is left to a person."""\n    r = c.Run(rel)\n'
        "    x = read_json(r.path('STATE', seed))\n",
        '    """The process of the read is gone and its records are there. Nothing is computed; an acceptance that refuses is left to a person."""\n    r = c.Run(rel)\n'
        "    states = sorted(r.admin.glob('STATE_%d_*.json' % seed), key=lambda p: int(p.stem.split('_')[2]))\n"
        "    need(states, 'nothing_to_close')\n"
        "    x = read_json(states[-1])\n"),
       ("    rc = acceptance(r, seed, x['folders'])\n    need(rc in (0, 3), 'acceptance_refused')\n"
        "    put(r.path('HANDED', seed), wire(dict(x, acceptance=rc, judged='none', closed='from the sealed records, after the process of the read had died')))\n",
        "    rc, judged = acceptance(r, seed, x['folders']), 'none'\n"
        "    if rc not in (0, 3) or x['open']:\n"
        "        hold, order = sha(wire(x)), r.orders / ('ORDER_%d_close.json' % seed)\n"
        "        need(rc != -1 and staged.kept(x['handed']['receipts'], 'F_product'), 'acceptance_refused')\n"
        "        try:\n"
        "            o = json.loads(order.read_bytes())\n"
        "            right = o['seed'] == seed and o['hold'] == hold and o['action'] == 'accept' and o['by']\n"
        "        except (OSError, ValueError, KeyError, TypeError):\n"
        "            right = False\n"
        "        if not right:\n"
        "            c.say(step='seed', seed=seed, state='a person may let it through', rc=rc, open=x['open'], hold=hold, order=order.name)\n"
        "        need(right, 'acceptance_refused')\n"
        "        judged = sha(wire(o))\n"
        "    c.whole(r.path('HANDED', seed), wire(dict(x, acceptance=rc, judged=judged, closed='from the sealed records, after the process of the read had died')))\n"),
       ("    seed, s = int(sys.argv[3]), None\n", "    seed, s, before = int(sys.argv[3]), None, False\n"),
       ("        alive = c.lock(c.Run(rel).admin", "        before = c.Run(rel).path('ACCESS', seed).exists()\n        alive = c.lock(c.Run(rel).admin"),
       ("state='refused, nothing spent', **c.fault(e))", "state='refused; an earlier start opened the labels of this seed' if before else 'refused, nothing spent', **c.fault(e))"))
change('rehearsal/hooks41.py',
       ("b'made-up refusal\\n'", "b'F REFUSED, C accepted\\n'"),
       ("                put, left = main.put, [n]\n", "                import common41\n                put, left = common41.put, [n]\n"),
       ("                main.put = held\n", "                common41.put = held\n"))
change('rehearsal/run41.py',
       ("    'numbers': ('ppp',", "    # as 'lasting', and the process dies behind the first 'accept': the order for the closing lets the seed through\n"
        "    'judged': ('ppp', {'seed_20261006': ['lasting', 'die']}, {'20261006': ['accept']}, 9, [1, 0, 0], [1, 0, 0], [3, 1, 1], (1,)),\n"
        "    'numbers': ('ppp',"),
       ("    print('       %.0f s' % (time.time() - t), '| parent said',",
        "    if name == 'judged':\n"
        "        a = root / 'admin'\n"
        "        check('the process of 06 is gone, its records are there', (code, (a / 'HANDED_20261006.json').exists(), len(list(a.glob('STATE_20261006_*.json')))), (rc, False, 2))\n"
        "        for hold in ('0' * 64, H(sorted(a.glob('STATE_20261006_*.json'))[-1].read_bytes())):\n"
        "            code, said, err = call(release, sha, 'all')\n"
        "            last = [json.loads(x) for x in sorted(a.glob('20261006_*.out'))[-1].read_text().splitlines()]\n"
        "            check('without the right order the closing is refused and says what it needs', (code, [x['state'] for x in last], (a / 'HANDED_20261006.json').exists()),\n"
        "                  (10, ['a person may let it through', 'refused; an earlier start opened the labels of this seed'], False))\n"
        "            (root / 'orders/ORDER_20261006_close.json').write_bytes(wire(dict(seed=20261006, hold=hold, action='accept', by='rehearsal')))\n"
        "        code, said, err = call(release, sha, 'all')\n"
        "        rc, x = 1, J(a / 'HANDED_20261006.json')\n"
        "        check('closed by the order of a person', (x['closed'][:15], x['judged'] != 'none', x['open']), ('from the sealed', True, ['F_endpoint']))\n"
        "    print('       %.0f s' % (time.time() - t), '| parent said',"))
t = (R / 'rehearsal/run41.py').read_text('utf-8')
assert t.count("if name == 'lasting':") == 1
change('rehearsal/run41.py', ("if name == 'lasting':", "if name in ('lasting', 'judged'):"))
change('code/joint41.py', ("import Aggregate, fresh, need, put, read_json, wire", "import Aggregate, fresh, need, read_json, wire"))
for name in ('prelabel41',):
    t = (R / ('code/%s.py' % name)).read_text('utf-8')
    line, = [x for x in t.split('\n') if x.startswith('from store41 import')]
    change('code/%s.py' % name, (line, line.replace(' put,', '').replace(', put', '')))
print('ok')

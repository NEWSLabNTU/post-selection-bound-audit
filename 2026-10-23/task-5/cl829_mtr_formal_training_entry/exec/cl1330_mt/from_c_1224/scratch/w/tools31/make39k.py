"""What the second reviewer of version 38 found: the repeated joint step hid a fault that comes back; losses of C were not named;
C not there and a wrong byte had one word; a second pass was known by its S0 only."""
import sys
sys.path.insert(0, str(__import__('pathlib').Path(__file__).parent))
import make39h as H
M = H.M
# ---- staged_r9: a second pass is known by every loss of every input
s = 'staged_r9.py'
M.sub(s, '''is missing under new names and computes a failed analysis again; if the parent also hands over the decoded inputs of F
and C opened once more, which hold no label, the collection is repeated too. Each window of a second pass must give the
three S0 numbers of the first one bit for bit, so another seed's or arm's ledger is refused; and the draws must be the
registered ones.''', '''is missing under new names and computes a failed analysis again; if the parent also hands over the decoded inputs of F
and C opened once more, which hold no label, the collection is repeated too. Each window of a second pass must give the
three losses of every input of the first one bit for bit (a digest per window stays in memory), so another ledger is
refused, also one that differs in a single input; and the draws must be the registered ones.''')
M.sub(s, "        self.n=self.actions=self.orders=0\n", "        self.n=self.actions=self.orders=0\n        self.seen=[]                                                       # one digest per window, in memory only\n")
M.sub(s, "        l=np.column_stack((b.J,b.weighted,b.minimum))\n", "        l=np.column_stack((b.J,b.weighted,b.minimum))\n        self.seen.append(sha256(l.tobytes()).digest())\n")
M.sub(s, '''    """Decoded inputs once more, in the registered order, with the truth that stayed in memory. first: ADE, weighted ADE
    and minADE of S0 as the first pass took them. Bit for bit the same, or this is not the ledger that was read."""
''', '''    """Decoded inputs once more, in the registered order, with the truth that stayed in memory. first: per window the digest
    of ADE, weighted ADE and minADE of every input in the first pass. The same, or this is not the ledger that was read."""
''')
M.sub(s, "        need(np.array_equal((b.J[0],b.weighted[0],b.minimum[0]),first[i]))\n", "        need(sha256(np.column_stack((b.J,b.weighted,b.minimum)).tobytes()).digest()==first[i])\n")
M.sub(s, "        repeat(h,again,out.F_native,lambda", "        repeat(h,again,h.seen['F'],lambda")
M.sub(s, "        repeat(h,certificate,out.C.native,lambda", "        repeat(h,certificate,h.seen['C'],lambda")
M.sub(s, "speeds=speeds,rows=rows,beside_F=None)\n", "speeds=speeds,rows=rows,beside_F=None,seen=dict(F=jf.seen))\n")
M.sub(s, "        jc=Journal(private,seed,'C',binding.C,binding.O_CERT,binding.index,receipts['F'])\n", "        jc=Journal(private,seed,'C',binding.C,binding.O_CERT,binding.index,receipts['F'])\n        held.seen['C']=jc.seen\n")
# ---- check_extra39
s = 'check_extra39.py'
M.sub(s, '''F journals only the window names are read. Then it says what a member itself reports as failed or as held back.
''', '''F journals only the window names are read. A fault that comes back when the step is repeated would be missing from both, so
what is due is asked for on its own: the exit status, main table and supplement as soon as one seed passed, the four members
beside them, and for every passing seed whose C journal is sealed its C status and its table of C against F. Then it says what
a member itself reports as failed or as held back.
''')
M.sub(s, '''Exit 0 complete; 1 something absent or wrong, each named; 2 complete, but some values are held back by the small-cell rule,
fewer than two seeds passed, or a band is not defined."""''', '''Exit 0 complete; 1 something absent or wrong, each named; 2 complete, but some values are held back by the small-cell rule,
fewer than two seeds passed, or a band is not defined; 3 every member is right and complete for F, but a passing seed has no C
(not offered, or its stream failed), named among the HELD lines. C is not offered again, so this stays."""''')
M.sub(s, "def reported(kind, d, passers):\n", '''def due(e, passers):
    """What must be there whatever the repeated step gives."""
    bad = [] if e['status'] == (0 if passers else mtr_parent29.EXIT_ARCHIVE_ONLY) else ['exit status %s: %s' % (e['status'], e['note'])]
    bad += ['%s: not bound' % N[k] for k in ('primary', 'supplement') if passers and not e[k]]
    return bad + ['%s: %s' % (N[k], e[k + '_note']) for k in ('statistics', 'projection', 'profile', 'endpoint') if e[k + '_note'] != 'recorded']


def due_of_C(folder, seeds, passers):
    """From the states the parent stored: (what is missing, passing seed without a C journal -> why)."""
    f = folder / N['certificate']
    states = json.loads(f.read_bytes())['seeds'] if f.exists() else {}
    tables = json.loads((folder / N['statistics']).read_bytes())['beside_the_tables'].get('certificate_pairs') or {}
    bad, away = [], {}
    for state, _ in seeds:
        s = str(state['seed'])
        if state['seed'] not in passers:
            continue
        if 'C' not in state['receipts']:
            away[s] = 'its stream failed, ' + state['failure'] if state['failure'] else 'not offered'
            continue
        x = states.get(s) or {}
        if x.get('state') != 'received':
            bad.append('C of %s: its journal is sealed, but it was not received: %s' % (s, x.get('error') or x.get('state') or 'not offered to the writer'))
        elif s not in tables:
            bad.append('C against F of %s: no table' % s)
    if len(passers) >= 2 and not away and not bad and 'joint' not in tables:
        bad.append('C against F of the passing seeds together: %s' % tables.get('joint_failure', 'no table'))
    return bad, away


def reported(kind, d, passers, away):
''')
M.sub(s, '''                if arm == 'C' and int(s) not in passers:
                    continue
''', '''                if arm == 'C' and (int(s) not in passers or s in away):
                    continue
''')
M.sub(s, "    want = json.loads(files[N['exit']])\n", '''    want = json.loads(files[N['exit']])
    try:
        bad += due(e, want['passers'])
        lost, away = due_of_C(folder, seeds, want['passers'])
        bad += lost
        held += ['C of %s is not there: %s' % kv for kv in away.items()]
    except Exception as x:
        away = {}
        bad.append('what is due cannot be judged: ' + type(x).__name__)
''')
M.sub(s, "reported(key, json.loads(have), want['passers'])", "reported(key, json.loads(have), want['passers'], away)")
M.sub(s, "    return 1 if bad else 2 if held else 0, bad, held\n", "    return 1 if bad else 3 if away else 2 if held else 0, bad, held\n")
M.sub(s, "[{0: 'COMPLETE', 1: 'REFUSED', 2: 'COMPLETE, some values held back'}[code]]", "[{0: 'COMPLETE', 1: 'REFUSED', 2: 'COMPLETE, some values held back', 3: 'COMPLETE for F, C not there for a passing seed'}[code]]")
# ---- tests
s = 'run_seed39.py'
M.sub(s, "import projection39\n", "import numpy as np\nimport projection39\n")
M.sub(s, "    refused = []\n    if again:", '''    def moved():
        """The same F ledger with one deletion of one window half a metre away; S0 untouched."""
        done = False
        for m, raw in F2():
            if not done and len(raw['traj']) > 1:
                done, t = True, np.array(raw['traj'])
                t[1] += .5
                raw = dict(raw, traj=t, kept_traj=t[np.arange(len(t))[:, None], raw['kept_ids']])
            yield m, raw
    def same_S0():
        """The C ledger, but its S0 bit for bit that of F."""
        for m, raw in F2():
            c = {k: np.array(v) for k, v in d.certificate(seed, m.superset_index, raw).items()}
            for k in ('traj', 'probs', 'kept_traj', 'top1'):
                c[k][0] = raw[k][0]
            yield m, c
    refused = []
    if again:''')
M.sub(s, "                          ('C instead of F', C2)):\n", "                          ('C instead of F', C2), ('one deletion moved', moved), ('C with the S0 of F', same_S0)):\n")
s = 'run_refuse39.py'
M.sub(s, "'F of another seed', 'C instead of F', 'other draws')", "'F of another seed', 'C instead of F', 'one deletion moved', 'C with the S0 of F', 'other draws')")
M.sub(s, "def write(name, r, p, refuse=(), interrupt=(), fail=()):\n", "def write(name, r, p, refuse=(), interrupt=(), fail=(), offered=d.SEEDS):\n")
M.sub(s, "                         offered=d.SEEDS, paired=p)[0]\n", "                         offered=offered, paired=p)[0]\n")
M.sub(s, '''d.check('1 the C stream breaks: F side and the three F analyses same bytes, item 12b of C alone named with its reason',
''', '''d.check('1 the C stream breaks: F side and the three F analyses same bytes; joint acceptance: right for F, C of this seed named as not there',
''')
M.sub(s, "         x['handed']['failure'], code, absent), ([True] * 6, 'ValueError', 1, [Z + ': C_failed_ValueError']))\n",
 "         x['handed']['failure'], code, absent, held[0]), ([True] * 6, 'ValueError', 3, [], 'C of 20261006 is not there: its stream failed, ValueError'))\n")
M.sub(s, '''    d.check('3c %s: the joint members are accepted' % name, (rc, code, absent), (0, 1, ['item 12b, arm C, 20261006: C_not_run']) if name == 'no C' else (0, 2, []))
''', '''    d.check('3c %s: the joint members are accepted' % name, (rc, code, absent), (0, 3 if name == 'no C' else 2, []))
    if name == 'no C':
        d.check('3c no C: named as not there', held[0], 'C of 20261006 is not there: not offered')
''')
M.sub(s, "fault, endpoint39.together = endpoint39.together, lambda *a: 1 / 0\n", '''d.check('2 one changed byte in C_product: joint acceptance refuses, C named', [x for x in accepted(root, good)[1] if x.startswith('C of')],
        ['C of 20261006: its journal is sealed, but it was not received: C_product not restored, ValueError'])
rc, root, e = write('2 offered forgotten', r, p, offered=())
d.check('2 the parent forgets to name C to the writer: tables kept, acceptance refuses and names the three seeds', (rc, four(root[:0] or root)[:2] if False else
        [d.H((root / N[k]).read_bytes()) for k in ('primary', 'supplement')] == main[:2], [x[:13] for x in accepted(root, good)[1] if x.startswith('C of')]),
        (0, True, ['C of 20261006', 'C of 20261007', 'C of 20261008']))
# 2b. a fault that comes back when the joint step is repeated is missing from both; what is due is asked for all the same
for module, name, want in ((mtr_parent29, 'main_table', 'exit status 6'), (paper29, 'mtr_f', 'exit status 5'), (sink.fields31, 'record', N['statistics'] + ': record raised'),
                           (sink, 'certificate_state', 'C of 20261006: its journal is sealed'), (staged, 'compare', 'C of 20261006: its journal is sealed')):
    right = getattr(module, name)
    setattr(module, name, lambda *a, **k: 1 / 0)
    q, t, _ = joint(good)
    rc, root, e = write('2b ' + name, q, t)
    code, absent, held = check_extra39.verdict(root, [(J(f / 'receipts.json')['handed'], [f]) for f in good])
    setattr(module, name, right)
    d.check('2b %s fails in the joint step and in its repeat alike: refused, named' % name, (code, any(x.startswith(want) for x in absent)), (1, True))
    print('       named:', absent)
fault, endpoint39.together = endpoint39.together, lambda *a: 1 / 0
''')
M.T[s] = M.T[s].replace("(rc, four(root[:0] or root)[:2] if False else\n        [d.H(", "(rc,\n        [d.H(")
s = 'drive39.py'
M.sub(s, "for k in ('streams', 'oncefail')}", "for k in ('streams', 'nowrite', 'refused', 'refused_nowrite', 'Cbroken', 'nocert', 'late', 'oncefail')}")
s = 'run_missing39.py'
M.sub(s, "<folder with the seed folders> <absent|changed>", "<folder with the seed folders> <absent|changed> <folder of the original programs' own route>")
M.sub(s, "ref = runs / 'refA/aggregate'\n", "ref = Path(sys.argv[4]) / 'aggregate'\n")
s = 'drive39.py'
for how in ('absent', 'changed'):
    M.sub(s, "*D('missing_%s', '.'), '%s']" % (how, how), "*D('missing_%s', '.'), '%s', str(before / 'refA')]" % (how, how))
if __name__ == '__main__':
    for name, x in M.T.items():
        (M.F / name).write_text(x, 'utf-8', newline='\n')
    print('written', len(M.T))

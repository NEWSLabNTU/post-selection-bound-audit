"""look41.py and its test after the fourth review (N\\review_tk\\r4_reading): which folders a word 'accept' hands over is printed; three sentences on records beside the main result say
no more than what is known. The program of the read is not touched. Every old text must be there exactly once."""
from pathlib import Path
W = Path(__file__).resolve().parents[1] / 'watch'


def edit(name, pairs):
    p = W / name
    t = p.read_text('utf-8')
    for old, new in pairs:
        assert t.count(old) == 1, (name, t.count(old), old[:90])
        t = t.replace(old, new)
    p.write_text(t, 'utf-8', newline='\n')


edit('look41.py', [
    ("or that F_gain or F_pick came out otherwise, was damaged or has no log line, is printed for each seed;",
     "or that F_gain or F_pick came out otherwise, has no log line or was damaged (as far as the acceptance or a closing saw it), is printed for each seed;"),
    ("it is no event and does not keep the next seed from starting, but it is told to the owner. Only names",
     "it is no event and does not keep the next seed from starting, but it is told to the owner; a F_decision that was sealed and is gone makes a closing wait for his word. Only names"),
    ("""            lines += ['seed %s: %s%s   <- TELL THE OWNER, no reason to stop' % (s, y, ', but it was sealed: look for it in the folder of an earlier stage' if x.endswith('absent') and any(re.fullmatch(y.split()[0] + r'(_\\d+)?', w) for w in sealed) else '')
                      for x, y in BESIDE.items() if any(w.startswith(x) for w in said)]
""", """            for x, y in BESIDE.items():
                if any(w.startswith(x) for w in said):
                    once = x.endswith('absent') and any(re.fullmatch(y.split()[0] + r'(_\\d+)?', w) for w in sealed)
                    asks = once and y.startswith('F_decision') and not (a / ('HANDED_%s.json' % s)).exists()
                    lines.append('seed %s: %s%s   <- TELL THE OWNER, %s' % (s, y, ', but it was sealed once: look for it in the other folders of this seed, on the spare disk too' if once else '',
                                                                           'a closing would wait for his word' if asks else 'no reason to stop'))
"""),
    ("""            lines += ['seed %s: %s %s   <- TELL THE OWNER, no reason to stop' % (s, y, w) for k, w in (('differs', 'came out otherwise in the stage given again'), ('changed', 'was damaged or is gone since it was sealed'),
                      ('unlogged', 'has no line in the log of the sealed records')) for y in h.get(k, []) if re.fullmatch(r'F_(gain|pick)(_\\d+)?', y)]
""", """            spoiled = {re.sub(r'_\\d+$', '', y) for y in h.get('changed', [])}        # what the files say now may then not be what they said when they were sealed
            lines += ['seed %s: %s %s   <- TELL THE OWNER, no reason to stop' % (s, y, 'is not the same in two stages, as the files are now' if k == 'differs' and re.sub(r'_\\d+$', '', y) in spoiled else w)
                      for k, w in (('differs', 'came out otherwise in the stage given again'), ('changed', 'was damaged or is gone since it was sealed'), ('unlogged', 'has no line in the log of the sealed records'))
                      for y in h.get(k, []) if re.fullmatch(r'F_(gain|pick)(_\\d+)?', y)]
"""),
    ("""for k in ('differs', 'counts', 'windows', 'unrecorded') if h.get(k)]
""", """for k in ('differs', 'counts', 'windows', 'unrecorded') if h.get(k)]
            lines += ['  accept hands over what lies in: %s' % ', '.join(Path(f).name for f in h['folders'])] * ('accept' in h['allowed'])       # with more than two stages 'given again' alone does not say which
"""),
])
gone = "but it was sealed once: look for it in the other folders of this seed, on the spare disk too"
edit('test_watch41.py', [
    ("""x, text = all_of(r, set())
check('the other forms: only the name""", """x, text = all_of(r, set())
handed = r / 'admin/HANDED_20261006.json'
handed.rename(OUT / 'handed_of_beside.json')
check('F_decision sealed and gone, the seed not handed over: not called no reason to stop', [w.split('   <- ')[1] for w in all_of(r, set())[1].splitlines() if '20261006: F_decision is absent' in w], ['TELL THE OWNER, a closing would wait for his word'])
(OUT / 'handed_of_beside.json').rename(handed)
check('the other forms: only the name"""),
    ("'seed 20261006: F_decision is absent, but it was sealed: look for it in the folder of an earlier stage'", "'seed 20261006: F_decision is absent, %s'" % gone),
    ("'seed 20261007: F_gain is absent, but it was sealed: look for it in the folder of an earlier stage'])", """'seed 20261007: F_gain is absent, %s'])
r = cut('beside_again', 'beside_again_spoiled')
p = r / 'admin/HANDED_20261006.json'
p.write_bytes(json.dumps(dict(json.loads(p.read_bytes()), changed=['F_gain_2'])).encode())
check('the same record damaged as well: that it differs is said of the files as they are now', [w for w in told(all_of(r, set())[1]) if '20261006' in w],
      ['seed 20261006: F_gain is not the same in two stages, as the files are now', 'seed 20261006: F_gain_2 was damaged or is gone since it was sealed'])
r = cut('C_again', 'three_stages', later + over + ('STATE_20261006_02', 'STATE_20261006_03', 'ORDER_20261006_01'))
p = r / 'admin/HOLD_20261006_01.json'
h = json.loads(p.read_bytes())
for what, more, want in (('C broke off in the second stage, the third said another F', dict(state='F_differs', allowed=['accept', 'end'], counts='the F given again, without C', folders=['/x/stage_02', '/x/finish_01_of_02']),
                          ['  accept hands over what lies in: stage_02, finish_01_of_02']), ('accept is not offered', dict(state='stage_failed', allowed=['stage', 'end']), [])):
    p.write_bytes(json.dumps(dict(h, **more)).encode())
    check('which folders accept hands over: ' + what, [w for w in all_of(r, None)[1].splitlines() if 'accept hands over' in w], want)""" % gone),
])

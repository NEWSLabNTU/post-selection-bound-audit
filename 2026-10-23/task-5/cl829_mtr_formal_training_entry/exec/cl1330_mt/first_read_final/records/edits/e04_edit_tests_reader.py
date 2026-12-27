"""The rehearsal for a C that broke off: faults in hooks41.py, scenarios in run41.py. Usage: edit_tests.py <folder rehearsal/, a copy>"""
import sys
from pathlib import Path

HOOKS = [
    ("""  receipt:<n>          the first n writes of HANDED raise
""", """  receipt:<n>          the first n writes of HANDED raise
  moved_truth          the stage given again finds one coordinate of one window in memory moved by a millionth of a millimetre
  moved_table          the stage given again forms one gain of one window in F_statistics off by the same, all else as before
  forget               the stage given again finds no truth in memory
  C_breaks:<n>         the first n passes of C break off at the tenth window
"""),
    ("""            elif name == 'receipt':
""", """            elif name == 'C_breaks':
                import ledger41
                right, passes = ledger41.Source.certificate, []

                def certificate(self, *a, right=right, passes=passes, n=n, **k):
                    passes.append(1)
                    for i, x in enumerate(right(self, *a, **k)):
                        if i == 10 and len(passes) <= n:
                            raise OSError('made-up')
                        yield x
                ledger41.Source.certificate = certificate
            elif name in ('moved_truth', 'forget'):
                take, taken = main.Truth.take, []

                def second(self, take=take, taken=taken, name=name):
                    taken.append(1)
                    if len(taken) == 2 and name == 'forget':
                        self.y = self.scanned = None
                    elif len(taken) == 2:
                        self.y[3] = self.y[3].copy()
                        self.y[3][7, 0] += 1e-9
                    return take(self)
                main.Truth.take = second
            elif name == 'moved_table':
                right, made = staged_r10.statistics_record, []

                def off(out, z, right=right, made=made):
                    made.append(1)
                    head, arrays = right(out, z)
                    if len(made) == 2:
                        arrays['N3|F0'] = arrays['N3|F0'].copy()
                        arrays['N3|F0'][5] += 1e-9
                    return head, arrays
                staged_r10.statistics_record = off
            elif name == 'receipt':
"""),
]
RUN = [
    ("""    'no_C': ('prp', {'seed_20261006': ['C_shard']}, {}, 0, [3, 0, 0], [0, 0, 0], [1, 1, 1], (3,)),
""", """    'no_C': ('prp', {'seed_20261006': ['C_shard']}, {'20261006': ['stage', 'accept']}, 0, [3, 0, 0], [2, 0, 0], [1, 1, 1], (3,)),
    # C breaks off once; twice, with records of F written under other names the first time; once, and then a record of C needs finish()
    'C_again': ('ppp', {'seed_20261006': ['C_breaks:1'], 'seed_20261007': ['write:C:2', 'bias_stream', 'write:F_product:1'], 'seed_20261008': ['write:C:1', 'write:C_product:2']},
                {'20261006': ['wrong+stage'], '20261007': ['stage', 'stage'], '20261008': ['stage']}, 0, [0, 0, 0], [1, 2, 1], [1, 1, 2], (0, 2)),
    # the stage given again does not give the same F, or would need the labels once more: it never counts
    'C_moved': ('ppp', {'seed_20261006': ['write:C:1', 'moved_truth'], 'seed_20261007': ['write:C:1', 'moved_table'], 'seed_20261008': ['write:C:1', 'forget']},
                {s: ['stage', 'accept'] for s in SEEDS}, 0, [3, 3, 3], [2, 2, 2], [1, 1, 1], (3,)),
"""),
    ("""            action = script[int(k) - 1] if int(k) <= len(script) else 'end'
""", """            action = script[int(k) - 1] if int(k) <= len(script) else 'end' if 'end' in x['allowed'] else x['allowed'][-1]
            if x['state'] == 'C_failed':
                WAS[h.name] = tree(root / ('records_' + seed))
"""),
    ("""LOG, HEARD = [], []                                      # HEARD: all that the entry itself said
""", """LOG, HEARD = [], []                                      # HEARD: all that the entry itself said
WAS = {}                                                 # the records of a seed when it asked about C
"""),
    ("""           ('stage_failed', None): ['end'] if name == 'spent' else ['stage', 'end'], ('receipt_not_written', None): ['finish']}
""", """           ('stage_failed', None): ['end'] if name == 'spent' else ['stage', 'end'], ('receipt_not_written', None): ['finish'],
           ('C_failed', None): ['stage', 'accept'], ('F_differs', None): ['accept', 'end']}
"""),
    ("""    j = [J(p) for p in sorted((root / 'admin').glob('JOINT_step_*.json'))]
""", """    if name in ('no_C', 'C_again', 'C_moved'):
        now = {h: tree(root / ('records_' + h.split('_')[1])) for h in WAS}
        check('what lay there when C was asked about is there unchanged', [h for h in WAS if {k: now[h].get(k) for k in WAS[h]} != WAS[h]], [])
        check('questions, and why', [[(x['state'], x['fault']['category'], x['differs']) for x in asked if x['seed'] == int(s)] for s in SEEDS], dict(
            no_C=[[('C_failed', 'C', []), ('C_failed', 'C', [])], [], []], C_again=[[('C_failed', 'C', [])], [('C_failed', 'C', [])] * 2, [('C_failed', 'C', [])]],
            C_moved=[[('C_failed', 'C', []), ('F_differs', 'F_differs', ALL[:7])], [('C_failed', 'C', []), ('F_differs', 'F_differs', ['F_statistics'])], [('C_failed', 'C', []), ('C_failed', 'label_source_consumed', [])]])[name])
        check('handed over: folders, open, let through by a person', [([Path(f).name for f in x['folders']], x['open'], x['judged'] != 'none') for x in handed], dict(
            no_C=[(['stage_01'], ['C'], True)] + [(['stage_01'], [], False)] * 2, C_again=[(['stage_02'], [], False), (['stage_03'], [], False), (['stage_02', 'finish_01_of_02'], [], False)],
            C_moved=[(['stage_01'], ['C'], True)] * 3)[name])
    j = [J(p) for p in sorted((root / 'admin').glob('JOINT_step_*.json'))]
"""),
    ("""    HEARD.clear()
""", """    HEARD.clear()
    WAS.clear()
"""),
]
for name, pieces in (('hooks41.py', HOOKS), ('run41.py', RUN)):
    p = Path(sys.argv[1]) / name
    text = p.read_bytes().decode('utf-8')
    for a, b in pieces:
        assert text.count(a) == 1, (name, text.count(a), a)
        text = text.replace(a, b)
    p.write_bytes(text.encode('utf-8'))
print('done')

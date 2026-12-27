"""One more fault, C breaks off in the middle of its stream; applied to edit_tests.py itself and to the copies. Usage: edit_tests2.py <this folder>"""
import sys
from pathlib import Path

M = Path(sys.argv[1])
TEXT = ("""  forget               the stage given again finds no truth in memory
""", """  forget               the stage given again finds no truth in memory
  C_breaks:<n>         the first n passes of C break off at the tenth window
""")
CODE = ("""            elif name in ('moved_truth', 'forget'):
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
""")
RUN = ("""'C_again': ('ppp', {'seed_20261006': ['write:C:1'],""", """'C_again': ('ppp', {'seed_20261006': ['C_breaks:1'],""")
STATE = [("in_again=(['write:C:1', 'bias_stream']", "in_again=(['C_breaks:1', 'bias_stream']"), ("x['open'], x['changed'], x['differs']", "x['open'], x.get('changed', []), x['differs']")]
for name, pieces in (('edit_tests.py', (TEXT, CODE, RUN)), ('q/rehearsal/hooks41.py', (TEXT, CODE)), ('q/rehearsal/run41.py', (RUN,)), ('q/records/state26.py', STATE)):
    p = M / name
    text = p.read_bytes().decode('utf-8')
    for a, b in pieces:
        assert text.count(a) == 1, (name, text.count(a), a)
        text = text.replace(a, b)
    p.write_bytes(text.encode('utf-8'))
print('done')

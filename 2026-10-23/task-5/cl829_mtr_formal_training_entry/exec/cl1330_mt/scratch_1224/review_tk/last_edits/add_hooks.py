"""Adds five made-up faults to MY COPY of hooks41.py. Usage: add_hooks.py <my hooks41.py>"""
import sys
from pathlib import Path
p = Path(sys.argv[1])
assert 'last_edits' in p.as_posix()
t = p.read_text('utf-8')
mark = "            elif name == 'receipt':\n"
assert t.count(mark) == 1
new = '''            elif name in ('lost_gain', 'late_table', 'lost_three'):      # all from the second stage of this process on
                stage, stages = staged_r11.seed_stage, []

                def counted2(*a, stage=stage, stages=stages, **k):
                    stages.append(1)
                    return stage(*a, **k)
                staged_r11.seed_stage = counted2

                def late(right, stages=stages):
                    return lambda *a, **k: right(*a, **k) if len(stages) < 2 else raises(MemoryError)()
                if name == 'lost_gain':
                    staged_r11.kept43.BUILD = dict(staged_r11.kept43.BUILD, F_gain=late(staged_r11.kept43.BUILD['F_gain']))
                elif name == 'lost_three':
                    staged_r11.kept43.BUILD = {k: late(v) for k, v in staged_r11.kept43.BUILD.items()}
                    staged_r11.decision42.record = late(staged_r11.decision42.record)
                else:
                    table, begin2, left2 = staged_r11.statistics_record, store41.Sink.begin_exclusive, [2]

                    def moved2(out, z, table=table, stages=stages):
                        head, arrays = table(out, z)
                        if len(stages) >= 2:
                            arrays['N3|F0'] = arrays['N3|F0'].copy()
                            arrays['N3|F0'][5] += 1e-9
                        return head, arrays

                    def full2(self, seed, arm, begin2=begin2, left2=left2, stages=stages):
                        if arm.startswith('F_statistics') and len(stages) >= 2 and left2[0]:
                            left2[0] -= 1
                            raise OSError(28, 'made-up')
                        return begin2(self, seed, arm)
                    staged_r11.statistics_record, store41.Sink.begin_exclusive = moved2, full2
            elif name == 'die_in_C':
                import ledger41
                rightC, passesC = ledger41.Source.certificate, []

                def dies(self, *a, rightC=rightC, passesC=passesC, n=n, **k):
                    passesC.append(1)
                    for i, x in enumerate(rightC(self, *a, **k)):
                        if i == 10 and len(passesC) == n:
                            os._exit(9)
                        yield x
                ledger41.Source.certificate = dies
'''
p.write_text(t.replace(mark, new + mark), 'utf-8')
print('added')

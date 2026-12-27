from pathlib import Path
F = Path('D:/Codex/2026-10-23/task-5/cl829_mtr_formal_training_entry/exec/cl1330_mt/first_read_fields')
p = Path('make36.py')
t = p.read_text('utf-8')
def sub(old, new, n=1):
    global t
    assert t.count(old) == n, (t.count(old), old[:80])
    t = t.replace(old, new)
sub('''    ("fbase=[];speeds=[];cv_errors=[];receipts={}", "fbase=[];speeds=[];cv_errors=[];truth=[];receipts={}"),
''', '''    ("    fbase=[];speeds=[];cv_errors=[];receipts={}\\n", "    fbase=[];speeds=[];cv_errors=[];receipts={}\\n    truth=[]\\n"),
''')
sub('''            truth.append(y)
            rows.add''', '''            truth.append(np.array(y))
            rows.add''')
sub('''Statistics, streams, order of reading, denominators and'),''', '''Statistics, streams, order of reading, denominators and'),
    (" resampling are unchanged. New: what a seed's process held only in memory is written by that\\nprocess, through the same private sink, as more records with their own digests:",
     " resampling are unchanged.\\nNew: what a seed's process held only in memory is written by that process, through the same private sink, as more\\nrecords with their own digests:"),''')
p.write_text(t, 'utf-8', newline='\n')
c = F / 'check_code36.py'
x = c.read_text('utf-8')
assert x.count('LOST') == 1
c.write_text(x.replace('LOST', '7'), 'utf-8', newline='\n')
s = F / 'run_scale36.py'
x = s.read_text('utf-8')
old = "counters = (ctypes.c_size_t * 10)()\n"
assert x.count(old) == 1
x = x.replace(old, '''# The acceptance program walks both journals of a seed. 2,000 windows of 440 inputs here; the time grows in proportion.
import check_records36
from staged_r7 import wire
one = np.zeros((440, 6)).tobytes() + np.zeros((31, 2)).tobytes()
row = wire(dict(sid='w', ix=0, slots=[1] * 32, outs=[1] * 12, rows=440, order_rows=31, cv_mm=1., selected=None, fixed=None)) + one
top = wire(dict.fromkeys(check_records36.HEAD, 0) | dict(version=2, arm='F', columns=check_records36.COLUMNS, order_columns=['ADE', 'gain_ADE'],
                                                         fixed_columns=['C_eval', 'N6', 'S', 'S0', 'C_train']))
bad = []
t = time.time()
got = len(check_records36.journal(top + row * 2000, bad, 'F')[1])
print('journal of 2,000 windows, %.0f MB: %d windows read, %s, %.1f s' % (len(row) * 2000 / 1e6, got, bad, time.time() - t))
''' + old)
s.write_text(x, 'utf-8', newline='\n')

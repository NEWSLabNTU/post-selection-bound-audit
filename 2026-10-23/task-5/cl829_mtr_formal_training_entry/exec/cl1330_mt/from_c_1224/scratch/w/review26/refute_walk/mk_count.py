import shutil
from pathlib import Path
C = Path(__file__).resolve().parent
shutil.copytree(C / 'code_retry', C / 'code_count')
p = C / 'code_count/labels41.py'; t = p.read_text('utf-8')
for a, b in (("self.fit = dict(windows=0, to_the_bit=0, largest=0.)", "self.fit = dict(windows=0, to_the_bit=0, largest=0., future_times_uneven=0)"),
             ("need(ts.shape == (51,) and on_time(ts, 20) and np.array_equal(", "need(ts.shape == (51,) and on_time(ts[:21], 20) and np.array_equal("),
             ("self.fit = dict(windows=self.fit['windows'] + 1,", "self.fit = dict(self.fit, future_times_uneven=self.fit['future_times_uneven'] + (not on_time(ts, 20)), windows=self.fit['windows'] + 1,")):
    assert t.count(a) == 1, a
    t = t.replace(a, b)
p.write_text(t, 'utf-8', newline='\n')

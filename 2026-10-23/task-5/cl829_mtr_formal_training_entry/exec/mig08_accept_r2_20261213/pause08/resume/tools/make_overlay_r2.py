"""supersedes make_overlay.py (stopped at its first write: Python 3.9 has no newline argument there; nothing was patched).
Local test only: give a COPY of Lightning 2.1.4 the one condition of 2.6.6 (the version on 142) that decides whether a resumed run makes a second
loader iterator before its first epoch (training_epoch_loop.py line 245 of 2.6.6: not is_resuming).  usage: python -B make_overlay_r2.py OVERLAY_DIR"""
import sys
from pathlib import Path

root = Path(sys.argv[1]) / 'pytorch_lightning/loops'
p, q = root / 'training_epoch_loop.py', root / 'fit_loop.py'
t, u = p.read_text(encoding='utf-8'), q.read_text(encoding='utf-8')
old = '        if self.trainer.current_epoch > 0 and not self.restarting:\n            iter(data_fetcher)  # creates the iterator inside the fetcher\n'
new = '        if self.trainer.current_epoch > 0 and not self.trainer.fit_loop._made_by_setup and not self.restarting:\n            iter(data_fetcher)  # creates the iterator inside the fetcher\n'
a = '        iter(self._data_fetcher)  # creates the iterator inside the fetcher\n'
b = '                self.on_advance_end()\n'
assert t.count(old) == 1 and u.count(a) == 1 and u.count(b) == 1
p.write_text(t.replace(old, new), encoding='utf-8')
q.write_text(u.replace(a, a + '        self._made_by_setup = True\n').replace(b, b + '                self._made_by_setup = False\n'), encoding='utf-8')
print('patched', p, q)

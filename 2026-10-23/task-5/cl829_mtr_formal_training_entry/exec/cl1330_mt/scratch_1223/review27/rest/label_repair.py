"""The two label remedies, tried on a copy. Usage: label_repair.py"""
from pathlib import Path
H = Path(__file__).resolve().parent
p = H / 'pkg/code/labels41.py'
t = p.read_text('utf-8')
for a, b in (
 ("                with closed('label_scene'):\n                    valid, y = self.window(r)\n",
  "                with closed('label_scene'):\n                    try:\n                        valid, y = self.window(r)\n                    except MemoryError:              # passing: once more, nothing of it was given out\n"
  "                        self.fit['read_again'] += 1\n                        time.sleep(self.PAUSE_S)\n                        valid, y = self.window(r)\n                    need(valid.all() and np.isfinite(y).all(), 'label_window')\n"),
):
    assert t.count(a) == 1
    t = t.replace(a, b)
p.write_text(t, 'utf-8', newline='\n')

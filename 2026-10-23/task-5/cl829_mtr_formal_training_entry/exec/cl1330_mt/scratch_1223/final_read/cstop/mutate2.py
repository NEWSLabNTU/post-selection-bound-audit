"""Three more wrong versions, of the proposed seed41.py for first_read_final (n/), and one that only measures. Usage: mutate2.py <this folder>"""
import shutil
import sys
from pathlib import Path

M = Path(sys.argv[1]).resolve()
CASES = dict(
    any_stage=("                if whole and not new.failure:\n", "                if whole:\n"),
    not_back=("            self.folders, new = first, None\n", "            new = None\n"),
    no_guard=("        need(not self.opened, 'label_source_consumed')\n", ""),
    size=("        first, state, words, why = self.folders, 'C_failed'", """        import pickle
        kept = {k: len(pickle.dumps(v)) for k, v in vars(out).items() if k != 'held'}
        c.say(step='seed', seed=self.seed, state='size', whole=sum(kept.values()), held=out.held is not None, largest=sorted(kept.items(), key=lambda x: -x[1])[:4], windows=len(self.src.ids))
        first, state, words, why = self.folders, 'C_failed'"""))
for name, (a, b) in CASES.items():
    new = M / ('n_' + name)
    shutil.copytree(M / 'n', new)
    p = new / 'code/seed41.py'
    text = p.read_bytes().decode('utf-8')
    assert text.count(a) == 1, (name, text.count(a))
    p.write_bytes(text.replace(a, b).encode('utf-8'))
print('done')

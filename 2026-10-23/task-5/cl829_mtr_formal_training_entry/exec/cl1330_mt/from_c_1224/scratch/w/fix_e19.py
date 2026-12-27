from pathlib import Path
p = Path('D:/Codex/2026-10-23/task-5/cl829_mtr_formal_training_entry/exec/cl1330_mt/first_read_final/records/edits/e19_review.py')
t = p.read_text('utf-8')
def ch(a, b):
    global t
    assert t.count(a) == 1, (t.count(a), a)
    t = t.replace(a, b)
ch("""                if k == self.TRIES or not self.pauses or str(e) in ('file_pin', 'file_link', 'file_kind'):
""", """                if k == self.TRIES or not self.pauses or isinstance(e, Refused) and str(e) != 'file_unreadable':
""")
ch("""Nothing of the file was given to anybody yet, and what has not the
        right digest never is.""", """Nothing of the file was given to anybody yet. A wrong
        digest or a file that changes is refused at once.""")
ch(""" 'release41.py': [
""", """ 'release41.py': [
  (\"\"\"        absolute(x['path'])
        need(text(x['instruction']), 'access_log')
\"\"\", \"\"\"        need(text(x['path']) and text(x['instruction']), 'access_log')     # it lies on the PC; no program opens it
\"\"\"),
""")
ch(""" 'staged_r11.py': [
""", """ 'staged_r11.py': [
  ("import json\\nimport numpy as np\\n", "import json\\nimport traceback\\nimport numpy as np\\n"),
""")
ch(""" 'labels41.py': [
""", """ 'labels41.py': [
  ("import sys\\nfrom contextlib", "import sys\\nimport time\\nfrom contextlib"),
""")
ch(""" 'ledger41.py': [
""", """ 'ledger41.py': [
  ("from time import perf_counter\\n", "from time import perf_counter, sleep\\n"),
""")
p.write_text(t, 'utf-8', newline='\n')

from pathlib import Path
p = Path('D:/Codex/2026-10-23/task-5/cl829_mtr_formal_training_entry/exec/cl1330_mt/first_read_parent/INTERFACE.md')
t = p.read_text('utf-8').rstrip('\n')
assert 'Known and left' not in t
p.write_text(t + """
    Known and left as it is, both only names of failed tries in handed.unrecorded after a death: a finish() that sealed nothing just before the death is not
      named, nor its folder; without a STATE the failed tries of an earlier stage are named beside those of the stage in use.
    Not run: a second stage that holds fewer records than the first but C already. The first stage would be taken and C named as open.
""", 'utf-8', newline='\n')

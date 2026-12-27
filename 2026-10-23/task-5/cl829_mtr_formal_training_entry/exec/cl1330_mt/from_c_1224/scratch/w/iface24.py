from pathlib import Path
p = Path('D:/Codex/2026-10-23/task-5/cl829_mtr_formal_training_entry/exec/cl1330_mt/first_read_parent/INTERFACE.md')
t = p.read_text('utf-8')
a = """      STATE from the sealed files (made: 'from the sealed files'; unlogged: files without their line in STORE_<seed>.jsonl; open: what is missing, C too).
      Where something is open or unlogged, or the acceptance refuses, it takes"""
b = """      STATE from the sealed files (made: 'from the sealed files; ...'; unlogged: files without their line in STORE_<seed>.jsonl; open: what is missing, C too;
      changed: records damaged or gone, their digest stays the one of the last STATE or of their line; spare: 'absent' if the spare disk is not there
      while something is missing). Only F_product has to be whole: records_changed. spare_disk_absent where no F_product is seen without that disk.
      Before HANDED the hand-over is opened once as the joint step will (staged_r10.restore): joint_step_would_refuse.
      Where something is open, changed or unlogged, or the acceptance refuses, it takes"""
assert t.count(a) == 1
p.write_text(t.replace(a, b), 'utf-8', newline='\n')

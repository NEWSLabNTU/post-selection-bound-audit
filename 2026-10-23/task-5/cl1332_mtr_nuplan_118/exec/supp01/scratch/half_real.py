"""Real part of seed 07 plus the invented part of seed 06: does the builder read the real format?  Dry run only."""
from pathlib import Path
S = Path(__file__).resolve().parents[1]
r = (S.parents[1].parent / 'cl829_mtr_formal_training_entry/exec/eval_4090_118_20261212/records/supp01_watch_06.txt').read_text(encoding='utf-8', errors='replace')
real = '== s07\n' + r.split('== s07\n')[1].split('== s06\n')[0]
fake = (S / 'scratch/dry1/FAKE_RECORD.txt').read_text(encoding='utf-8')
(S / 'scratch/dry1/HALF_REAL.txt').write_bytes(('DRY RUN: seed 07 real, seed 06 invented\n' + real + '== s06\n' + fake.split('== s06\n')[1]).encode())

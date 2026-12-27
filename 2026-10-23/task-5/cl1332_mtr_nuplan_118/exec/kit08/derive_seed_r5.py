"""make_seed_r5.py from make_seed_r4.py: the only change is which checkpoint path is accepted.  usage: python -B derive_seed_r5.py"""
import difflib
from pathlib import Path

here = Path(__file__).resolve().parent
old = (here / 'make_seed_r4.py').read_bytes().decode('utf-8')
a = "            and c['weights'].startswith('/home/thsxw/labdrive_home/mtr_formal/nuplan/%s/epoch=040-b%s' % (seed, c['run_id'][:16])) and c['weights'].endswith('.ckpt.replica')):\n"
b = "            and c['weights'] == '/home/thsxw/mtr_eval_118_20261212/prod_r1/ckpt_%s_local/epoch=040-b%s.ckpt' % ('s' + seed[-2:], c['run_id'][:16])):\n"
c = 'r4 of make_seed_r3.py:'
d = "r5 of make_seed_r4.py: the checkpoint is the copy on 118's own disk, digest and every tensor checked by prep_ckpt_s08.py; the Lab Drive folder of this attempt is 20261008/a0002.\n" + c
assert old.count(a) == 1 and old.count(c) == 1 and 'make_seed_r4.py CHECKPOINT' in old
new = old.replace(a, b).replace(c, d).replace('make_seed_r4.py CHECKPOINT', 'make_seed_r5.py CHECKPOINT').replace('path of the epoch-40 replica on 118', "path of the epoch-40 copy on 118's own disk")
with open(here / 'make_seed_r5.py', 'xb') as f:
    f.write(new.encode('utf-8'))
with open(here / 'DIFF_make_seed_r5.py.txt', 'xb') as f:
    f.write(''.join(difflib.unified_diff(old.splitlines(True), new.splitlines(True), 'make_seed_r4.py', 'make_seed_r5.py', n=0)).encode('utf-8'))
print('ok')

"""What the hard disk below /home can cost seed 08: an upper estimate from seed 07's own file counts (READ_FINAL_S07_241.txt) and the 4 MB write test."""
import re
from pathlib import Path
R = Path(__file__).resolve().parents[1] / 'records'
seg = [tuple(int(x) if x.isdigit() else x for x in m) for m in re.findall(r'SEG \d+ (s07_\w+) SEAL_OK .*? with_rows (\w+) .*? files (\d+) bytes (\d+)', (R / 'READ_FINAL_S07_241.txt').read_text())]
wall = [float(x) for x in re.findall(r'SEG \d+ s07_\w+ SEAL_OK .*? wall ([\d.]+)', (R / 'READ_FINAL_S07_241.txt').read_text())]
test = (R / 'LOOK_REHEARSAL_03_AND_HOME_DISK_241.txt').read_text()
each = float(re.search(r'total ([\d.]+) s', test).group(1)) / 256
speed = int(re.search(r'= (\d+) MB/s', test).group(1))
assert len(seg) == len(wall) == 11
shards = sum(2 * s[1] for s in seg if s[1] != 'None')          # one .npz and one .json per window with rows, each forced to the disk
ledger = 5858                                                   # one .npz per window in the action ledger
print('files forced to the disk: positive sets %d, action ledger %d, together %d' % (shards, ledger, shards + ledger))
print('mean time of one 4 MB file, forced to the disk: %.1f ms' % (each * 1e3))
print('upper estimate of the time spent on this for seed 08: %.2f h' % ((shards + ledger) * each / 3600))
print('wall time of seed 07 for its eleven later segments: %.2f h' % (sum(wall) / 3600))
print('one full reading of the 23.24 GB ledger at %d MB/s: %.1f min' % (speed, 23.24e3 / speed / 60))

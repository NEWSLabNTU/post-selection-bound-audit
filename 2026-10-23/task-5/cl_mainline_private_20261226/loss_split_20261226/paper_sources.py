from pathlib import Path
from hashlib import sha256
inputs=[["cl_mainline_threeway_20261226/PRESPEC_MTR_WOMD_STATIONARY_SPLIT_20261226_SUPP02_DONOR_ROW.md","eecf4388106061f0e83c170106333822b23ad78bafbb2a77c74d810932cf4847"],["cl_mainline_threeway_20261226/PRESPEC_MTR_WOMD_STATIONARY_SPLIT_20261226.md","ad1a6f1bdce08fda1571989c30d3696b421a069919ba28e2576dded7ec6ccc62"],["cl_mainline_threeway_20261226/PRESPEC_MTR_WOMD_STATIONARY_SPLIT_20261226_SUPP01_READINGS.md","1a2bc207471e8770ec7ed02fbc65f43831d1e0473660b176b160ca8627ae7d82"],["cl829_mtr_formal_training_entry/exec/cl1330_mt/first_read_two_kept/code/fit29/dual.py","0f6c503067c2e9e82c1621e43816efcfaa1ca060cd946bc8a8b0ca697304a66e"],["cl829_mtr_formal_training_entry/exec/cl1330_mt/first_read_two_kept/code/check_records42.py","8b59a38789fa07f65532e91c7a537ff68cd2463c8a0db3090fa8927ddcdbd510"],["cl829_mtr_formal_training_entry/exec/cl1330_mt/first_read_two_kept/code/staged_r11.py","8ce52de257fc09ee1191e9e0027428cf37aeb908801f73b8d54e111a05ab34b4"],["cl829_mtr_formal_training_entry/exec/cl1330_mt/first_read_two_kept/code/fields31.py","9afe86357372a422dd013dca13798efc6e5d9b4ae5d1f3ebab5d214d6af74649"],["cl829_mtr_formal_training_entry/exec/cl1330_mt/first_read_two_kept/code/check_statistics31.py","b8e171e34b6cf5364dd5328801a6bd03437653ebcdd9bc5c36acdbd20db57646"],["cl_mainline_coord_resume_20261226/takeover/DISPATCH_MTR_WOMD_AFTER06_20261226.md","106d0ae25416dd3a3ce7a769106cc55a855f3882c206e983d05ace30594112ff"]]
for name,pin in inputs:
    observed=sha256(Path(name).read_bytes()).hexdigest()
    print(name,"observed",observed,"expected",pin)
    if observed!=pin:raise SystemExit(1)
p=Path("cl829_mtr_formal_training_entry/exec/cl1330_mt/first_read_two_kept/code/TABLE_NAMES31.txt")
data=p.read_bytes()
names=data.decode('utf-8-sig').split()
print('Original code table list only, no new result. Observed SHA256, no prior digest asserted:',sha256(data).hexdigest())
print('Observed token count (descriptive)',len(names))
for key in ('Sdonor','S_S0','S|F0'):
    print(key, 'observed', [n for n in names if key in n][:25], 'description only, literal occurrences in table names, not an assertion of availability')

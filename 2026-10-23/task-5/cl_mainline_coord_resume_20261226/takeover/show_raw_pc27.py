from pathlib import Path
import sys,hashlib
def sha(b): return hashlib.sha256(b).hexdigest()
print('self',sha(Path(__file__).read_bytes()),'argument',sys.argv[1])
for f,pattern in [(r"cl829_mtr_formal_training_entry\exec\cl1330_mt\speed_pc_1227\records\check_speed.py",('including nonreplaceable','def perform','if k==0:','feed(','def feed')), (r"cl829_mtr_formal_training_entry\exec\cl1330_mt\speed_pc_1227\records\check_speed.txt",('including nonreplaceable','phase metadata','negative ','single staged route','RESULT:')),('cl_mainline_coord_resume_20261226/takeover/audit_speed_pc27.py',('masked and shifted','def values',' if k.startswith'))]:
    raw=Path(f).read_bytes()
    print(f,sha(raw))
    for j,line in enumerate(raw.decode('utf-8-sig').splitlines(),1):
        if any(w in line for w in pattern): print(j,repr(line))
print('self',sha(Path(__file__).read_bytes()),'argument',sys.argv[1])

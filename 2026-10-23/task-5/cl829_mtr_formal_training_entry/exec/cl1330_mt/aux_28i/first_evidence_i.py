"""Source lines and the saved first transcript only. No execution of the subject."""
import re
from pathlib import Path
here=Path(__file__).resolve().parent
for file,pattern in (
    ('manual_i.py',r'^KEYS|^FOLD|^LAYER|^A =|^B =|^Z =|v3_v6|v7_v9|point,other'),
    ('paired_i.py',r'^\s*mid,high|masks = \(mid|_by_group\(delta|enumerate\(\("v3_v6"|count = int\(masks|z = delta|_effect\(count,z|contribution_full_mm'),
    ('PLAN_PAIRING_28I.md',r'^\|I3\|'),
    ('check_i.py',r'^p,rs,d,ref|^pre=|^zero=|^change\(|^refuse\(|^wrong=|^freeze\(|^eq\("negative|^print\("PASS|eq\(tag|^    got=P\.|^    want=manual_i'),
    ('records/check_i.txt',r'^.*')):
    b=(here/file).read_bytes()
    txt=b.decode("utf-16" if b.startswith((b"\xff\xfe",b"\xfe\xff")) else "utf-8-sig")
    print(file)
    for i,line in enumerate(txt.splitlines(),1):
        if re.search(pattern,line):
            print(i,line)

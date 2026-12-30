"""Raw-only text diagnostic. Do not execute the builder or reconstruct any product."""
from pathlib import Path
import os
D=Path(__file__).resolve().parent.parent
for filename in ('check_f.py','r/resume_f.py','records/check_f.txt','records/posix/check_posix_f.txt'):
    print(filename)
    for n,line in enumerate((D/filename).read_text(encoding='utf-8-sig').splitlines(),1):
        if any(word in line for word in ('wire body','sh=(','body=lock','continuation(','products,body,rule=','unchanged from first evidence','same policy','P06_LOAD_F\\n','first stop','last completed case')):
            print(n, line)
print('directory command: sorted(os.listdir(D))')
print(sorted(os.listdir(D)))

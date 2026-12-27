from hashlib import sha256
from pathlib import Path
import sys
def examine(files,length):
    print('Python',sys.version)
    for i,(name,pin) in enumerate(files,1):
        p=Path(name)
        ok=[]
        if i<=length:
            for c in sorted(p.parent.glob('CLAIMS_'+p.stem+'*.txt')):
                suffix=c.stem[len('CLAIMS_'+p.stem):]
                if suffix and not suffix.lstrip('_').isdigit():continue
                ls=c.read_text(encoding='utf-8-sig').strip().splitlines()
                tag=ls[1].split()[-1]
                print('RECEIPT',i,c.name,tag,ls[-1])
                if ls[-1]=='RESULT: PASS' and (not pin or tag==pin):ok.append(tag)
            if not ok:print('STOP no corresponding receipt',name);return 1
        act=sha256(p.read_bytes()).hexdigest()
        print('source',i,name,'observed',act,'expected',pin or ok)
        if (pin and act!=pin) or (i<=length and act not in ok):return 2
    print('RESULT: PASS')
    return 0
raise SystemExit(examine([["cl_mainline_coord_resume_20261226/takeover/QUEUE_FALLBACK_SUPP02_20261226.md",""]],1))
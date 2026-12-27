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
raise SystemExit(examine([["cl_mainline_coord_resume_20261226/takeover/QUEUE_FALLBACK_SUPP02_20261226.md","97e10e9848e224470c104097d1074736e6dae9c766bf7435ede5942959a9cb72"],["cl1329_keyan11/b2_1226/pc_fallback_folds_1226/CHECKLIST_FOLD_TOTALS_PC_20261226.md","69d6919d02eae9a3e71691c13e056e535c6c1c0ae39f9c70ed34d911f4de753e"],["cl1329_keyan11/b2_1226/pc_fallback_folds_1226/fallback.py","409c80c2bed8eb4f3b515158e57a6a420f689c0f1e2babeda045c7b583dbc046"],["cl131_post_seed2_tools/phase_b/ssh_log/12734_10.4.42.241/stdout.txt","d264a94d8a15903724588e397b5842e055758702df99d2aef38a1107e06a58d7"],["cl131_post_seed2_tools/phase_b/ssh_log/12734_10.4.42.241/meta.json","f3bc1684100518583a0c77cab27a6e385aea5b9b1ce8d397c3ab478bad979663"]],2))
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
        print('source',i,name,'observed',act,'expected',pin or (ok if i<=length else "identify only"))
        if (pin and act!=pin) or (i<=length and act not in ok):return 2
    print('RESULT: PASS')
    return 0
raise SystemExit(examine([["cl_mainline_coord_resume_20261226/takeover/CORRECTION_AND_PREP_FALLBACK_SUPP02_20261226.md",""],["cl1329_keyan11/b2_1226/pc_fallback_same_windows_1226/HANDOFF_ONE_SAME_WINDOW_PC_20261226.md","28f0bcfc7c8ba31ceecdbbcab6499c550d75cd240241a69d0808cfe25c530942"],["cl_mainline_consult_deepen_20261225/LEDGER_SNAPSHOT_20261225.txt",""],["cl_mainline_owner_20261224/OWNER_REPLY_WORDING_H11_20261224.txt",""],["cl131_post_seed2_tools/phase_b/ssh_log/12728_10.4.42.241/stdout.txt","475cb7e43038af3c95b3d3d81de790bf363d50642bafdc8d2bc108b63f3b984b"],["cl131_post_seed2_tools/phase_b/ssh_log/12728_10.4.42.241/meta.json","38c29f8772dfddc7cec4955a14eab677e66d9e89ed9cd38ea61c3526854c418c"],["cl131_post_seed2_tools/phase_b/ssh_log/12729_10.4.42.241/stdout.txt","554d73926d10fe77cda5b9d4acc7af250461ee2a4ff953a892359b85125d1590"],["cl131_post_seed2_tools/phase_b/ssh_log/12729_10.4.42.241/meta.json","5c878cb6f2dec4d80990b2d959759c814ca27665e7920ee3a1a07c7cc2da7a88"],["cl131_post_seed2_tools/phase_b/ssh_log/12730_10.4.42.241/stdout.txt","4cb51898c5c4d5f1c49c2c6e83e34aa06d87760e2725c6f13636d9fabae6ec86"],["cl131_post_seed2_tools/phase_b/ssh_log/12730_10.4.42.241/meta.json","98806a50122a9127fad42cd8f87cd837f9be85fdcaef9ec9ac383536d5918fdd"]],2))
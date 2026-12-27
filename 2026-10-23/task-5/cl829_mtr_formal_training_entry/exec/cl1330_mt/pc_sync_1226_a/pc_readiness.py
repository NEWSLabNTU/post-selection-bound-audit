"""PC only, inspect explicitly named public papers and candidate fields. No linked input."""
from pathlib import Path
from hashlib import sha256
import json
import re
import sys
base = Path(__file__).resolve().parent
root = base.parents[3]
take = 'cl_mainline_coord_resume_20261226/takeover/'
pre = 'cl829_mtr_formal_training_entry/exec/cl1330_mt/first_read_pre06/'
sign = 'cl_mainline_mtr_sign_20261226/SIGNATURE_CORRECTION_SCIENCE_LOCK_MTR_WOMD_20261226.md'
items = [
(take+'COORDINATOR_UPDATE_20261226_r3.md','56164e499ec9390d85a9f1df90bef5f8181fd9b03bab355f40ca04bc9f8e9a27'),
(take+'CLAIMS_COORDINATOR_UPDATE_20261226_r3.txt','59d65a7f699629ac7267fa28fdba0b4227d313269208898292337b688e4e7cd1'),
(take+'TAKEOVER_RECEIPTS_20261226_r2.md','195cba5bc8156b06031c919c6c0c3743a4de504845328d147b53318ffa4f0246'),
(take+'CLAIMS_TAKEOVER_RECEIPTS_20261226_r2.txt','6e07d5dfcf603d6401219cc152f09b1867fea35a5ac7beb2c0c4e326fde10e89'),
(take+'MTR_WOMD_BOARD_REPLY.txt','67b0a3e3a61dbea284711bb3bfd2074690e13075d82a8ae226cd5d2a93feb7af'),
(sign,'ae781e4ff3cb3ff966dcbb47d651f50db5c6be8050880b649727e60eb73f8ffd'),
(pre+'RELEASE_CANDIDATE_MTR_WOMD_20261225_r4.json','73966b19d84de9d742fdc21b78910a3aea397e866b3f1abcf81bd412d8ad7bd9'),
(pre+'DELIVERY_PRE06_RUN_MTR_WOMD_20261226_r2.md','104ce8a1026d4b2e2bc6ec219f1861d5a8e27580c5439252fb3abc21793e53ec'),
(pre+'CLAIMS_DELIVERY_PRE06_RUN_MTR_WOMD_20261226_r2.txt','ae511986df02db2ac3dca0bcec888533ea15f03f14be0dfe6d50f867f18faab8')]
def run(log):
    def out(*args):
        print(*args,file=log,flush=True)
    def check(label,actual,expected):
        out(label,'observed',actual,'expected',expected)
        if actual!=expected:
            raise SystemExit(2)
    own=sha256(Path(__file__).read_bytes()).hexdigest()
    check('script',own,sys.argv[1])
    src={}
    for i in (1,0,3,2,8,7,4,5,6):
        name,pin=items[i]
        path=root/name
        check(name+' exists',path.is_file(),True)
        b=path.read_bytes()
        check(name+' sha',sha256(b).hexdigest(),pin)
        if i in (1,3,8):
            lines=b.decode('utf-8-sig').splitlines()
            check('last',lines[-1],'RESULT: PASS')
            filled=[s for s in lines if s.startswith('draft sha256 after fill: ')]
            check('fill',filled,['draft sha256 after fill: '+items[i-1][1]])
        else:
            src[i]=b.decode('utf-8-sig')
    out('READ_SCOPE named papers only, no referenced originals. Numbered excerpts follow.')
    for i in (0,2,4,5,7):
        out('SOURCE',items[i][0])
        for n,line in enumerate(src[i].splitlines(),1):
            if not line or line.startswith(chr(96)*3+'claims'): 
                if line: break
                continue
            if i in (0,2) and not re.search(r'^#|241|MTR|首读|次序|值守|主线总表|打乱|车序|排期|优先|正控',line): continue
            if i==7 and not (6<=n<=16 or 82<=n<=119 or 145<=n<=158 or re.search('打乱|次序|预看|预览',line)):continue
            out(n,line)
    r=json.loads(src[6])
    out('CANDIDATE',items[6][0])
    for key in ('status','run','kind','host','mode','attempt','owner_ruling','valid_from_ns','expires_ns','seeds','conditions','disclosures','poll_seconds'):
        out(key,json.dumps(r.get(key),ensure_ascii=False))
    out('UNFILLED FIELDS',re.findall(r'"([^"]+)"\s*:\s*"TO_BE_FILLED"',src[6]))
    out('No release issued. No network. No study input. No linked files.')
    check('unchanged',sha256(Path(__file__).read_bytes()).hexdigest(),own)
if __name__=='__main__':
    folder=base/'records'
    folder.mkdir(exist_ok=True)
    with (folder/'pc_readiness.txt').open('x',encoding='utf-8') as log:
        run(log)

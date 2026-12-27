"""Check the CL1158 request, receipt and named materials, without executing their code."""
from pathlib import Path
from hashlib import sha256
import json, re, sys
here = Path(__file__).resolve().parent
root = here.parents[1]
req = here.parent/'REVIEW_REQUEST_CL1158_MULTIOBJ_WOMD_WALK_R2_AND_LAUNCHER.md'
folder = here/'records'
folder.mkdir(exist_ok=True)
def digest(p):
    return sha256(p.read_bytes()).hexdigest()
def check(k, want, got):
    status = 'MATCH' if got == want else 'MISMATCH'
    print(k,'expected',want,'observed',got,status,file=out,flush=True)
    if got != want:
        raise SystemExit(1)
with (folder/'identity.txt').open('x',encoding='utf-8') as out:
    print('checker',digest(Path(__file__)),file=out)
    check('user', sys.argv[1], digest(req))
    receipt = (here.parent/('CLAIMS_'+req.stem+'.txt')).read_text(encoding='utf-8').splitlines()
    check('receipt','draft sha256 after fill: '+digest(req),receipt[1])
    check('last line','RESULT: PASS',receipt[-1])
    named={}
    for row in req.read_text(encoding='utf-8').splitlines():
        if re.match(r'^C\d+ \| sha \| ',row):
            i,_,file,want=row.split(' | ')
            p=root/file[3:]
            named[i]=p
            check(i+' '+p.name,want,digest(p))
    print('additional local files, observations only except config code bindings',file=out)
    port=named['C01'].parent
    cfg=port/'results/v4/cfg_v4/config_real.json'
    print(cfg.name,digest(cfg),file=out)
    for name,expected in sorted(json.loads(cfg.read_bytes())['code'].items()):
        check('v4/'+name,expected,digest(port/'code'/name))
    for name in ['wmo_evidence.py','call_rehearsal.sh','make_release_rehearsal.py','check_release.py','verify_release.py','fill_ruling_sha.py','chain_s02.sh','t_gate.sh','t_evidence.sh']:
        print(name,digest(named['C09'].parent/name),file=out)
    for a,b in [(named['C08'],named['C09'].parent/'call_rehearsal.sh'),(named['C13'],named['C09'].parent/'make_release_rehearsal.py')]:
        left,right=[f.read_bytes().splitlines(keepends=True) for f in (a,b)]
        check('line count '+a.name+' vs '+b.name,len(right),len(left))
        diff=[j for j,(x,y) in enumerate(zip(left,right),1) if x!=y]
        check('changed lines '+a.name+' vs '+b.name,4,len(diff))
        print(a.name,'different lines',diff,file=out)
    print('RESULT: PASS',file=out)


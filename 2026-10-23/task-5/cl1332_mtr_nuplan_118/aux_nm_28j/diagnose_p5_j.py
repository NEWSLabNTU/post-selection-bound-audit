"""Stop appendix. Print original lines and file identities only. Never invoke an acceptance case."""
from pathlib import Path
import hashlib,sys
W=Path(__file__).resolve().parent
def sha(b):return hashlib.sha256(b).hexdigest()
P={
 "accept_j.py": "3493f8e2e6af9f1279635702ae68a34d716c51c0d9e45580404201cbe9702682",
 "nm10_j.py": "c6c5e9241e87eb6f111e2ed37498dc85459e42809eec62645ff8283b32df7249",
 "records/accept_j.txt": "d83a6c4c378f6fc755dc432efa102ee357c339b373cbcf191b0b23746fd13953",
 "PLAN_NM10_28J.md": "b310eb374be969c0fd1ad198d38a6d0d8d4b9bffee7d10b062377126b2c71116",
 "CLAIMS_PLAN_NM10_28J.txt": "66659b2bc5077b9656db9ff87ee3538e88676857042c91f108ca167545d5b0b1",
 "../aux_28i/nm10_i.py": "0fb5976966db20030a2953913e57f3eb509f3f88ba02766249d66f6db61470b9"
}
with (W/'records/diagnose_p5_j.txt').open('x',encoding='utf-8') as out:
    def log(*a):print(*a,file=out,flush=True)
    def check(k,actual,want):
        log(k,'observed',actual,'expected',want)
        if actual != want:raise SystemExit(k)
    check('self',sha(Path(__file__).read_bytes()),sys.argv[1])
    src={}
    for k,pin in P.items():
        b=(W/k).read_bytes()
        check(k,sha(b),pin)
        src[k]=b.decode('utf-8-sig').splitlines()
    for k,lines in [('records/accept_j.txt',(32,33,37,38,41,48,49,54)),
                    ('accept_j.py',(123,124,188,194,195,196,235)),
                    ('nm10_j.py',(225,230,231,236,237,238,243,244,245))]:
        for line in lines:log(k,line,src[k][line-1])
    log('No new acceptance call. Raw first trace, expected codes and original implementation unchanged.')
    check('self',sha(Path(__file__).read_bytes()),sys.argv[1])
print('28J: first trace only')

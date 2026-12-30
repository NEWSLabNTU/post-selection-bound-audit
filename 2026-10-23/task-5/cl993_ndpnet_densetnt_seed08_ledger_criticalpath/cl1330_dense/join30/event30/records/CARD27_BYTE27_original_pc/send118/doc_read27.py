"""Read back the protected page and receipt. Never dispatch."""
import hashlib,os,re,traceback
from pathlib import Path
X=Path(__file__).resolve().parent
T=Path.cwd()
R=X/'records'
def check(k,x,y=True):
    print(k,'expected',y,'observed',x,file=log,flush=True)
    if x!=y:raise ValueError(k)
def text(f):return f.read_text(encoding='utf-8-sig')
def sha(f):return hashlib.sha256(f.read_bytes()).hexdigest()
def main():
    f=X/'CARD27_SLOTPLAN118.md'
    rc=X/'CLAIMS_CARD27_SLOTPLAN118.txt'
    rec=R/'CARD27_118_custody_01.txt'
    h=sha(f)
    proof=text(rc)
    terms=text(f)
    gate=text(R/'docgate.txt')
    check('adjacent',proof.rstrip().splitlines()[-1],'RESULT: PASS')
    check('sha after fill','draft sha256 after fill: '+h in proof)
    check('gate and final handover',h in gate and 'RESULT: PASS, digest after fill equals file on disk' in gate and 'flags: 0' in gate and gate.count('refusals=0')==2)
    check('access and superseded','SUMMARY entries=' in gate and 'SUMMARY bound=90 refusals=0' in gate)
    check('local gate exit',text(R/'docgate.exit').strip(),'0')
    check('full draft match',re.sub(r'Taipei \d{4}-\d\d-\d\d \d\d:\d\d\.', 'Taipei {{NOW}}.',terms)==text(R/'slot_draft.md'))
    claims=re.findall(r'^C(\d+) \| (exec|sha) \| T5\\([^|]+?) \| ([a-f0-9]{64})$',terms,re.M)
    check('direct identities',len(claims),90)
    check('exact numeric coverage',[int(n) for n,k,p,d in claims],list(range(1,91)))
    for n,k,p,d in claims:
        path=T/p
        check('C'+n+' location',path.is_relative_to(T) and path.resolve(strict=True)==path and path.is_file())
        check('C'+n+' bound',sha(path),d)
        check('C'+n+' receipt','expected '+d+' | observed '+d+' | MATCH' in proof)
    check('executables',[n for n,k,p,d in claims if k=='exec'],['11','12'])
    check('access target entries',terms.count('\nCHECK | 118 | '),1444)
    check('no other operations',terms.count('\nRUN | ')==2 and terms.count('\nWRITE | ')==2 and terms.count('\nWRITE | pc | ')==2)
    check('fixed input',claims[10][3],'a7a4ebcd4675c5dd9db049ed1e945818323a55d2efc27b9aa9ba9a3b95c28cf4')
    check('request page',[s for s in terms.splitlines() if s.startswith('python ')],['python -IB "'+str(T/claims[11][2])+'" run "'+str(rec)+'" "'+str(T/claims[10][2])+'"'])
    default=(T/claims[11][2]).parent.parent/'records'
    check('unspent',not os.path.lexists(rec) and not os.path.lexists(R/'console.txt') and not os.path.lexists(R/'wrapper.exit') and not any(p.name.casefold().startswith('card27') for p in default.iterdir()))
    check('custody and plan',text(R/'care.txt').strip().endswith('PASS') and text(R/'care.post').strip()=='same=True' and text(R/'step0_hex2.txt').strip().endswith('PC_STEP0_PASS') and text(R/'step0_hex2.post').startswith('script_plan_same=True rc=0'))
    print('AUTHORIZED_PAGE_READBACK_OK',file=log)
with (R/'readback.txt').open('x',encoding='utf8') as log:
    try:main()
    except Exception as e:
        print('HOLD',type(e).__name__,traceback.extract_tb(e.__traceback__)[-1].lineno,file=log)
        raise SystemExit(1)
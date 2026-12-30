import hashlib, re, traceback, sys, contextlib
from pathlib import Path
W=Path(__file__).resolve().parent
T=W.parents[2]
D=T/'cl_mainline_coord_resume_20261226/takeover/PREP_J01_118_OWNER_CONDITION_AM28.md'
R=T/'cl_mainline_coord_resume_20261226/takeover/CLAIMS_PREP_J01_118_OWNER_CONDITION_AM28.txt'
def check(k,a,e):
    print(k,'observed',a,'expected',e,flush=True)
    if a!=e: raise ValueError(k)
def sha(p):
    return hashlib.sha256(p.read_bytes()).hexdigest()
def receipt(p,h):
    lines=p.read_text('utf8').splitlines()
    check(p.name+' tail',lines[-1],'RESULT: PASS')
    check(p.name+' after fill',lines[1],'draft sha256 after fill: '+h)
def main():
    print('scope=order & sibling, fourteen local references, previous receipt, no opening of linked research inputs')
    check('self_start',sha(Path(__file__)),sys.argv[1])
    check('receipt',sha(R),'1bb0562f6f8a0a40dc8ecc5ef69828f87e10928887045f16e1d908dcd1cb9108')
    check('draft',sha(D),'ac579048b6fbda3151b831676c6b693794c5433010c876f436036642ec57590a')
    receipt(R,sha(D))
    refs=re.findall(r'^(C\d+) \| sha \| T5\\(.+?) \| ([0-9a-f]{64})$',D.read_text('utf8'),re.M)
    check('claim IDs',[k for k,p,h in refs],["C1","C2","C8","C9","C11","C27","C2462","C3166","C3308","C3516","C3529","C3580","C3587","C3588"])
    pp={}
    for k,p,h in refs:
        pp[k]=T/p
        check(k+' '+p,sha(pp[k]),h)
    check('owner',sha(pp['C11']),'fd57ab7c2108fd512ee76f57571348e2241465caa80485487199a51f2202123f')
    receipt(pp['C2'],sha(pp['C1']))
    check('self_end',sha(Path(__file__)),sys.argv[1])
    print('STEP0_HASH_PASS')
if __name__=='__main__':
    with (W/'records/step0.txt').open('x',encoding='utf8') as f,contextlib.redirect_stdout(f),contextlib.redirect_stderr(f):
        try: main()
        except Exception: traceback.print_exc();sys.exit(1)

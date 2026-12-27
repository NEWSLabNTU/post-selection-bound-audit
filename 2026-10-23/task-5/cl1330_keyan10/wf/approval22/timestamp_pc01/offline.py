"""Offline proposal for custody review. No network, repository writes or approval."""
import hashlib, subprocess,sys
from pathlib import Path
D=Path(__file__).resolve().parent
T=D.parents[3]
REPO=T/'cl141_timestamp_repo/repo'
PRIOR=T/'cl1311_keyan10/work'
REMOTE='https://github.com/YatmingLuk/agent-selection-audit-registrations.git'
BASE='9d45bd3c5a91d261275ee6e5f0204dab41aec850'
TITLE='CL1330_Wayformer_nuPlan_7b_supplement_v1'
NAME='PLAN_WF_NUPLAN_7B_SUPPLEMENT_v1.md'
PIN='89f0e7fe25abea0ac0e980e0027c89b00df9166bce2d05d5ffddd9bf70ea9873'
OUT=D/'staging'/TITLE
def need(v):
    if not v:raise RuntimeError('registration candidate HOLD')
def sha(b):return hashlib.sha256(b).hexdigest()
def local(*args):
    return subprocess.check_output(['git','--no-optional-locks','-C',str(REPO),*args],timeout=20).decode().strip()
def inventory():
    need(sha((PRIOR/'register_r2.py').read_bytes())=='9fc414cc90f04ec21a93663a4032a803f5f74f852cced73785ea7bfcd4ace5ba')
    need(sha((PRIOR/'reg2_verify.txt').read_bytes())=='6697340f488e01a72ec2346d778340fffd627ac0197e1d1447e6e6544e10ff22')
    need(local('symbolic-ref','HEAD')=='refs/heads/main' and local('rev-parse','HEAD')==BASE)
    need(local('config','--get','core.autocrlf')=='false')
    for args in ([],['--push']):need(local('remote','get-url',*args,'--all','origin')==REMOTE)
    need(not local('status','--porcelain=v1','--untracked-files=all'))
    need(not local('ls-tree',BASE,'--',TITLE) and not (REPO/TITLE).exists())
    b=(T/'cl_mainline_operations_20261222'/NAME).read_bytes()
    need(len(b)==10761 and sha(b)==PIN)
    return {NAME:b,'SHA256SUMS':(PIN+'  '+NAME+'\n').encode('ascii')}
def check(files):
    need(not OUT.is_symlink() and OUT.resolve(strict=True)==OUT)
    need(set(p.name for p in OUT.iterdir())==set(files))
    for name,b in files.items():
        p=OUT/name
        need(not p.is_symlink() and p.is_file() and p.read_bytes()==b)
        print(TITLE+'/'+name,len(b),sha(b))
    print('local base',BASE,'remote head/privacy not checked, no commit or push')
if __name__=='__main__':
    need(sys.argv[1:] in (['stage'],['check']))
    files=inventory()
    if sys.argv[1]=='stage':
        OUT.mkdir(parents=True)
        for name,b in files.items():
            with (OUT/name).open('xb') as f:need(f.write(b)==len(b))
    check(files)

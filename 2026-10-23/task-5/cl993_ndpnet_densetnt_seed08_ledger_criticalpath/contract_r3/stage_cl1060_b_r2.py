import hashlib, pathlib, subprocess, sys
A=pathlib.Path(__file__).resolve().parent
W=A.parents[1]
R=W/'cl141_timestamp_repo/repo'
F=A.parent/'contract_r3_frozen'
NAME='push_cl1060_2026-12-13_ndpnet_densetnt_womd_contract_r3'
BASE='9c2b02191de9334e27bc32dd5577adb117d286f2'
URL='https://github.com/YatmingLuk/agent-selection-audit-registrations.git'
SUM='SHA256SUMS_push_cl1060.txt'
pairs=[
('WOMD_ANALYSIS_CONTRACT_R3','e5b17e97242db6b9184eb07a8018fd7eaac306f9a5d82a79c7b6e90ad01f2cbd'),
('R1_READER_SPEC','90ad43223f3cf6929a3a87b98578a967018438bb89a9c2fcecddb95f0001b166')]
def git(r,*args):
    return subprocess.check_output(['git','-C',str(r),*args])
def sha(b):
    return hashlib.sha256(b).hexdigest()
def check(ok,msg):
    if not ok: raise SystemExit(msg)
def package():
    out={}
    for stem,h in pairs:
        candidate=stem+'_CANDIDATE_CL1057'
        frozen=stem+('_R3' if stem=='R1_READER_SPEC' else '')+'_FROZEN.md'
        original=(F/frozen).read_bytes()
        check(sha(original)==h and original==(A/(candidate+'.md')).read_bytes(),frozen)
        receipt='CLAIMS_'+candidate+'.txt'
        out[receipt]=(A/receipt).read_bytes()
        check(out[receipt].decode('utf-8-sig').splitlines().count('RESULT: PASS')==1 and h.encode() in out[receipt],receipt)
        out[frozen]=original
    for n in ('FREEZE_RECORD_CL1060_CONTRACT_R3.md','CLAIMS_FREEZE_RECORD_CL1060_CONTRACT_R3_2.txt'):
        out[n]=(A/n).read_bytes()
    check(sha(out['FREEZE_RECORD_CL1060_CONTRACT_R3.md'])=='85c1c9cfa9ce061894bf81de9ff77f6ad39b53af524eab2141f40872b20f4619','freeze record digest')
    check(out['CLAIMS_FREEZE_RECORD_CL1060_CONTRACT_R3_2.txt'].decode('utf-8-sig').splitlines().count('RESULT: PASS')==1,'freeze receipt')
    out['README.md']=b'# CL1060\n\nTimestamp archive of the frozen NDPNet and DenseTNT WOMD analysis contract r3 and reader specification, with the freeze record and review receipts.\n'
    out[SUM]=''.join(f'{sha(data)}  {n}\n' for n,data in sorted(out.items())).encode()
    return out
def verify(r,out):
    d=r/NAME
    check({p.name for p in d.iterdir()}==set(out),'Unexpected verification paths')
    for n,data in sorted(out.items()):
        check((d/n).read_bytes()==data,'Byte mismatch: '+n)
        print(n+': OK')
def stage(r,out):
    check(not git(r,'status','--porcelain') and git(r,'rev-parse','HEAD').decode().strip()==BASE,'Unexpected repository state')
    d=r/NAME
    d.mkdir()
    for n,data in out.items():
        with (d/n).open('xb') as f: f.write(data)
    git(r,'add','--',NAME)
    expected={f'A\t{NAME}/{n}' for n in out}
    check(set(git(r,'diff','--cached','--name-status').decode().splitlines())==expected,'Unexpected staged paths')
    for n,data in out.items():
        check(git(r,'show',f':{NAME}/{n}')==data,'Staged bytes mismatch: '+n)
    check(package()==out,'Source package changed')
    print(git(r,'commit','-m','Registration records (CL1060): freeze WOMD analysis contract r3 and reader specification').decode())
    print(git(r,'log','-1','--format=%H %cI').decode().strip())
def main():
    out=package()
    mode=sys.argv[1]
    if mode=='rehearse':
        target=A/'cl1060_rehearsal'
        check(not target.exists(),'Rehearsal exists')
        git(A,'clone','--local','--no-hardlinks','--no-tags','-c','core.autocrlf=false',str(R),str(target))
        git(target,'config','user.name',git(R,'config','user.name').decode().rstrip())
        git(target,'config','user.email',git(R,'config','user.email').decode().rstrip())
        stage(target,out)
        verify(target,out)
    elif mode=='stage':
        verify(A/'cl1060_rehearsal',out)
        stage(R,out)
    elif mode=='verify':
        target=A/'cl1060_verify'
        check(not target.exists(),'Verification clone exists')
        git(A,'clone','--single-branch','--branch','main','-c','core.autocrlf=false',URL,str(target))
        check(git(target,'rev-parse','HEAD').decode().strip()==sys.argv[2],'Remote commit mismatch')
        verify(target,out)
        check((target/NAME/SUM).read_bytes()==(R/NAME/SUM).read_bytes(),'Local manifest differs')
        print('SUMS_EQUAL_LOCAL')
    else: raise SystemExit('Unknown mode')
if __name__=='__main__': main()

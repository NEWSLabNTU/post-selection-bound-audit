"""241 in-memory original B5 caller. Invoked only by the authenticated issuer with an
independently pinned grant specifying the external evidence and closed internal records.
Derive exactly one proposal from those records. No data or reader capability."""
import sys, os, hashlib, json, stat, socket, pwd, time
from pathlib import Path

J=Path('/home/thsxw/womd_recv_v1/DenseTNT_CL1312_AB')
D=J/'b4admit24'
A_PIN='d7c4e7417c7d38a842d5ddda7a2de15275a36fb216012d010ee2dec22d6f7bc0'
B_PIN='8260ed29fc4bec5bbef4ab6b57f5db2fd7ab2bc3cb2d4a76acc0edc80f7f1682'
C_PIN='833462aeed08591729e5c69e9acf24d4f847643a73173f5273595022002e3a44'
D_PIN='5a5947b854fe95627f5ee48739fdd8384d41174f7893ca046f9dfc163795dbd1'
R_PIN='1fff9958c8e07d5b9a37911801b7aaa3619c455bd1f79587cbefedd3a98c6062'
def digest(b):return hashlib.sha256(b).hexdigest()
def wire(v):return json.dumps(v,sort_keys=True,ensure_ascii=False,allow_nan=False).encode()
def read(p):
    t=p.lstat()
    assert p.resolve(strict=True)==p and stat.S_ISREG(t.st_mode) and t.st_uid==os.getuid() and t.st_nlink==1
    return p.read_bytes()
def bootstrap(kit,files):
    assert __debug__ and sys.flags.isolated and sys.dont_write_bytecode
    assert socket.gethostname()=='newslab-server-241' and os.getuid()==1000090
    assert pwd.getpwuid(os.getuid()).pw_name=='thsxw'
    for p in (J,D,D/'outer.exited'):
        assert p.resolve(strict=True)==p and p.is_dir() and p.stat().st_uid==os.getuid()
        assert stat.S_IMODE(p.stat().st_mode)==0o700
    for root,manifest in ((J,kit),(D,files)):
        for name,h in manifest.items():assert digest(read(root/name))==h
    assert read(D/'outer.rc').split()[0]==b'0'
    assert not any(p.name.startswith('fault-') for p in D.iterdir())
    assert not any(p.name.startswith('hold24-') for p in J.iterdir())
    assert digest(read(J/'admit24r3/fault-accept'))=='079dcc40140e581f575d73c33cee33436d58273beeadfa190d18d9a6aedeb4e2'
    sys.path[:0]=[str(J),str(J/'code')]
def run24(grant,gpin,review):
    from bridge import reader
    from site22 import local_role
    local_role(B)
    need(ident(grant)==gpin and grant['scope']=='evidence-only')
    need(grant['activated'] is False and grant['private_chain_ready'] is True)
    need(grant['deadline']>time.time() and grant['prior']=='unspent')
    need((grant['accepted'],grant['B4_accepted'],grant['close'])==(A_PIN,B_PIN,C_PIN))
    need(set(grant['external'])==set(EXTERNAL) and grant['external']['owner_source_ruling']==RULING)
    for h in [gpin,review,*grant['external'].values()]:pinned(h)
    fd=os.open(J,os.O_DIRECTORY|os.O_NOFOLLOW|os.O_RDONLY)
    dd=os.open(D,os.O_DIRECTORY|os.O_NOFOLLOW|os.O_RDONLY)
    try:
        folder(dd)
        v=prior(dd,'summary')
        need(ident(v)=='b9164d222a9f376840a20b97eba21eb27025b860c377bbf0bd7f2a07ffcf83bf')
        need(prior(dd,'go')==v and ident(prior(dd,'permit'))==v['authority'])
        a=prior(fd,'DenseTNT-LAB-A-accepted')
        b=prior(fd,'B4-accepted24')
        need(ident(a)==A_PIN and ident(b)==B_PIN and b['close']==C_PIN and b['accepted']==A_PIN)
        need(ident(prior(fd,'closed24'))==a['pins'][I] and journal(fd,I)==a['summary']['intake_journal'])
        need(ident(prior(fd,prefix(I)+'exit'))==a['summary']['intake_outer'])
        d=prior(fd,prefix(B)+'dossier')
        need(ident(d)==D_PIN==v['dossier'] and d['evidence']['journal']==folder(fd))
        p=d['plan']
        need(ident(p)==v['plan'] and p['authority']==v['authority'])
        need(d['release']['provider_absent'] is True)
        need(p['independent_code']==digest(read(Path(reader.__file__))))
        need(set(p['intakes'])==set(p['anchors'])==set(KEYS))
        proof=dict(grant['external'],original_retention=p['original_retained'],three_B1_closes=p['B1_closes'],
                   three_B2_private_closes=p['B2_close_admin'],three_B3_intakes=ident(p['intakes']),
                   three_B4_rebinds=C_PIN,same_environment=p['same_build'])
        need(len(proof)==13)
        for h in proof.values():pinned(h)
        proposal=dict(proof,model='DenseTNT',seeds=list(SEEDS),B1=B1,B2=B2,actions=ACT,index=INDEX)
        decision=dict(scope='evidence-only',attempt=grant['attempt'],proposal=ident(proposal),
                      original_grant=gpin,review=review,dossier=D_PIN)
        auth=dict(grant,journal=folder(fd),resolution=R_PIN,evidence=ident(proof),
                  decision=ident(decision),proposal=ident(proposal))
        result=evidence(fd,auth,decision,grant,gpin,review)
        pinned(result)
        rec=prior(fd,'B5-preconditions24')
        need(ident(rec)==result and rec['activated'] is False and rec['proposal']==ident(proposal))
        print('B5_EVIDENCE_ONLY',result,ident(proposal),ident(proof),ident(decision),
              ident(prior(fd,'DenseTNT-CL1312-B5')),13,3,'activated=false')
    finally:
        os.close(dd); os.close(fd)

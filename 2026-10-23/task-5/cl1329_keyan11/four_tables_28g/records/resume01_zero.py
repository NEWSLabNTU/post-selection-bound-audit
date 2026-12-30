from pathlib import Path
import hashlib
D=Path(__file__).resolve().parent.parent
T=D.parents[1]
A=T/'cl_mainline_coord_resume_20261226/takeover'
R=D/'records'
def ck(k,x,y):
    print(k,'observed',x,'expected',y,flush=True)
    if x!=y:raise SystemExit(1)
def read(p,h):
    ck('present '+str(p.name),p.is_file(),True)
    b=p.read_bytes()
    ck(p.name,hashlib.sha256(b).hexdigest(),h)
    return b.decode('utf-8-sig').splitlines()
def pair(p,h,c):
    r=read(p.with_name('CLAIMS_'+p.stem+'.txt'),c)
    ck('tail',r[-1],'RESULT: PASS')
    ck('binding',r[1],'draft sha256 after fill: '+h)
    return read(p,h)

d=pair(A/'RESUME_WOMD_THREE_ORIGINAL_28G_r2.md','fec0de2f079b415c2fc307a1f44f5ff7cf5676330499eaa21a62ca2504c890c0','d14a004b466cdcbe9a7e1cb59a093113720730a408457ade4addb910ae68766c')
for i,l in enumerate(d,1):
    if ' | exec | ' in l or not any(' | '+a+' | ' in l for a in ('sha','text','path','field','line')):print('order',i,l)
e=pair(A/'RECEIPT_WOMD_TABLES_AND_TRANSPORT_28G_r3.md','9491d46103ddf9dd588c8946f7c8ff7d78d7007a0dfa9236fdc4f50b96418789','5879e744c3e56fe65878d535037d329c87ecbafbfb2b345d1dc7e09b3bcc95ea')
for i,l in enumerate(e,1):
    if l.startswith('```claims'):break
    print('receipt',i,l)
o=read(A/'records/owner_resume_28g.json','db2879aea43e2089ebc55017193b8341bb6ea229ef580c85bc155838b82e27fb')
for i,l in enumerate(o,1):
    if '241' in l or 'VPN' in l:print('owner',i,l)
p=read(A/'records/pre_resume_28g.txt','2052cc9845a4ddda8249d0babf52a822ebb89c4f754d14f1cc3ad0f94c69fc0b')
print('prior',p[-4:])
read(D/'receive_g_resume.py','4b87472ca75ec011312514c447cc05a7270909b10f9f9574d8b8d590a6443d01')
read(D/'request28g_wf.sh','ed624d5a3ee9d2f41eeb8ca81381bb455e0c2779811f2c5d72648e955a71f13f')
read(T/'cl131_post_seed2_tools/phase_b/ssh_log.py','a921bbcccfaa8e6647291d72f8651666ff7786c9a075389d73f832d0a3abe3a2')
pair(R/'HANDOFF_G.md','81d6ac0fa01fa371b27318612f4a5f4ba7d29853c4b2b42eea438a8a84995aa0','3591bf3a6177e7230d4da7edf5e191afe192dbd21472e314cfbc5472ac2c829c')
for n,h in [["net_both_vpn_after.txt","c22251a690d6fa4275f504babeea9d32d8c8aa20aa02dae23382d2aebe351ccb"],["check_g_wf.txt","a04c1aabe71009f1fcf04457b2d609685da78525f3edac66cbcd1106a95e9e24"],["test_resume_g.txt","49e8ab03107ff04a2bd6319845263b24a686d1be6451d8aa0ef9a05ce5107226"]]:
    a=read(R/n,h)
    ck(n+' acceptance',a[-3],'RESULT: PASS')
    ck(n+' exit',a[-1],'exit observed 0 expected 0')
print('RESULT: PASS')

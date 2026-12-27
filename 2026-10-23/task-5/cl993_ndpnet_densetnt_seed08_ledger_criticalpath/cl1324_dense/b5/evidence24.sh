set -eu
umask 077
ulimit -c 0
export CUDA_VISIBLE_DEVICES='' OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 OMP_NUM_THREADS=1
date -Is
/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python -I -B - <<'PY'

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

bootstrap({'AB.sha256': 'dc464252458fc69766e3397cb2f4cff56d9eb732f1a60d9e74ccbf35302debd6', 'AB_inputs22.py': 'e0f4db68ef6a8f561d0b12629912867290168413f7d84c4507031c6d5b981292', 'code/binding14.py': '9cfcd079be015ff97795220c03e40fbba371dcc2a4057078064ebce23d3ebaa7', 'code/bridge/admission.py': '82d759cadb365d07d2d09c7d5037902a4354fa6f73319a66690203570a0dfa46', 'code/bridge/anchors22.py': '3557cd679d76de6b6e1f08c8b6f524d5c7f2527f324f6cfa3525b1ff29d0d8b3', 'code/bridge/channel.py': 'aeac180263aadd614aa2b5d3f227f3efcaa9b5630525c3c250ec84f3f29fef89', 'code/bridge/controller.py': '14fc3671093c6df04b74b88115990542005daeca1358e4cf802bc67863e9b0c3', 'code/bridge/downstream.py': 'deb77c63bf49c364a755ec4d510fdfe2190b64ccbdc510695a9db9765b3900b5', 'code/bridge/lineage22.py': '299398b0c25b1a2fb08f7cc42291fe8f2e505da0897acb77821586bb70242472', 'code/bridge/open22.py': '4753c0f470f4b8aedddfc33b8545934dcf6e3d7ca24742368791e419e2a3149d', 'code/bridge/origin.py': '2873e3a08ccb307328e2b990359eb58d81da197db349fa3c692d9153d8d01cdc', 'code/bridge/origin23.py': '4826b66c027907d26ef7bb26ac709af82f455d1596e3070c7df6647cc0745276', 'code/bridge/plan07.py': 'c632f934654941521dd3d8ba9ffeac75cffaeb92bf567501da73d164a97fcd59', 'code/bridge/reader.py': 'ec58a42e842a779864bcb555623e467d5ec3ad5befd86d060495182b99f5e277', 'code/bridge/routes.py': '8a381b48b0247744ca58ea540821832af25b4cdc05c60e15caba1e43f42c4614', 'code/bridge/source22.py': 'cc97a152a1452ad7185150053150ef6f2e57b68b2476e9023abd9241a3dc9b71', 'code/bridge/transfer.py': 'c6f495a0544599765f84f6566cd7a3ea15f15c0362549d9ce944a3e08b9e15d4', 'code/capacity_ab.py': 'beef9335b30356e96ff9678ce1bdef90dc8cd9ad0623b6b19d85f2929a6cd34d', 'code/cl1306_keyan10/dense/b12.py': '77782cd9c89bc153ab6e7001336997184daa9f86c966315fb1a6b7dc45992411', 'code/cl1306_keyan10/dense/b3.py': 'bbbc584f310ec84c2f025b97e9f5d1b8d4a40c9bb3b30f402e211c5a734d0878', 'code/cl1306_keyan10/dense/receive.py': '853657b23a442e9c8e44accf237057177c944f708aad89343103764a6a77c649', 'code/cl1306_keyan10/dense/storage.py': '6e2fa831e03899bc2ac5ee53cb49c222f12d961cf3cc83685a300a9f6cd536c8', 'code/cl1306_keyan10/dense/stream.py': 'd62f44af4ae979e129f93975d45523364a1d1f66a58995907a180e4d7a50d666', 'code/dense_drive.py': '45fb2e3ad09c573c60ccde3b24ea9bc5cc0ded7241dfce24c220aaed2025cccf', 'code/entry_ab.py': '285d79b3f3dcab6d677ca0f28ac0d724a2d50e1d45223771d245a06e39b261cc', 'code/operator_ab.py': '59b35df75e7211dbc97c084b7d82c5a30a2749a9728add1fa79e90156dc11850', 'code/pair_admin.py': '6623965e790a04c4dc97a8d3558da4b0df88bcad2905030cea54c2468afc3a74', 'code/parent14.py': '996205095f028398ef984d3320423db53b97d53144caad49379a70071994607a', 'code/primitives.py': 'dc1d4e3e00c6c16630af6f109266d9063ad707f03efe3262d1db48801ecf7bbb', 'code/profile13.py': '7e2a62c21d3559ee6a1bf79651bfa61d341d7b6cfcf745dff5cdf6e67812e2e7', 'code/r9_input.py': 'f1f19dbf0a33db89cd7f1d5eeb80161b122938149b7c5f2b7e4d281552782bb1', 'code/registry_ab.py': '6dc180509351f897b320e4c61f011b11602f27858684b83b1cb25032ad3f285c', 'code/sealed.py': 'f980ac9584bff4c93a1bb6a5872a42f582503f3c6681aa747589ec10766edf93', 'code/shared_actions.py': '36419fc0410243d129e1d4e4256e21ac088d70d78f62f9b28cf83f298ec7ab1a', 'code/site_parent.py': '8f51f7cd34c4073757eed7ae18b169c1cf2e4b5d31fe82ebe45e94b52ac09df7', 'code/vault.py': '77861ee14def26a0a3111f4598248f4af94592f70d7134edeecebd1ed23f56e1', 'entry24.py': '3e140845d7cff35f3100ce026040c6190499059e07e641bfc909bd0acc4082c9', 'producer24.py': '7242eda45994d4294153e4e87331638d7701b1af53291f77806ea5ff301233ac', 'site22.py': 'ab58f49469f51700a13235503ed41d339db9be2d34b32249fa9858b7fa6f3f04'},{'b4site24.py': '7e2aa65c2cf497acdc293836e4ecb65ec5da45f7888b43557b3a5c243af5b89c', 'caller.py': '404e97886056016d54fb396781bdccd4fe931ee96dc772e7e3a7d37e1832567d', 'outer.sh': '0d6a2f646c20620aa7585bff84e1e15f14cd65f1a8ce4a330504fe1d5f971412'})
"""PC review candidate. 241 evidence only, called by an independently authenticated original operator.
No product paths opened. No activation, private link, training, reference inputs, score or reader.
Separate externally verified decision and evidence IDs required. This module issues neither."""
import os,time
from registry_ab import I,B,prior,write_once,steps,folder
from binding14 import prefix,journal,closed
from profile13 import ident,pinned,need,SEEDS
from bridge.transfer import ACT,INDEX,B1,B2,WEIGHTS
from bridge.controller import KEYS
from bridge import downstream
RULING='07e49057beb1ba5c3d6370c167729af02d0a0ae565aa78b88657e63cfe4a8fe3'
EXTERNAL=('CL1205_preserved','reader_code','same_support_exclusions','independent_review',
          'positive_control_disposition','no_outcome_based_selection','owner_source_ruling')
def block(fd,r,plan,op,s):
    v=prior(fd,f'{s}-{op}')
    need((v['step'],v['seed'],v['stage'],v['plan'])==(op,s,r,plan))
    need(ident(v['body'])==v['hash'])
    return v['body']
def registered(fd,r,plan):
    key=journal(fd,r)
    j=os.open('DenseTNT-CL1312-'+r,os.O_RDONLY|os.O_NOFOLLOW|os.O_DIRECTORY,dir_fd=fd)
    try:
        need(folder(j)==key and prior(j,'begin')['plan']==plan)
        return {(op,s):block(j,r,plan,op,s) for op,s in steps(r)}
    finally:os.close(j)
class Evidence:
    def __init__(self,fd,proof,authorization):
        self.fd=fd
        self.auth=authorization
        self.proof=proof
        self.claimed=False
        self.written=False
        self.records={}
        self.acks={}
        self.checked=set()
    def verify_original_release(self,pin,role,attempt):
        return (pin,role,attempt)==(self.auth['decision'],'B5',self.auth['attempt']) and time.time()<self.auth['deadline']
    def consume_once(self,pin,role,attempt,action,s):
        need(self.verify_original_release(pin,role,attempt) and (action,s)==('verify',0) and not self.claimed)
        write_once(self.fd,'DenseTNT-CL1312-B5',dict(attempt=attempt,decision=pin,proof=ident(self.proof),when=time.time_ns()))
        self.claimed=True
        return True
    def verify_bound_evidence(self,k,h,p):
        need(self.claimed and not self.written and k not in self.checked)
        need(self.auth['proposal']==ident(p) and self.proof[k]==h==p[k])
        self.checked.add(k)
        return True
    def private_record(self,pin):
        need(self.claimed and not self.written and ident(self.records[pin])==pin)
        return self.records[pin]
    def accepted_pair(self,p,s):
        need(self.claimed and not self.written and ident(p)==self.proof['three_B4_rebinds'])
        return self.acks[s]
    def record_preconditions_only(self,pin):
        need(self.claimed and not self.written and self.checked==set(self.proof))
        need(self.auth['proposal']==pin and time.time()<self.auth['deadline'])
        result=dict(proposal=pin,decision=self.auth['decision'],attempt=self.auth['attempt'],
                    scope='evidence-only',activated=False,when=time.time_ns())
        write_once(self.fd,'B5-preconditions24',result)
        self.written=True
        need(prior(self.fd,'B5-preconditions24')==result)
        return ident(result)

def evidence(fd,auth,decision,grant,authenticated_pin,review):
    """Trusted caller verifies signed site, roster, prior claims and outside pins before this call."""
    from bridge.anchors22 import validate_family,verify_anchor
    need(ident(grant)==authenticated_pin==decision['original_grant'])
    need(decision['review']==review and auth['decision']==ident(decision))
    need(all(auth[k]==v for k,v in grant.items()))
    need(auth['close']==prior(fd,'B4-accepted24')['close'])
    need(auth['journal']==folder(fd) and auth['attempt']==decision['attempt'])
    need(auth['proposal']==decision['proposal'] and decision['scope']=='evidence-only')
    need(auth['deadline']>time.time() and auth['prior']=='unspent')
    need(not set(os.listdir(fd)).intersection(('DenseTNT-CL1312-B5','B5-preconditions24')))
    proof=dict(auth['external'])
    need(set(proof)==set(EXTERNAL) and proof['owner_source_ruling']==RULING)
    for h in proof.values():pinned(h)
    need(auth['private_chain_ready'] is True and auth['activated'] is False)
    a=prior(fd,'DenseTNT-LAB-A-accepted')
    b=prior(fd,'B4-accepted24')
    need(ident(a)==auth['accepted']==b['accepted'] and ident(b)==auth['B4_accepted'])
    need(ident(prior(fd,'resolution24-once'))==auth['resolution'])
    need(a['summary']['no_hold'] is True and a['summary']['source_exit']==a['summary']['intake_exit']==0)
    d=prior(fd,prefix(B)+'dossier')
    need(ident(d)==decision['dossier']==prior(fd,prefix(B)+'parent')['pin'] and d['accept_pin']==ident(a))
    z=closed(fd,B,None,prior(fd,prefix(B)+'outer20'))
    need(ident(z)==b['exit'] and z['result']==b['close'])
    p=d['plan'];e=d['evidence']
    need(ident(p)==e['plan'] and e['A_close']==a['summary'])
    need(e['originals_retained'] is e['CL1205_retained'] is True)
    need(p['scope']=='unlabelled-inputs-only' and p['basis']==ident(d['basis']))
    old=registered(fd,I,a['summary']['intake_plan'])
    need(ident(old['role-closed',0])==a['summary']['intake_close'])
    need(old['role-closed',0]['seeds']==list(SEEDS))
    new=registered(fd,B,ident(p))
    close=new['B4-close',0]
    need(ident(close)==b['close'] and close['plan']==ident(p) and close['basis']==p['basis'])
    need(close['intakes']==p['intakes'] and close['anchors']==p['anchors'])
    reg=Evidence(fd,proof,auth)
    reg.records[b['close']]=close
    for s in SEEDS:
        k=str(s)
        g=old['intake-verified',s];ack=old['ack-sent',s];rb=new['rebound',s]
        need(ident(g)==p['intakes'][k] and ident(ack)==a['summary']['acks'][k])
        need(ident(rb)==close['ledgers'][k]['readback_sha'] and rb['reference']==p['independent_code'])
        need(rb['order']==d['basis']['order_sha'] and rb['folds']==d['basis']['folds'])
        c=e['closes'][k];anchor=g['source_anchor']
        need(ident(anchor)==c['anchor']==p['anchors'][k] and anchor['checkpoint_sha256']==WEIGHTS[s])
        need(c['family']==p['B1_closes'] and c['B1_build']==c['B2_build']==anchor['build'])
        need(c['B1_readback'] is c['B2_independent'] is True and c['B1_rc']==c['B2_rc']==0)
        need(c['outer_rc']==int(s==SEEDS[0]))
        need(validate_family(anchor['lineage'],c['family'])==c['family'])
        verify_anchor(anchor,s,c['family'])
        seed_record=anchor['lineage']['seeds'][k]
        need(c['B1_receipt']==seed_record['close_result'] and c['outer_exit']==seed_record['outer_exit'])
        need(seed_record['B2_build']==c['B2_build'] and seed_record['exits']==[0,0,0])
        need(ack['intake']==ident(g) and ack['seed']==s and ack['payload']==g['payload'])
        need(ack['footer']==g['footer_sha'] and ack['index']==g['index_sha'] and ack['manifest']==g['manifest_sha'])
        need(rb['seed']==s and rb['intake']==ident(g) and rb['S0_F0_sha']==close['ledgers'][k]['S0_F0_sha'])
        reg.acks[s]=ack
        for item in (g,rb):reg.records[ident(item)]=item
    need(p['B2_close_admin']==ident([e['closes'][k]['B2_admin'] for k in KEYS]))
    need(p['same_build']==ident([e['closes'][k]['B1_build'] for k in KEYS]))
    proof.update(original_retention=p['original_retained'],three_B1_closes=p['B1_closes'],
                 three_B2_private_closes=p['B2_close_admin'],three_B3_intakes=ident(p['intakes']),
                 three_B4_rebinds=b['close'],same_environment=p['same_build'])
    need(auth['evidence']==ident(proof))
    proposal=dict(proof,model='DenseTNT',seeds=list(SEEDS),B1=B1,B2=B2,actions=ACT,index=INDEX)
    need(ident(proposal)==auth['proposal'])
    return downstream.b5(reg,proposal,decision)

grant_bytes,gpin,review=(b'{"B4_accepted": "8260ed29fc4bec5bbef4ab6b57f5db2fd7ab2bc3cb2d4a76acc0edc80f7f1682", "accepted": "d7c4e7417c7d38a842d5ddda7a2de15275a36fb216012d010ee2dec22d6f7bc0", "activated": false, "attempt": "DenseTNT-CL1312-B5", "bundle": "f886c50c271f0161c6764a102183a37c9625c2382b95cab780ffd0d275e39867", "close": "833462aeed08591729e5c69e9acf24d4f847643a73173f5273595022002e3a44", "deadline": 1797564260, "dispatch": "d122b2bd59ac0bd005e3386bb8018a6f473dfa9786bf3196c0da6e73718230dd", "external": {"CL1205_preserved": "6b143d7d9eb0cbc82a2cfb2dca6ebde1e98fa0da1937a070ce7b7e603d72fe4d", "independent_review": "a36e5f4d93f6c8964fc525e406de3eb5833c9e6294b20b92c88902b654fc85ab", "no_outcome_based_selection": "bd2ff27090fe307373d23dc80e9b610658a18d33d0bcf765da11e5c3f3a843f0", "owner_source_ruling": "07e49057beb1ba5c3d6370c167729af02d0a0ae565aa78b88657e63cfe4a8fe3", "positive_control_disposition": "00d86815c58d99ee11cdc23d364669d536017d996e6bd6093399d90475f6a4c8", "reader_code": "de7e319f8eae74f14d1d55deb6d2568902be9be2f687d74f7aa41f1cfeb7fd8a", "same_support_exclusions": "3f26f1b3965eeceb8a58fd880e859e1c5f808b46cacea1bd8bb9c1753b038c4c"}, "external_pin": "31a78c4fb01da12ce1935737f2f195bea8a5fc5ccae1fbb6839ae82ad5784458", "issuer": "01a279ce-2ada-7b43-a86a-dfd5b1985e6f", "operator": "241", "prior": "unspent", "private_chain_ready": true, "private_scope": "B2 a02 administrative closes plus authenticated C18 public-only check and reviewed C19 restricted endpoints. Actual use requires separate activation and E9 or T1 authority.", "scope": "evidence-only", "technical_review": "728c2db51f179c48c8fb7807c275d149f996f42c3e0369775ab027036d42548d"}', '3a4f95888defe7c62954442f208a422365624912332cfc6f17ad8255a9c35951', '728c2db51f179c48c8fb7807c275d149f996f42c3e0369775ab027036d42548d')

import traceback
try:
    run24(json.loads(grant_bytes),gpin,review)
except BaseException as exc:
    print('B5_HOLD',type(exc).__name__,[(Path(t.filename).name,t.name,t.lineno) for t in traceback.extract_tb(exc.__traceback__)])
    raise SystemExit(1)
PY
date -Is

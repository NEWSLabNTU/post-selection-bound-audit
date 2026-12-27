set -eu
umask 077
ulimit -c 0
export CUDA_VISIBLE_DEVICES='' OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 OMP_NUM_THREADS=1
date -Is
/usr/bin/python3 -IB - <<'PY'
"""241-only administrative source selection. No reader, account changes or C relay."""
import os,sys,pwd,socket,stat,time,json,hashlib
from pathlib import Path
J=Path('/home/thsxw/womd_recv_v1/DenseTNT_CL1312_AB')
OWNER24='cef56dcfca4b2cdb87f7f48fe9f0e114656d6c158dec2c9d07009462ed62125c'
REQUEST24='618d2362278b5def271313d58e067619b38c0e3c59490024efe0c9a544c8a036'
LOG97='1164b5fdd2f141abc5b86a9c602c0b1e16122a5d25d9eb8b0b8ed6e26217f55e'
RESULT='0eb54f95902b62e6deb5e55e04e1a64d5412337b00f7c082edaf3363c2993073'
PROPOSAL='229274b1540e4f49517041b34d93b9e5e2a500a8aebbf9b1573344306d68810c'
PROOF='1267714e6334ad3834ab3973e50cd7642db2fe05f57dc164065a2c730805b589'
DECISION='b62bf3e692855d895df74f4771695f7357010b20872473c8ef836ac8f553ce02'
SPENT='d3188c29fbfcadb00baa5eecd70f85759455d6496294fa6243a31b9eb19784b3'
P3='d7c4e7417c7d38a842d5ddda7a2de15275a36fb216012d010ee2dec22d6f7bc0'
P4='8260ed29fc4bec5bbef4ab6b57f5db2fd7ab2bc3cb2d4a76acc0edc80f7f1682'
CLOSE='833462aeed08591729e5c69e9acf24d4f847643a73173f5273595022002e3a44'
DOSSIER='5a5947b854fe95627f5ee48739fdd8384d41174f7893ca046f9dfc163795dbd1'
SRC='06a1d30f78f20a791188cc2063601bb9479197f3345d179095f5965686b64879'
DST='22c1e20ff56b924c2aa373af98b59fabf3cbf2cc6ff0a7328249a6d49ab16a5a'
ACTIVE='DenseTNT-WOMD-unified-B-CL1324'
CLAIM=ACTIVE+'-intent'
def original(fd):
    from registry_ab import prior,folder,A,I,B
    from binding14 import prefix,closed,journal
    from profile13 import need,ident,SEEDS
    from bridge.anchors22 import validate_family,verify_anchor
    from bridge.controller import KEYS
    from bridge.transfer import WEIGHTS
    folder(fd)
    need(os.path.samestat(os.fstat(fd),J.stat()) and J.resolve(strict=True)==J)
    rec=prior(fd,'B5-preconditions24')
    claim=prior(fd,'DenseTNT-CL1312-B5')
    need(ident(rec)==RESULT and ident(claim)==SPENT)
    need(rec['attempt']==claim['attempt']=='DenseTNT-CL1312-B5')
    need(rec['scope']=='evidence-only' and rec['activated'] is False)
    need(rec['decision']==claim['decision']==DECISION and rec['proposal']==PROPOSAL and claim['proof']==PROOF)
    a=prior(fd,'DenseTNT-LAB-A-accepted');b=prior(fd,'B4-accepted24')
    need(ident(a)==P3==b['accepted'] and ident(b)==P4 and b['close']==CLOSE)
    need(a['pins']=={A:SRC,I:DST} and ident(prior(fd,'closed24'))==DST)
    u=a['summary']
    need(u['no_hold'] is True and u['source_exit']==u['intake_exit']==0)
    need(u['acks']==a['source']['acks']==a['intake']['acks'] and set(u['acks'])==set(KEYS))
    need(u['intake_journal']==journal(fd,I))
    d=prior(fd,prefix(B)+'dossier');p=d['plan'];ev=d['evidence']
    need(ident(d)==DOSSIER and d['accept_pin']==P3 and ev['A_close']==u)
    need(ev['CL1205_retained'] is ev['originals_retained'] is True)
    end=closed(fd,B,None,prior(fd,prefix(B)+'outer20'))
    need(ident(end)==b['exit'] and end['result']==CLOSE)
    def body(sub,r,tag,s):
        x=prior(sub,str(s)+'-'+tag)
        need((x['stage'],x['seed'],x['step'])==(r,s,tag))
        need(x['plan']==(u['intake_plan'] if r==I else ident(p)))
        need(x['hash']==ident(x['body']))
        return x['body']
    flags=os.O_RDONLY|os.O_DIRECTORY|os.O_NOFOLLOW
    ii=os.open('DenseTNT-CL1312-'+I,flags,dir_fd=fd)
    bb=os.open('DenseTNT-CL1312-'+B,flags,dir_fd=fd)
    try:
        need(folder(ii)==u['intake_journal'] and folder(bb)==end['journal'])
        z=body(bb,B,'B4-close',0)
        need(ident(z)==CLOSE and z['plan']==ident(p) and z['basis']==p['basis']==ident(d['basis']))
        need(z['intakes']==p['intakes'] and z['anchors']==p['anchors'])
        by_seed={};records={CLOSE:z};acks={}
        for s in SEEDS:
            k=str(s)
            g=body(ii,I,'intake-verified',s);ack=body(ii,I,'ack-sent',s)
            rb=body(bb,B,'rebound',s);entry=z['ledgers'][k]
            c=ev['closes'][k];anchor=g['source_anchor']
            need(ident(ack)==u['acks'][k]==u['transport'][k]['ack'])
            need(ack==dict(seed=s,payload=g['payload'],footer=g['footer_sha'],manifest=g['manifest_sha'],
                           index=g['index_sha'],intake=ident(g)))
            need(ident(g)==p['intakes'][k]==rb['intake'] and rb['seed']==g['seed']==s)
            need(ident(anchor)==p['anchors'][k]==c['anchor'])
            need(c['B1_build']==c['B2_build']==anchor['build'] and c['family']==p['B1_closes'])
            need(c['B1_rc']==c['B2_rc']==0 and c['B1_readback'] is c['B2_independent'] is True)
            validate_family(anchor['lineage'],c['family'])
            verify_anchor(anchor,s,c['family'])
            need(ident(rb)==entry['readback_sha'] and rb['S0_F0_sha']==entry['S0_F0_sha'])
            need(rb['order']==d['basis']['order_sha'] and rb['folds']==d['basis']['folds'])
            need(rb['reference']==p['independent_code'] and entry['checkpoint']==g['checkpoint']==WEIGHTS[s])
            need(entry['accepted']==ident(['DenseTNT',s,g['payload'],WEIGHTS[s],ident(rb)]))
            need(all(entry[n]==g[n] for n in ('payload','file','manifest','manifest_sha','index_sha','footer_sha')))
            by_seed[k]=dict(build=c['B1_build'],B2_admin=c['B2_admin'],B1=c['B1_receipt'],
                            anchor=ident(anchor),intake=ident(g),ack=ident(ack),readback=ident(rb))
            records[ident(g)]=g;acks[s]=ack
    finally:os.close(ii);os.close(bb)
    binding=dict(owner=OWNER24,request=REQUEST24,log97=LOG97,B5=RESULT,spent=SPENT,proposal=PROPOSAL,
                 proof=PROOF,decision=DECISION,B3=P3,B4=P4,close=CLOSE,dossier=DOSSIER,
                 B1_closes=p['B1_closes'],seeds=by_seed,prior_preserved=True)
    return binding,p,d['basis'],z,records,acks

def activate(kit,release,pin):
    assert __debug__ and sys.flags.isolated and sys.dont_write_bytecode
    assert socket.gethostname()=='newslab-server-241' and os.getuid()==os.geteuid()==1000090
    assert pwd.getpwuid(os.getuid()).pw_name=='thsxw' and J.resolve(strict=True)==J
    for n,h in kit.items():
        path=J/n;t=path.lstat()
        assert path.resolve(strict=True)==path and t.st_uid==os.getuid() and stat.S_ISREG(t.st_mode) and t.st_nlink==1
        assert hashlib.sha256(path.read_bytes()).hexdigest()==h
    sys.path[:0]=[str(J),str(J/'code')]
    from profile13 import need,pinned,ident
    from registry_ab import write_once,prior,folder
    need(ident(release)==pin and release['owner']==OWNER24 and release['request']==REQUEST24)
    need(release['scope']=='activation-only' and release['B5']==RESULT and release['proposal']==PROPOSAL)
    pinned(release['review']);pinned(release['bundle'])
    fd=os.open(J,os.O_RDONLY|os.O_DIRECTORY|os.O_NOFOLLOW)
    try:
        chain=original(fd)[0]
        need(time.time()<release['deadline'] and {ACTIVE,CLAIM}.isdisjoint(os.listdir(fd)))
        intent=dict(authorization=pin,binding=ident(chain),journal=folder(fd),when=time.time_ns())
        write_once(fd,CLAIM,intent)
        need(prior(fd,CLAIM)==intent and time.time()<release['deadline'])
        event=dict(binding=chain,authorization=pin,intent=ident(intent),model='DenseTNT',dataset='WOMD',
                   source='unified-B',private=False,scoring=False,when=time.time_ns())
        write_once(fd,ACTIVE,event)
        need(prior(fd,ACTIVE)==event and time.time()<release['deadline'])
        print('ACTIVATED_ONLY',ident(event),ident(chain),ident(intent),RESULT,'private=false scoring=false')
    finally:os.close(fd)

activate({'AB.sha256': 'dc464252458fc69766e3397cb2f4cff56d9eb732f1a60d9e74ccbf35302debd6', 'AB_inputs22.py': 'e0f4db68ef6a8f561d0b12629912867290168413f7d84c4507031c6d5b981292', 'code/binding14.py': '9cfcd079be015ff97795220c03e40fbba371dcc2a4057078064ebce23d3ebaa7', 'code/bridge/admission.py': '82d759cadb365d07d2d09c7d5037902a4354fa6f73319a66690203570a0dfa46', 'code/bridge/anchors22.py': '3557cd679d76de6b6e1f08c8b6f524d5c7f2527f324f6cfa3525b1ff29d0d8b3', 'code/bridge/channel.py': 'aeac180263aadd614aa2b5d3f227f3efcaa9b5630525c3c250ec84f3f29fef89', 'code/bridge/controller.py': '14fc3671093c6df04b74b88115990542005daeca1358e4cf802bc67863e9b0c3', 'code/bridge/downstream.py': 'deb77c63bf49c364a755ec4d510fdfe2190b64ccbdc510695a9db9765b3900b5', 'code/bridge/lineage22.py': '299398b0c25b1a2fb08f7cc42291fe8f2e505da0897acb77821586bb70242472', 'code/bridge/open22.py': '4753c0f470f4b8aedddfc33b8545934dcf6e3d7ca24742368791e419e2a3149d', 'code/bridge/origin.py': '2873e3a08ccb307328e2b990359eb58d81da197db349fa3c692d9153d8d01cdc', 'code/bridge/origin23.py': '4826b66c027907d26ef7bb26ac709af82f455d1596e3070c7df6647cc0745276', 'code/bridge/plan07.py': 'c632f934654941521dd3d8ba9ffeac75cffaeb92bf567501da73d164a97fcd59', 'code/bridge/reader.py': 'ec58a42e842a779864bcb555623e467d5ec3ad5befd86d060495182b99f5e277', 'code/bridge/routes.py': '8a381b48b0247744ca58ea540821832af25b4cdc05c60e15caba1e43f42c4614', 'code/bridge/source22.py': 'cc97a152a1452ad7185150053150ef6f2e57b68b2476e9023abd9241a3dc9b71', 'code/bridge/transfer.py': 'c6f495a0544599765f84f6566cd7a3ea15f15c0362549d9ce944a3e08b9e15d4', 'code/capacity_ab.py': 'beef9335b30356e96ff9678ce1bdef90dc8cd9ad0623b6b19d85f2929a6cd34d', 'code/cl1306_keyan10/dense/b12.py': '77782cd9c89bc153ab6e7001336997184daa9f86c966315fb1a6b7dc45992411', 'code/cl1306_keyan10/dense/b3.py': 'bbbc584f310ec84c2f025b97e9f5d1b8d4a40c9bb3b30f402e211c5a734d0878', 'code/cl1306_keyan10/dense/receive.py': '853657b23a442e9c8e44accf237057177c944f708aad89343103764a6a77c649', 'code/cl1306_keyan10/dense/storage.py': '6e2fa831e03899bc2ac5ee53cb49c222f12d961cf3cc83685a300a9f6cd536c8', 'code/cl1306_keyan10/dense/stream.py': 'd62f44af4ae979e129f93975d45523364a1d1f66a58995907a180e4d7a50d666', 'code/dense_drive.py': '45fb2e3ad09c573c60ccde3b24ea9bc5cc0ded7241dfce24c220aaed2025cccf', 'code/entry_ab.py': '285d79b3f3dcab6d677ca0f28ac0d724a2d50e1d45223771d245a06e39b261cc', 'code/operator_ab.py': '59b35df75e7211dbc97c084b7d82c5a30a2749a9728add1fa79e90156dc11850', 'code/pair_admin.py': '6623965e790a04c4dc97a8d3558da4b0df88bcad2905030cea54c2468afc3a74', 'code/parent14.py': '996205095f028398ef984d3320423db53b97d53144caad49379a70071994607a', 'code/primitives.py': 'dc1d4e3e00c6c16630af6f109266d9063ad707f03efe3262d1db48801ecf7bbb', 'code/profile13.py': '7e2a62c21d3559ee6a1bf79651bfa61d341d7b6cfcf745dff5cdf6e67812e2e7', 'code/r9_input.py': 'f1f19dbf0a33db89cd7f1d5eeb80161b122938149b7c5f2b7e4d281552782bb1', 'code/registry_ab.py': '6dc180509351f897b320e4c61f011b11602f27858684b83b1cb25032ad3f285c', 'code/sealed.py': 'f980ac9584bff4c93a1bb6a5872a42f582503f3c6681aa747589ec10766edf93', 'code/shared_actions.py': '36419fc0410243d129e1d4e4256e21ac088d70d78f62f9b28cf83f298ec7ab1a', 'code/site_parent.py': '8f51f7cd34c4073757eed7ae18b169c1cf2e4b5d31fe82ebe45e94b52ac09df7', 'code/vault.py': '77861ee14def26a0a3111f4598248f4af94592f70d7134edeecebd1ed23f56e1', 'entry24.py': '3e140845d7cff35f3100ce026040c6190499059e07e641bfc909bd0acc4082c9', 'producer24.py': '7242eda45994d4294153e4e87331638d7701b1af53291f77806ea5ff301233ac', 'site22.py': 'ab58f49469f51700a13235503ed41d339db9be2d34b32249fa9858b7fa6f3f04'},json.loads(b'{"B5": "0eb54f95902b62e6deb5e55e04e1a64d5412337b00f7c082edaf3363c2993073", "bundle": "f20e63f9e82ae956b2b4a8945dbee3c21d87fc0d96742ddc2472791dbb1407b5", "deadline": 1797566727, "owner": "cef56dcfca4b2cdb87f7f48fe9f0e114656d6c158dec2c9d07009462ed62125c", "proposal": "229274b1540e4f49517041b34d93b9e5e2a500a8aebbf9b1573344306d68810c", "request": "618d2362278b5def271313d58e067619b38c0e3c59490024efe0c9a544c8a036", "review": "1783012d7bc62a38b8b63fa11f7a35176922efa059f95be3a376726e361b1ea7", "scope": "activation-only"}'),'b2a62fcee9582f596471106ff85b8ff41f194cbc86d18212bb87b6529d1700c8')
PY
date -Is

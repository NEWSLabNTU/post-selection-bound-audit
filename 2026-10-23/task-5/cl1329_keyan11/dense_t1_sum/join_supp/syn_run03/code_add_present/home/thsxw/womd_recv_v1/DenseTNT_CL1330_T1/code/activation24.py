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

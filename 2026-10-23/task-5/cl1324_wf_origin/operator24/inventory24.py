"""Static source bindings and resource planning from existing public records only."""
import ast,datetime,hashlib,json
from pathlib import Path
HERE=Path(__file__).resolve().parent
D=HERE.parent
T=D.parent
P7=T/'cl992_wayformer_womd_training_package/s3_exec/p6_p7_cl1020/records'
def need(x):
    if not x:raise ValueError('preserve')
def get(p,want):
    b=p.read_bytes()
    got=hashlib.sha256(b).hexdigest()
    print(p.relative_to(T),want,got,file=out)
    need(want==got)
    return b
with (HERE/'EVIDENCE.txt').open('x',encoding='utf8') as out:
    print(datetime.datetime.now().astimezone().isoformat(),'python -I -B cl1324_wf_origin/operator24/inventory24.py',file=out)
    print('Local non-consuming source and receipt inspection. Paths relative to T5. Expected observed SHA256.',file=out)
    N=T/'cl_mainline_next_after1323_20261218'
    get(N/'NEXT_KEYAN10_AFTER_CL1323.md','d122b2bd59ac0bd005e3386bb8018a6f473dfa9786bf3196c0da6e73718230dd')
    get(N/'CLAIMS_NEXT_KEYAN10_AFTER_CL1323.txt','132b0d64ef545adc769ca434572afc538ea42da6f2d61ab2c22490097ff963cc')
    K=T/'cl1324_keyan10'
    get(K/'PC_OFF_241.txt','cb79ea61a8992450516029dbb4a0a6e56de596f2575812879d4b742a41e53d49')
    get(K/'work/rhp10_24.txt','95c5959c615d288846e43145f4c24b84355971516a444ab602b7c3804af7dfe9')
    ast.parse(get(K/'hp/event241.py','a5b34407abb5645df633c70458101667fb0ba4777b92e644620a2bda966ce54b'))
    ast.parse(get(HERE/'wf_parent24.py','022f539a4b025db049f9799b3591869c4ae0114a54250e447126664be54ec7d1'))
    p=json.loads(get(D/'cold24/prepared_9691.json','2956760debc5e922077720e9fe27b5f38a349116714d41b2c5051601cc25b7e0'))
    need(p['issued'] is False and p['manifest']=='ada8ae62927a476b2893e9330c3920c449c2e9fe515e4c707ada18cf4e240976')
    m=json.loads(get(D/'MANIFEST.json',p['manifest']))
    for n in ('hook24','control24','issuer24','site24','event23','server23'):
        folder=D if n.endswith('24') else T/'cl1323_wf_origin'
        get(folder/(n+'.py'),m['wf24/'+n+'.py'])
    O=T/'cl1314_wfo/entry'
    q=json.loads(get(O/'FILES.json','1b34aed14ec80fe887a1ed63cb9af2860e5c0913ed2cf07f66c6963004422b5f'))
    for k in ('wayformer/archive.py','wayformer/order.py','wayformer/sources.py','wfledger/ledger.py','wfledger/storage.py','wfledger/history.py','wfledger/adapter.py','run.py','parent.py'):
        get(O/k,q[k])
    get(T/'cl1307_keyan10/REQUEST_NEXT_CL1307_r2.md','ba82e97697462e4a6b6ec67d5a80c1189f63e4cf8095c46816e19954826839ec')
    get(T/'cl1306_keyan10/APPLICATIONS_CL1306_r2.md','14bef71e2570765a37fc8279ea17eaf363b4a718ec1ccb6da63b9f18f9d2c98e')
    b=json.loads(get(T/'cl1307_wfo_a01/REVIEW.json','373cccd52b2ce0be8c09fa78951852826b6ea59def50a5241980b49c5c67ff8b'))['budget']
    get(T/'cl1323_wf_origin/HANDOFF23.txt','5398246ffbb47500d265d98836be6f7f05e72939e265ae8c3f59c8e3f95d41a8')
    a=get(P7/'HOME_DISK_NUMBERS_CL1166.txt','6e0937574ed1807cc4de199cf615cf5f88e062dd4f5798d93811f3ea62b7a72a')
    get(P7/'LOOK_REHEARSAL_03_AND_HOME_DISK_241.txt','6bcb0a08c3d92bd0d0de5d9766a374a29fb54ae6d8b1a98da204870cb808ff4d')
    need(b'103.9 ms' in a and b'94 MB/s' in a)
    windows=3*5858
    row=(6*60*5+6)*4+2
    need(b['net_B']==3*148468*row and b['disk_reserve_B']==10*2**30 and b['inode_reserve']==18000)
    r=p['site']['resources']
    print('Measured #9691:',r,p['site']['gpu'],file=out)
    print('Original planning only (historic build identifiers excluded):',b,file=out)
    # Six serial clean passes. Count all F rows even if some empty windows need no F read.
    f=6*3150786*row
    road=6*5858*384*30*(29*4+1)
    read=f+road+b['net_B']
    print('net forward proxy seconds',3600*b['gpu_hour_proxy'],'F raw B',f,'map fp32+mask proxy B',road,
          'O read B',b['net_B'],'partial read B',read,'94 MB/s proxy sec',read/94000000,
          'separate 4MB sync proxy mean sec',windows*.1039,'P95 per file scenario sec',windows*.205,file=out)
    print('Planning seconds, not guarantee: load 360, forward 1320, CPU reread 900, IO 4320, handover 300 =',
          360+1320+900+4320+300,'higher IO 6120 total',360+1320+900+6120+300,file=out)
    print('One F row-index allowance B',3150786*1536,'one O key allowance B',148468*4096,
          'proposed 16 GiB + 8 GiB margin: require other_ram strictly below B',r['memory']-24*2**30,
          'other_disk at most B',r['disk']-b['disk_reserve_B'],'other_inodes at most',r['inodes']-b['inode_reserve'],
          'fd room after proposed 128',r['fd_room']-128,file=out)
    print('No live budget, readiness, authority, registration, execution or independent review.',file=out)

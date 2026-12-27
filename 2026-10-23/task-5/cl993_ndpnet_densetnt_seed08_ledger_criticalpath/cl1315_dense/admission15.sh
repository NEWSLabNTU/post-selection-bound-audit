set -eu
date -Is
/usr/bin/python3 -IBS - <<'PY'
"""One pass over the B1 administrative ticket and named administrative phase receipts.
No controller import, directory walk, private log, study input, window file, product or B2 ticket."""
import os,socket,pwd,stat,json,re,hashlib,sys,datetime
from pathlib import Path
def need(x):
    if not x:raise ValueError('administrative identity hold')
def h(b):return hashlib.sha256(b).hexdigest()
def pin(v):return type(v)==str and bool(re.fullmatch('[0-9a-f]{64}',v)) and len(set(v))>1
def read(p,expected=None):
    st=p.lstat()
    need(p.resolve(strict=True)==p and st.st_uid==os.getuid() and st.st_nlink==1 and stat.S_ISREG(st.st_mode))
    need(stat.S_IMODE(st.st_mode)==0o600 and 0<st.st_size<=1048576)
    with os.fdopen(os.open(p,os.O_RDONLY|os.O_NOFOLLOW),'rb') as f:
        data=f.read(st.st_size+1)
        need(os.path.samestat(os.fstat(f.fileno()),st) and len(data)==st.st_size)
    need(expected is None or h(data)==expected)
    return data
def doc(p,expected=None):return json.loads(read(p,expected))
def safely(fn):
    try:fn()
    except Exception as e:
        print('HOLD',type(e).__name__,sys.exc_info()[2].tb_lineno,flush=True)
        raise SystemExit(1)
A=Path('/home/thsxw/dense_B1_cl1306')
V=Path('/mnt/renegade/thsxw')
R=V/'dense_B1_cl1306'
B=V/'cl1148_ctrain/dense_B2_cl1306_a02'
M1='0ff830ded961471952a148495457f842ded9479114652290241253afd2f2df03'
M2='3f711cce5d42799ef3b476b409df953bbf663973d644af6613a0436c4ab664b0'
REV='f94750d43a691acc692213555508a001a49ad3037659ee48b6ce24770c64fd04'
OWNER='b24cf9247928eaad8b6341e24e3c1d9f8fec8171f1a439c47022777cbb0e65e5'
REQ='ba82e97697462e4a6b6ec67d5a80c1189f63e4cf8095c46816e19954826839ec'
CLAIM='1412aca1fed041ae1fe40b8029863bcf222bec63a224334782c004237e92abb0'
SRC='51dccb6d2ed55f6a5de2d408b60d095509d44a4ae53be96b9bc42a9fa4e997b6'
EXPECT={'globals': 'b9ff4bbdfcf0d39942050c45c84f74d787898466158c007979bed07205e2480f', 'decoder': 'e51830e628c73fac020f81a26636379f6be38b746c68bae4d23f10310c2ba589', 'lib': '54f688e19c21c380c8d642a60400e2e4a44099d1d818387a3efcfbcb7e42fb49', 'vectornet': '7fa94037aa2226fcb83f60705bdf47a920e1f166c7be63cd34061bfbbbab26eb', 'structs': 'b08e25ee3a3edcc0d3b8a19cc2c3b8fd59459fc87c6fa78accda77f07fbd26a7', 'utils': 'a0ea9e5e252b1071388a568f0d97a06981cc7642da7209d27bf9695d4ca122b9', 'utils_cython': 'ed24a156c39f6b7a81c09a9a74cb7a9c2a39ed6d9548b6f220484c10fb9178e3', 'scenario_to_m2i': 'c6be75c165b4528ee1b4057859c80516c4fce2c5fbf8b846b4a46f2f02bd2355', 'womd_dense': '77f905febf05b0177768947ec8f65589b4f52d4225e3369ca747b424a6abda09', 'registered_pool': '220140f68e0d6c9dc9618ba8f63e5de3ba405df27945fce26118634e37b6a04a', 'shared_actions': '36419fc0410243d129e1d4e4256e21ac088d70d78f62f9b28cf83f298ec7ab1a', 'womd_roster': 'b46d21d9cb7b74051b8b768170430544a74023842fb31643733f164baa663761'}
DEVICES = ('GPU-24d17003-cd42-7adc-fa80-2da689e6f151', 'GPU-911e7491-9515-5b40-860a-2a3e24c60be8')
WEIGHTS = {20261006: '3483cbf8639bfbacfd0acde5fe226f5d241a386bb371cdb0ea5c3004bc0a97ce', 20261007: '9835d5fcee321f277b0b3d1989c724b3bb51f1bb28b5fc961be7edc52178a156', 20261008: '205d819a7d18e8fcd91ff32821af4c37b4dac5b77dd66573f994086072293d0d'}
ENTRY = 'b0364fad81ce9bbd583f92cdbfef07aebac874859c0e074f7c3ee6314266d461'
GENERATOR = '36419fc0410243d129e1d4e4256e21ac088d70d78f62f9b28cf83f298ec7ab1a'
PYTHON='/home/thsxw/cl820/cl823/venv/bin/python'
SEEDS=[20261006,20261007,20261008]
TOTAL=['5a3014f241ab744c7b791de003f60cda0a0b89053318113fab32ab11343c889f','4cee56629d3c57eb2059b380ae6c3d94d27a4e79551ed30039022d751918f93d','fd6381042a9a05101cac464242d106acf78ab1bd3dffcf6300479f735ab0f089']
def audit():
    need(socket.gethostname()=='newslab-118-server' and pwd.getpwuid(os.getuid()).pw_name=='thsxw')
    args=read(A/'issue-initial/arguments','e33353dc9183b3a29f549bade952bb91ad9c30c187a465b94870ac9d52a71bc0').decode().splitlines()
    need(args[:4]==['160898','B1','initial',M1] and len(args)==5 and pin(args[4]))
    th=args[4]
    argv=['/bin/bash',str(A/'package/issue.sh'),'B1','initial',M1,th]
    command=h(b''.join(os.fsencode(x)+b'\0' for x in argv))
    need(command=='4ebb1d6d8e654cc481b3810797a8ba3c1ffcd346f831219de70e333230933cf4')
    s=doc(A/'all/start','be8b3c41f5d3afe5e15c58459fd44eb870af7d93223271688ab766a8439f6c40')
    need(s['manifest']==M1 and s['ticket']==th and s['seeds']==SEEDS and s['pid']==160913 and s['interpreter']==PYTHON)
    t=doc(A/(th+'.json'),th)
    need(t['id']=='DT-B1-CL1307-a01' and t['manifest']==M1 and t['wave']==SEEDS)
    need(s['roots']==t['roots']==[[p.stat().st_dev,p.stat().st_ino] for p in (A,R)])
    need((t['owner'],t['request'],t['claims'])==(OWNER,REQ,CLAIM))
    need(pin(t['registry']))
    print('B1 argument/start/ticket/manifest/roots/authority match',True,'reservation_digest_reference',t['registry'],flush=True)
    print('review_CL1308',t['review']==REV,'review_receipt',t['review']=='2c9104e120357da77d7601e3854330749ed3a2246acdda2c78cf6988d26cac51',
          'administrative_pin_shapes',all(pin(t[k]) for k in ('review','admission','quota_evidence','no_prior','evidence','python','torch_C')),
          'subset_log',t['joblog']=='b5e7685bd63419b1da24e88f4bb826c24c6247c65f59544d48084abe16029ee6',
          'totals',t['totals']==dict(zip(map(str,SEEDS),TOTAL)),'in_time',datetime.datetime.fromisoformat(s['at']).timestamp()<=t['deadline'],
          'released',t.get('released') is True,flush=True)
    need(type(t['training_done']) is bool)
    future=[0,0 if t['training_done'] else 896234890]
    leave=[30000000000,15000000000]
    last=[51691831296,44359553024]
    need(len(t['budgets'])==len(t['used'])==2)
    n=3*5845*3299254
    print('wave_rounded_overhead_B',sum(t['used'])-n,'training_reserve_already_removed',t['training_done'],flush=True)
    for i,b in enumerate(t['budgets']):
        u=t['used'][i]
        g=b['granule']
        free=min(t['available'][i],t['quota'][i])
        floor=leave[i]+future[i]
        aux=t['scratch'][i]+t['index'][i]
        budget=(g==t['block'][i]==4096 and b['free']==free and b['leave']==leave[i] and b['training']==future[i]
                and b['scratch']==t['scratch'][i] and b['manifests']==t['index'][i] and t['floor'][i]==floor
                and t['inode_floor'][i]>0 and aux>=512000000 and u>0 and u%(3*g)==0)
        print('disk',i,'original_budget_fields',budget,'issue_headroom_B',free-floor-aux-u,
              '17h35_lower_slack_before_landed_credit_B',last[i]-floor-aux-u,
              '17h35_vs_issue_free_delta_B',last[i]-free,flush=True)
    # The B2 branch reads only fixed build/precision observation summaries, never a B2 ticket, result or product.
    expected_precision=[1,'highest',False,False,False,*t['determinism'],False,'torch.float32']
    hashes={}
    libraries={}
    for domain,root,manifest,supervisor,src in [('B1',A,M1,160913,'/home/thsxw/dense_n1zero118_20261213/sources'),
                                             ('B2',B,M2,3565417,'/home/thsxw/ndpnet_densetnt_dense_linux_20261202/run03')]:
        for seed in SEEDS:
            for lane in ([0,1] if domain=='B1' else [0]):
                path=root/'all'/f'{seed}.{lane}'
                if not (path/'actual').is_file():
                    print(domain,seed,lane,'actual_unavailable')
                    continue
                meta=doc(path/'spawn')
                need(meta['parent']==supervisor and meta['manifest']==manifest and meta['card']==DEVICES[lane])
                if domain=='B1':need(meta['ticket']==th)
                else:need(h(meta['ticket'].encode())=='215361bb454740cdea5e3f36782b2aa23766481159f4783435f0365f2f6da1db')
                need(doc(path/'entered')['meta']==meta)
                for event in ('actual','end'):
                    if not (path/event).is_file():continue
                    y=doc(path/event)
                    need(y['phase']==event and y['pid']==meta['pid'] and y['uuid']==meta['card'])
                    build=y['build']
                    const=(build['dd01']==ENTRY and build['generator']==GENERATOR and build['sources']==SRC and build['weight']==WEIGHTS[seed])
                    profile=(build['exe']==t['python'] and all(build[k]==t[k] for k in ('numpy','torch','cuda','cudnn','torch_C')))
                    mods=build['modules']
                    origins=y['origins']
                    modok=(set(mods)==set(origins) and len(mods)==len(EXPECT) and {k.split('.')[-1]:v for k,v in mods.items()}==EXPECT
                           and all(origins[k][1]==v and origins[k][0].startswith((str(root/'package/entry') if k in ('shared_actions','registered_pool','womd_roster') else src)+'/') for k,v in mods.items()))
                    digest=h(json.dumps(build,sort_keys=True,allow_nan=False,separators=(',',':')).encode())
                    key=(domain,seed,lane,event)
                    hashes[key]=digest
                    libraries[key]=set(y['loaded'])
                    print(*key,'build_identity',digest,'dd01_gen_sources_weight',const,'runtime',profile,'modules',modok,'precision',y['precision']==expected_precision,'mapped_count',len(libraries[key]),flush=True)
    for seed in SEEDS:
        b=('B2',seed,0,'actual')
        if b not in hashes:continue
        print('B2 actual_end_same_build',seed,hashes[b]==hashes.get(('B2',seed,0,'end')))
        for lane in (0,1):
            a=('B1',seed,lane,'actual')
            if a not in hashes:continue
            print('cross_host_same_118',seed,lane,'build_match',hashes[a]==hashes[b],
                  'raw_path_set_equal',libraries[a]==libraries[b],
                  'paths_only_B1',len(libraries[a]-libraries[b]),'paths_only_B2',len(libraries[b]-libraries[a]),flush=True)
safely(audit)
PY
date -Is

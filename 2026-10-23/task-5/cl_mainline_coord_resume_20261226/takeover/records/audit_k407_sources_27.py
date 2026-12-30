# Administrative signatures and source lines only. No program is imported.
from pathlib import Path
import hashlib,sys,json
def sha(b):return hashlib.sha256(b).hexdigest()
def check(k,a,b):
    print(k,'observed',a,'expected',b)
    if a!=b:raise SystemExit(2)
def own():return sha(Path(__file__).read_bytes())
check('before',own(),sys.argv[1])
pins={"13":["cl_mainline_coord_resume_20261226\\takeover\\OWNER_1308_20261226.txt","e34f0cf9e8b47067a833482453165a66d11e18ac4a7a7d80835c97f396405a0c"],"27":["cl_mainline_operations_20261222\\REVIEW_RELEASE_07.tsv","36fc431684cd438b7fb9f5c3fb77fdb5952229055c80b4f627df288c56577c6b"],"1800":["cl635_skills_release_active\\DISPATCH_CHECK_DISCIPLINE_v4.md","32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd"],"2042":["cl829_mtr_formal_training_entry\\exec\\eval_4090_118_20261212\\tools\\run118.py","93539e52c6ca30c27ad929c420a6a795622567e7ae5ccc0c633a513a4d710bf6"],"2043":["cl820_labdrive_loader\\exec\\transport.py","4edd621460af459f5a0dbcfcf5eb1165a157e349ba0de125947b57847c1ebab3"],"2048":["cl776_server118_survey\\exec\\records\\known_hosts_118_ed25519","af585a1cdaf3b98cfc8cd2eba35fdcb27fd9161725763d5a09834f2ec3426ddb"],"2191":["cl_mainline_coord_resume_20261226\\takeover\\records\\owner_vram27.json","347c01cb5b278549abc4bcb532bde2b871c06510007b59b7269a71d7e97d10bd"],"2192":["cl_mainline_coord_resume_20261226\\takeover\\RESOURCE_RULE_VRAM_20261227.md","e87c9f384685e6c5726134c8d26045d51f2b19fb915a09e065db61658762c620"],"2193":["cl_mainline_coord_resume_20261226\\takeover\\CLAIMS_RESOURCE_RULE_VRAM_20261227.txt","7b14c36ca3dd3a808afb270eceb017f18a38d692d038d0c731b75096c66f512e"],"2400":["cl_mainline_second_use_20261226\\NOTE_TO_COORDINATOR_MTR_NUPLAN_TWO_CHECKS_20261227.md","329dceab3340a7a3b285ff2b3b125e73f320325ab9f5b7e4308f23b8b7b47595"],"2401":["cl_mainline_second_use_20261226\\CLAIMS_NOTE_TO_COORDINATOR_MTR_NUPLAN_TWO_CHECKS_20261227.txt","89bc7d5c3f6f40458413b6b58d0ba1ebb0957a3f22bb7b50dbe715bbe92e3d96"],"2402":["cl_mainline_coord_resume_20261226\\takeover\\records\\owner_two118_27.json","eb5e4193b3e2fcdad1c4c26efe71e26eb3e5f79c293198e47906a192386b2bc1"],"2420":["cl_mainline_coord_resume_20261226\\takeover\\PREP_NUPLAN_118_K407_CHECK08_20261227.md","de77e515a93a8f560cc603f5ff7dfccb8b9eff71b558d0a28cb3ea4c8151f900"],"2421":["cl_mainline_coord_resume_20261226\\takeover\\CLAIMS_PREP_NUPLAN_118_K407_CHECK08_20261227.txt","b7c87f8fc77e382976f8a15e0d9efb3ff7930205ae6342a56809f02b7edb9446"],"2422":["cl829_mtr_formal_training_entry\\exec\\cl1330_nuplan_pc_20261222\\resource07\\ledger_4090_s07_pc.py","9a565d5a47d2df677bbb09a79443405e42882cbbb2b89d489573889ca4decd79"],"2423":["cl1332_mtr_nuplan_118\\jobs_w2\\gpu1_formal_off_s07.json","3a2b80f1a2a025908b222d937fbf3966d8acfa70aaf8cdc53367c6bdd1abe51f"],"2424":["cl829_mtr_formal_training_entry\\exec\\cl1330_nuplan_pc_20261222\\s07\\prod_r1\\jobs\\checks_gpu1_s07\\gpu1_cert_off_s07.json","25e295fc43458347431c3b67a74c24a7a7baa26deee12978760303f16c2da276"],"2425":["cl829_mtr_formal_training_entry\\exec\\cl1330_nuplan_pc_20261222\\s07\\prod_r1\\payload\\EVAL_07_118_GPU1.json","48863c3405bfa6a95b3406439d4122aa87b2d1d98ecc82e65ac855fec31672c2"],"2426":["cl1332_mtr_nuplan_118\\exec\\s08_seed\\tools\\judge_k4.py","87bacccb81a75feab38d727ad2a9dc3960564b38c62d6b086296f3d9c30ba7d0"],"2428":["cl1332_mtr_nuplan_118\\exec\\kit08\\make_seed_r5.py","05559cb63eed9fb20eed5110f03339410526660e38d63336ed1fe27cf2665299"],"2434":["cl829_mtr_formal_training_entry\\exec\\eval_4090_production_20261212\\tools\\compare_ledgers.py","8d20eafa65ae0f46eaa4f262df420dcb50429e61ab47493ac48dcec598538a0d"],"2435":["cl829_mtr_formal_training_entry\\exec\\eval_4090_118_20261212\\records\\s07_checks_wait_02.txt","465943cd853a0abc591c2ec62ed077480ef16294d7e3c38bc496dd6fb895e89a"],"2442":["cl1332_mtr_nuplan_118\\exec\\s08_seed\\jobs\\gpu0_formal_off_s08.json","d46f200ae733bb7f417d01bf66bcedc2695c55adb113ec6522b037ccfb294b5d"],"2443":["cl1332_mtr_nuplan_118\\exec\\s08_seed\\jobs\\gpu0_cert_off_s08.json","7c3e1f01e59431e6acd47cf7bad8f16619422026636a4e68524817b043561d21"],"2444":["cl_mainline_coord_resume_20261226\\takeover\\records\\audit_k407_history_27.py","b8ba1f622aabcb77ce0d25b968390ec7ccfa630c8b348598f84b7008cbd59f1e"],"2445":["cl_mainline_coord_resume_20261226\\takeover\\records\\audit_k407_history_27.txt","b62cdfdb6747eac437456e6ab92b38fb87ef7192e4279ef6a321dbb8ca1af6cf"],"2453":["cl_mainline_coord_resume_20261226\\takeover\\RESOLVE_NUPLAN_118_PC_PATH_20261227.md","5861250ef4ffcbd2e2adfbb701f207df840608c7ca1e820f05d16290cf71d263"],"2454":["cl_mainline_coord_resume_20261226\\takeover\\CLAIMS_RESOLVE_NUPLAN_118_PC_PATH_20261227.txt","cfff7be40ced72c933a02464cf10dc78ff0a195e69b610c4747bd8eddb9b70e0"],"2475":["cl1332_mtr_nuplan_118\\prep07_08_20261227_pc02\\k407.py","b8debaceb2da0fd99a2600a4b1dc3ef531e3531a29817cf80de361b742b736ab"],"2476":["cl1332_mtr_nuplan_118\\prep07_08_20261227_pc02\\requests07\\K407_C01.pins.json","30cf8b02fef902bef2d740872b78cce822565cd2ac7a55d70c7388070067824d"],"2477":["cl1332_mtr_nuplan_118\\prep07_08_20261227_pc02\\requests07\\K407_C01.json","703ae5cce2da426cf8c9c383ddbe541c4baf6c4a2673647e81e340742c2f6aae"],"2478":["cl1332_mtr_nuplan_118\\prep07_08_20261227_pc02\\requests07\\ledger_4090_s07_g0.py","3e3bd0f782fd14b8d1d900d4a269d001fd48cc7fcb0bbbd7df892c0d9f94503a"],"2479":["cl1332_mtr_nuplan_118\\prep07_08_20261227_pc02\\requests07\\EVAL_07_118_GPU0.json","7a4d21b67dc07c44c8986a7dab251df167185327932cd348c73c97020cc01315"],"2480":["cl_mainline_coord_resume_20261226\\takeover\\records\\audit_k407_text_27.py","baf3e638f493a1371a2c367a3bc91ac6aba75714af7aada24c980297d9315387"],"2481":["cl_mainline_coord_resume_20261226\\takeover\\records\\audit_k407_text_27.txt","d3492586407c7592a8281a11960e6645dfe7b2f24d29110f30e864e1dd6fea86"],"2485":["cl_mainline_coord_resume_20261226\\takeover\\RESOLVE_K407_PACKAGE_TEXT_20261227_r2.md","e25fa9ae5c473033c68a2388e4281a505a3309a711a329357c78b328d0812c58"],"2486":["cl_mainline_coord_resume_20261226\\takeover\\CLAIMS_RESOLVE_K407_PACKAGE_TEXT_20261227_r2.txt","2921626a44147f75d002f01925c957413d5757e047b8d1d95995a637b3786fe0"],"2487":["cl829_mtr_formal_training_entry\\exec\\cl1330_nuplan_pc_20261222\\a1_rebind_01\\replacement\\payload\\WEIGHTS_07_E40.json","8814d9ceda863e6bce8ae9757c29e671e9d9df0dd879a4382967982e95c82fe7"],"2488":["cl829_mtr_formal_training_entry\\exec\\cl1330_nuplan_pc_20261222\\a1_rebind_01\\replacement\\payload\\A1_DERIVED_FROM_06_SEED07.json","b45874cd1a51206ffdc769c25e7d46f7427597ebc25401da403c6c41581edffb"],"2489":["cl829_mtr_formal_training_entry\\exec\\eval_4090_118_20261212\\tools\\formal_model_118.py","643911881d12fe6d7840a05fc8044d4d9af6f3f42edd86802ddf1d3910093192"],"2490":["cl1332_mtr_nuplan_118\\exec\\s07_r1\\tools\\chain_checks_s07.sh","2f21cb0da4d866b1a9daad5b11a357b4cc76980f74d08c77363366febac4c928"],"2491":["cl1332_mtr_nuplan_118\\prep07_08_20261227_pc02\\requests07\\K407_F01.sh","c2bc780db321ae9aa370765bd8e7b1e43287f06928781d9787e76af7576ae51b"],"2492":["cl1332_mtr_nuplan_118\\prep07_08_20261227_pc02\\requests07\\K407_F01.json","aafd67df32838b1b0ee61c7447215bc38e06ed301bad9011e50bd2dda6d1f006"],"2493":["cl1332_mtr_nuplan_118\\prep07_08_20261227_pc02\\requests07\\K407_F01.pins.json","1f5c20325c6c8d58a018d87f855f9056a386cfb9655fb9afb5364a1940a6c4f8"],"2494":["cl1332_mtr_nuplan_118\\prep07_08_20261227_pc03\\requests07\\K407_C01.sh","077b3599c85aa95500848707767c0783a34d3f37a6875ecc6af368bf6bb365ff"],"2495":["cl1332_mtr_nuplan_118\\prep07_08_20261227_pc03\\pack07_text.py","247be2055afaf4e3212258e752ddc090413540cfa05821fe57f29c895fa1b2d6"],"2496":["cl1332_mtr_nuplan_118\\prep07_08_20261227_pc03\\PLAN_TRANSPORT07.txt","3cbf5dbf318244ce345d3fed322caffa70333a8c8fbc4f3c65917f2e9a29c571"],"2497":["cl1332_mtr_nuplan_118\\prep07_08_20261227_pc03\\records\\pack07_text.txt","ad4dbc7ae5815d3f4c9ccbc5ae2adb3c99b7eb722809d838041b37d0913712b0"],"2498":["cl1332_mtr_nuplan_118\\prep07_08_20261227_pc03\\requests07\\DIFF07.txt","0447d1b473066ec9008ed57305d4c32b118b39108bd3b71407ca89d3aa044520"],"2499":["cl1332_mtr_nuplan_118\\prep07_08_20261227_pc03\\requests07\\PACK_CHANGE.diff","3682848269b5fa08e9ab9843985f20cde10f562b457ea42aa8fd8008d9dff195"]}
buf={}
for i,(f,h) in pins.items():
    b=Path(f).read_bytes()
    check(i,sha(b),h)
    buf[int(i)]=b
def lines(k):
    return buf[k].decode('utf-8-sig').strip().splitlines()
def rc(k):
    s=lines(k+1)
    check('receipt:'+str(k),s[1].split()[-1],pins[str(k)][1])
    check('result:'+str(k),s[-2:],['flags: 0','RESULT: PASS'])
def mark(i,l,term):
    check(str(i)+':'+str(l)+' '+term,term in buf[i].decode('utf-8-sig').splitlines()[l-1],True)

import ast,base64,zlib,re
for i in (2192,2400,2420,2453,2485):rc(i)
def obj(i):return json.loads(buf[i])
deny=re.compile(lines(2042)[19].split('r"',1)[1].rsplit('"',1)[0])
g0=obj(2442)['gpu_uuid']
g1=obj(2423)['gpu_uuid']
check('both target devices',g0,obj(2443)['gpu_uuid'])
check('cfg',buf[2479]==buf[2425].replace(g1.encode(),g0.encode()),True)
check('driver',buf[2478]==buf[2422].replace(g1.encode(),g0.encode()).replace(b'outside 118 GPU1 s07 binding',b'outside 118 GPU0 s07 binding').replace(b"row[:3] != ['1', card, name]",b"row[:3] != ['0', card, name]"),True)
check('selection',obj(2423)['selection']==obj(2424)['selection']==obj(2442)['selection']==obj(2443)['selection'],True)
for i,old,new,meta,mi,lin,tag,workers,batch in [(2491,2423,2492,2493,13312,109,'F',2,128),(2494,2424,2477,2476,6949,112,'C',8,1)]:
    s=buf[i].decode().replace('\r\n','\n')
    check('first and end',(s.startswith('nvidia-smi -i 0 '),s.splitlines()[-1],s.count('\nEND_K407_PC\n')),(True,'END_K407_PC',1))
    check('tokens',deny.findall(s),[])
    code=ast.parse(s.split("<<'END_K407_PC'\n",1)[1].rsplit('\nEND_K407_PC',1)[0])
    if i==2491:
        raw=zlib.decompress(base64.b64decode(ast.literal_eval(code.body[2].value.args[0].args[0]),validate=True))
    else:
        parts,p=(ast.literal_eval(t.value) for t in code.body[2:4])
        check('visible pin',p[1:-1].encode()==buf[meta],True)
        raw=json.dumps([json.loads(p),{k:base64.b64encode(v[1:-1].encode()).decode() for k,v in parts.items()}],sort_keys=True).encode()
    check('hash embedded',s.count("digest(raw)!='"+sha(raw)+"'"),1)
    p,a=json.loads(raw)
    check('identities',p==obj(meta),True)
    refs={'base.json':old,'target.json':new,'judge_k4.py':2426,'compare_ledgers.py':2434,'k407.py':2475,'ledger_4090_s07_g0.py':2478,'EVAL_07_118_GPU0.json':2479}
    check('expanded', {k:base64.b64decode(v,validate=True) for k,v in a.items()}=={k:buf[j] for k,j in refs.items()},True)
    check('hashes',p['files']=={k:sha(buf[j]) for k,j in refs.items()},True)
    r=json.loads(lines(2435)[lin-1][7:])
    check('bound', [p['head'],p['ledger'],p['mib'],p['j0'],p['j1'],r['job_sha256']],[r['header_sha256'],r['ledger_jsonl_sha256'],mi,sha(buf[new]),sha(buf[old]),sha(buf[old])])
    x,y=obj(old),obj(new)
    check('samples',[x['purpose'],x['seed'],len(set(x['selection'])),x['workers'],x['batch'],x['checkpoint_sha256']],['check',20261007,32,workers,batch,obj(2487)['weights_sha256']])
    check('parameters',[p['weights'],p['builder'],p['a1'],p['run']],[sha(buf[2487]),sha(buf[2489]),sha(buf[2488]),obj(2487)['run_id']])
    check('root',p['root'],'/home/thsxw/mtr_eval_118_20261212/prod_r1/K407_'+tag+'01')
    check('config',all(dict(p['env'],CUDA_VISIBLE_DEVICES=g0).get(k)==v for k,v in obj(2479)['fields']['required_process_env']['value'].items()),True)
    x.update(gpu_uuid=g0,formal_config=p['root']+'/EVAL_07_118_GPU0.json',formal_config_sha256=sha(buf[2479]))
    for k in ('name','ctl','spool','out'): x[k]=x[k].replace('gpu1_','gpu0_')
    check('whole job',x==y,True)
    print('request',tag,sha(buf[i]),'raw',sha(raw))
print('Administrative and source review. No dispatch, GPU, SSH, station files or data. No candidate executed.')
check('after',own(),sys.argv[1])
print('RESULT: PASS')

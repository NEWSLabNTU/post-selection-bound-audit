from pathlib import Path
import sys,hashlib,json,re,os,traceback
src=Path(__file__).resolve()
home=src.parent.parent
root=Path(r'D:\Codex\2026-10-23\task-5')
rec=home/'records'
tc=root/'cl_mainline_coord_resume_20261226/takeover'
d='RESOURCE_RULE_PARALLEL_20261228'
out=(rec/(src.stem+'.txt')).open('x',encoding='utf8')
sys.excepthook=lambda t,e,b:traceback.print_exception(t,e,b,file=out)
def say(*x):print(*x,file=out,flush=True)
def sha(x):return hashlib.sha256(x).hexdigest()
def ck(name,a,b):
    say(name,'observed',a,'expected',b)
    if a!=b:raise SystemExit(2)
ck('script',sha(src.read_bytes()),sys.argv[1])
from datetime import datetime,timezone,timedelta
say('PC',datetime.now(timezone(timedelta(hours=8))).isoformat())
mt=home.parent
def bind(f,h,r,rh):
    ck(str(r),r.is_file(),True)
    b=r.read_bytes();ck('claims sha',sha(b),rh)
    v=b.decode('utf-8-sig').splitlines()
    ck('last',v[-1],'RESULT: PASS')
    ck('bound',[x.split()[-1] for x in v if x.lower().startswith('draft sha256 after fill:')],[h])
    ck(str(f),f.is_file(),True)
    a=f.read_bytes();ck('body sha',sha(a),h)
    return a.decode('utf-8-sig').splitlines()
def order(k,h,rh):return bind(tc/(k+'.md'),h,tc/('CLAIMS_'+k+'.txt'),rh)


o=["CUSTODY_AND_ROOT_CONTINUE_20261228","20903b89976057f91d6c5cc86db8cf6fef8232454b449584f9aa8c998645445b","8662f4611b4c3bcaf02066d7928cbd2234a63e5f5022b16bdc1587f1179557ce"]
ds=order(*o)
tab={p[0]:(root/p[2][3:],p[3]) for p in (l.split(' | ') for l in ds) if len(p)==4 and p[1]=='sha' and p[2].startswith('T5'+chr(92))}
def known(k):
    f,h=tab[k]
    raw=f.read_bytes()
    ck(k+' '+f.name,sha(raw),h)
    return raw

sid='01a2747b-2e5c-7e52-aacc-9b289c34a491'
session=Path.home()/'.codex/sessions/2026/12/14'/('rollout-2026-12-14T20-15-59-'+sid+'.jsonl')
def snapshot():
    if not session.is_file():
        say('session source observed unavailable expected own record for evidence',session)
        return
    with session.open('rb') as h:
        lim=h.seek(0,2);h.seek(0)
        say('own record',session, 'snapshot bytes',lim)
        for i,b in enumerate(h,1):
            if h.tell()>lim or not b.endswith(b'\n'):break
            yield i,b

events=[];last=0;hits=[]
rx=r'(?i)(?<![\w-])(?:remove-item|move-item|clear-content|set-content|out-file|rmdir|del|rm|unlink|rmtree|mv|rd|kill|stop-process|start-process|ssh|scp|rsync|sudo|send_message_to_thread|git\s+(?:clean|reset|push)|write_text|write_bytes)(?![\w-])|(?<![=<>])>{1,2}\s*(?:[A-Za-z]:|[./]|["\x27$])'
with (rec/'calls_root28.jsonl').open('x',encoding='utf8') as log:
    for i,b in snapshot():
        if i<36357:continue
        last=i
        if b'"response_item"' not in b[:132]:continue
        payload=json.loads(b)['payload']
        if payload.get('type') not in ('custom_tool_call','function_call'):continue
        name=payload.get('name','')
        s=payload.get('input',payload.get('arguments',''))
        if type(s)!=str:s=json.dumps(s,ensure_ascii=False)
        log.write(json.dumps([i,name,s],ensure_ascii=False)+'\n')
        events.append(i)
        matched=sorted(set(re.findall(rx,s)))
        if matched:hits.append((i,matched))
        say('COMMAND',i,name,'lexical',matched)
say('COVER own Codex response_item tool inputs from L36357 to',last,'calls',len(events),'hits',hits)
say('UNCOVERED: text match only, no expansion of shell variables, V8 stored helpers, gate internals, program I/O or operations after snapshot. Calls retained verbatim locally; supplement via premises.')
def role(n,f):print(n,str(f),sep='\t',file=ts)


sources={"13":["cl_mainline_coord_resume_20261226\\takeover\\OWNER_1308_20261226.txt","e34f0cf9e8b47067a833482453165a66d11e18ac4a7a7d80835c97f396405a0c"],"27":["cl_mainline_operations_20261222\\REVIEW_RELEASE_07.tsv","36fc431684cd438b7fb9f5c3fb77fdb5952229055c80b4f627df288c56577c6b"],"1800":["cl635_skills_release_active\\DISPATCH_CHECK_DISCIPLINE_v4.md","32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd"],"2591":["cl_mainline_coord_resume_20261226\\takeover\\RESOURCE_RULE_PARALLEL_20261228.md","ba82b6c0aad7df623d8841e12e8d67a73e10cbb216be64f46c9d9b9d3a294d9d"],"2592":["cl_mainline_coord_resume_20261226\\takeover\\CLAIMS_RESOURCE_RULE_PARALLEL_20261228.txt","643c8334b5d154ee0d7119ef7486e0d4906e22a29717fb9c5217ffd4c573a7a3"],"3000":["cl_mainline_coord_resume_20261226\\takeover\\records\\authorize_evidence_28.json","4fd158c7c6be032810b2cc9f4ce79ba95c10dd793ec14845d76a2bdc661a0fa4"],"3096":["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\speed_front_continue_pc_1228\\records\\authority_scope28.txt","317e792c31a5bc9c313aee79a51e3491756770c2016610b8cf511640b1d72cc3"],"3101":["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\speed_pc_1227\\speed27.py","40d4044f6ed4c6001d7718afef8bfa6860f496820e91ad359cbb3c7c5e4eafb0"],"3102":["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\first_read_two_kept\\code\\common41.py","afab1e9e5a995001cfb6a81224ee7d52bb3c773e1ad1a5ce4e766ef8522b6c38"],"3103":["cl_mainline_coord_resume_20261226\\takeover\\MT241_PLANTED_DIRECTORY_DIAG_PC_20261228.md","23473ef06904ccb67def52f1ee30da4af10534acce1a62307b4aba97adf88e82"],"3120":["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\speed_front_continue_pc_1228\\CUSTODY_STOP_CITED_28.md","cdf9e621e6f5b01b9a57a3ef39e60dcad6d4892d4cfddcf48a3b04d84dbd9acd"],"3138":["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\first_read_pre06\\rehearsal\\issue41.py","3ab8e081dde0f74f2c1db46a75f76fc68eb66fe09cb55601ad8c51d87f81385a"],"3140":["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\first_read_pre06\\rehearsal\\read54.py","7873a386b7cf5e2f8fcbcf59def1269f39c9053c9b6e86154a919dc461c800fb"],"3141":["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\first_read_pre06\\rehearsal\\pre06_54.py","e6192f7d36ee5cea1c0d4cd8ade9304f5025a35f29f1ab103247a6cfffe5a363"],"3182":["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\first_read_pre06\\site241\\b02_start.part","ea8108270ed21137f6f2182f0866715218e72f87e82876240f0de59ef1c9e17b"],"3183":["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\first_read_pre06\\site241\\c01_fetch.sh","08dc5446955bb5aae48c8ead6c9c475417317f07e1a720c2bcfbca9999af2d7f"],"3300":["cl_mainline_coord_resume_20261226\\takeover\\CUSTODY_AND_ROOT_CONTINUE_20261228.md","20903b89976057f91d6c5cc86db8cf6fef8232454b449584f9aa8c998645445b"],"3301":["cl_mainline_coord_resume_20261226\\takeover\\CLAIMS_CUSTODY_AND_ROOT_CONTINUE_20261228.txt","8662f4611b4c3bcaf02066d7928cbd2234a63e5f5022b16bdc1587f1179557ce"],"3302":["cl829_mtr_formal_training_entry/exec/cl1330_mt/speed_front_continue_pc_1228/records/receive_root28.py","0b2b75f6a495654a6957a6554fcc9372ca38ac01910cde49b7b6772eee767b27"],"3303":["cl829_mtr_formal_training_entry/exec/cl1330_mt/speed_front_continue_pc_1228/records/receive_root28.txt","4aaa128724292b6fddb9aa5d7997de96c38d64d3d7c60ed858cd0725ad837ffc"],"3304":["cl829_mtr_formal_training_entry/exec/cl1330_mt/speed_front_continue_pc_1228/records/trace_root28.py","0556531a9fbfc5baae0282e99b881e913c2c3f2d040825df2021a4d04f1a9968"],"3305":["cl829_mtr_formal_training_entry/exec/cl1330_mt/speed_front_continue_pc_1228/records/trace_root28.txt","55d353352ae0b482e9416060ab2b652be8e839f72c972ba8579ee5c635764422"],"3306":["cl829_mtr_formal_training_entry/exec/cl1330_mt/speed_front_continue_pc_1228/records/issued_root28.py","9bcfb3bd26b69608388296d84776cb627a74352f6b36bfdd119c0dc1cd6160e7"],"3307":["cl829_mtr_formal_training_entry/exec/cl1330_mt/speed_front_continue_pc_1228/records/issued_root28.txt","694317a7a530521cce7c8bd8f7e874947f6f3324bb1d3dfba30c59b7dc69b586"],"3308":["cl829_mtr_formal_training_entry/exec/cl1330_mt/speed_front_continue_pc_1228/records/registry_root28.py","6a935ac222ac93abc8046d3da76ed5afcfd98697b0c285cae1249c60a5ae27a6"],"3309":["cl829_mtr_formal_training_entry/exec/cl1330_mt/speed_front_continue_pc_1228/records/registry_root28.txt","12f14b091834c7c27ef5beadc812f0561bfb9d3f99b9e53c649b2e9aefeabd3a"],"3310":["cl829_mtr_formal_training_entry/exec/cl1330_mt/speed_front_continue_pc_1228/records/compose_root28.py","d4d8baf959cf5346dfd25e8d57813e7915e38c836065f3546bb5a7eefac144ba"],"3311":["cl829_mtr_formal_training_entry/exec/cl1330_mt/speed_front_continue_pc_1228/records/compose_root28.txt","4a8ed350fa7385d327194d644df33c38c265f75cb463a33b002d1ff38407d44a"],"3312":["cl829_mtr_formal_training_entry/exec/cl1330_mt/speed_front_continue_pc_1228/records/check_run_root28.py","f4e3dd2f47e034f47193d62cd9d792469aee1ca634b3ede57e4205bed8c25c78"],"3313":["cl829_mtr_formal_training_entry/exec/cl1330_mt/speed_front_continue_pc_1228/admission28.py","f21271d1f40c0227b0bace3353a77a05008bc77bf4890f6a71f887094535796c"],"3314":["cl829_mtr_formal_training_entry/exec/cl1330_mt/speed_front_continue_pc_1228/RELAY_AND_PATH_28.md","3397e9f51d306ee42c98b30b1b5b9d532fad74633e8879cb1e5c55607dfe880f"],"3315":["cl829_mtr_formal_training_entry/exec/cl1330_mt/speed_front_continue_pc_1228/CLAIMS_RELAY_AND_PATH_28.txt","6709752846b30a5cd100870ef085b13528f5ca4b2ee5e49b05c150a7605f7aab"],"3320":["cl829_mtr_formal_training_entry/exec/cl1330_mt/speed_root_pc_1228/custody28.py","55ae2af573fa8d39379e0f16d5bbe347d0ef3ed57be7eea1a2972a40793b96e4"],"3321":["cl829_mtr_formal_training_entry/exec/cl1330_mt/speed_root_pc_1228/office28.py","c60acf4c748a4835b95e4b062e8ce27beb94ba481d2987c9545b5df1c654c1f7"],"3322":["cl829_mtr_formal_training_entry/exec/cl1330_mt/speed_root_pc_1228/peer28.py","64a23dca0689fd55fc846e026f7b925a698304ed2e13acfaec9cfc1337cc768d"],"3323":["cl829_mtr_formal_training_entry/exec/cl1330_mt/speed_root_pc_1228/route28.py","182463c2b7b0cb53d4d4b1a61fa6f5bd440dc6ba09374ca4ba26358b3bb7d029"],"3324":["cl829_mtr_formal_training_entry/exec/cl1330_mt/speed_root_pc_1228/reduce_remaining28.py","c7b5cc5f4b7a903a50a5fe1253dfb35de147ffa85f0494c533e436b0166c06f5"],"3325":["cl829_mtr_formal_training_entry/exec/cl1330_mt/speed_root_pc_1228/admin27.py","1ea1cfed1553013186a514fb47da45eed843fb59852907a2f2f57578fa3afc92"],"3326":["cl829_mtr_formal_training_entry/exec/cl1330_mt/speed_root_pc_1228/speed27.py","acd40d5fd085f99f6f5980bf71f18343e72b03a64f349671a828d009e9c14c19"],"3327":["cl829_mtr_formal_training_entry/exec/cl1330_mt/speed_root_pc_1228/front28.py","e27e167ddd843421d998cb9af0af08fa13330df17a91b499606db2aa519a929c"],"3328":["cl829_mtr_formal_training_entry/exec/cl1330_mt/speed_root_pc_1228/admission28.py","24e5523562707e714e17ab09f33a317a634ce36ed827894e0ce05b737ad62ae0"],"3329":["cl829_mtr_formal_training_entry/exec/cl1330_mt/speed_root_pc_1228/records/root_chain28.diff","3ca48a8807cef93339d8b914b0179bbf1aa1a7bb6336ffd3f508ca17ea073028"],"3330":["cl829_mtr_formal_training_entry/exec/cl1330_mt/speed_root_pc_1228/records/root_versions28.json","460ea2c8ddb3159a4af705d02d840bd5413f7d418e4bbb98a6a501b68dc734fe"],"3331":["cl829_mtr_formal_training_entry/exec/cl1330_mt/speed_front_continue_pc_1228/PLAN_RUN_ROOT_28.md","87ac441d8d56225e3a01c9914cc212512e6f6fbba25ba29bd9be001df06f7f90"],"3332":["cl829_mtr_formal_training_entry/exec/cl1330_mt/speed_front_continue_pc_1228/CLAIMS_PLAN_RUN_ROOT_28.txt","9e1f0e18d9681ac1244228f4a6ed935e9823f01ad7a54a7fcba652cdfa87c34b"],"3333":["cl829_mtr_formal_training_entry/exec/cl1330_mt/speed_front_continue_pc_1228/records/check_run_root28.txt","b2a180f0ee316632aecec69d64d1715a2b668596769e98dd0f5785c15ed5b012"],"3334":["cl829_mtr_formal_training_entry/exec/cl1330_mt/speed_front_continue_pc_1228/records/collect_versions28.py","d20e33786ee5992c558202ae7e62d68161c6a29bf654171f13f7c51b3e2332a0"],"3335":["cl829_mtr_formal_training_entry/exec/cl1330_mt/speed_front_continue_pc_1228/records/collect_versions28.txt","de17846cc9e8f2cd016a5b62b9d114628701394d4159ec57ac7d75d5d3551e15"],"3336":["cl829_mtr_formal_training_entry/exec/cl1330_mt/first_read_pre06/site241/pack53.py","0ffbe71b65f124890383cede5f5caa966b8160d7b3050f5bfb8adc29721ff92a"],"3337":["cl829_mtr_formal_training_entry/exec/cl1330_mt/first_read_pre06/site241/fill_design.py","34a07d50b38cc8fae3979a40f26b60ed2a252e3cb4bf00b4155e24534037cae1"],"3338":["cl829_mtr_formal_training_entry/exec/cl1330_mt/first_read_pre06/ACCEPTANCE_PLAN_PRE06_20261225_r2.md","26557dd4302e867a09a81175c7a36cdb563f3844d6b7f389b32b672332700c2d"],"3340":["cl829_mtr_formal_training_entry/exec/cl1330_mt/first_read_pre06/site241/b02_run_45301.sh","b6e06b456a60048b7abf836c4c6aea3eed58a63ef5553f140ec3d2b58f500f79"],"3341":["cl829_mtr_formal_training_entry/exec/cl1330_mt/first_read_pre06/site241/b02_run_45302.sh","3da66a097a78263f0bf1b46577a07a22889031acc66318c9d884dbec292f6318"],"3342":["cl829_mtr_formal_training_entry/exec/cl1330_mt/first_read_pre06/site241/b02_run_9602.sh","3d995f880abe7baeb1935adbb6b535ce76bc46a6c7b6bf05718c880621882c79"],"3343":["cl829_mtr_formal_training_entry/exec/cl1330_mt/first_read_pre06/site241/b02_45301.part","ddcc89d593fa273bda4cb85d6976b43015811bc665787b7a21d490ba0bba2743"],"3344":["cl829_mtr_formal_training_entry/exec/cl1330_mt/first_read_pre06/site241/b02_45302.part","c5cd2d81ca3035e4027aa5981bf3dcedc9f1e5924d05d3735764fe8d4c679d26"],"3345":["cl829_mtr_formal_training_entry/exec/cl1330_mt/first_read_pre06/site241/b02_9602.part","07e149c5c1709713fae71cd8b2558c7e798b22e2a79497d1f3c9640353b4e547"],"3350":["cl829_mtr_formal_training_entry/exec/cl1330_mt/speed_front_continue_pc_1228/records/raw_editor28.py","c03a339daf660a6b8f6a8acd52f6913b7965c2b85a98abd5cc540bbd754f7db8"],"3351":["cl829_mtr_formal_training_entry/exec/cl1330_mt/speed_front_continue_pc_1228/records/raw_editor28.txt","7e25b1233ac6d2dd5031b16997ec8e9fe6c8de10f0f04bd2f35952fa1d205288"],"3352":["cl829_mtr_formal_training_entry/exec/cl1330_mt/speed_front_continue_pc_1228/records/root_editor_first/event.jsonl","b426221204736c06ed80b2da95d8df1440bd119052c970a84e3e1d6e27afa115"],"3353":["cl829_mtr_formal_training_entry/exec/cl1330_mt/speed_front_continue_pc_1228/records/root_editor_first/original.js","af6f20fc24626b10ba179ef50ea1147953c627b43a60c1cda9f083f7f518964f"],"3354":["cl829_mtr_formal_training_entry/exec/cl1330_mt/speed_front_continue_pc_1228/records/root_editor_first/reason.txt","0b4655970521b30c5619da038ac74d06c40b2241a63b9f8731eb8a39bd542b94"],"3355":["cl829_mtr_formal_training_entry/exec/cl1330_mt/speed_front_continue_pc_1228/records/repair_editor28.py","29d33945cd5bc91a9e3e1919a45eb0cf842bd14de3098502fa33b82176b09841"],"3356":["cl829_mtr_formal_training_entry/exec/cl1330_mt/speed_front_continue_pc_1228/records/repair_editor28.txt","6101ef92a7817079ccc080dbe7d084cee90c1232151ce6a0d113c71c6d4f21ef"],"3357":["cl829_mtr_formal_training_entry/exec/cl1330_mt/speed_front_continue_pc_1228/records/root_editor_first/fixed.js","b8d885b0fe997007648414d2903d9beaf9568140b25e314fa61e6fc4f74763d0"],"3358":["cl829_mtr_formal_training_entry/exec/cl1330_mt/speed_front_continue_pc_1228/records/root_editor_first/editor.diff","5d342d1e332b08fa4c863b742678d3687fbb78a21e54419378e5cd748160bf0a"],"3359":["cl829_mtr_formal_training_entry/exec/cl1330_mt/speed_front_continue_pc_1228/records/root_editor_first/excerpt.json","db2546648a58ac3c1506d8618603b182bbe5ef806af258a7e13b9d73bf3f56b8"],"3360":["cl829_mtr_formal_training_entry/exec/cl1330_mt/speed_front_continue_pc_1228/records/coverage_root28.py","ea3bc81f47c9ad4a0fa3926ae11c5a8ebf0c5e3f8d667c5b55d5be990bcd4023"],"3361":["cl829_mtr_formal_training_entry/exec/cl1330_mt/speed_front_continue_pc_1228/records/coverage_root28.txt","54e29fd40637fe0081b23d43180a0d17ca193dd532f6c43440b3a1ff077a2303"],"3362":["cl829_mtr_formal_training_entry/exec/cl1330_mt/speed_front_continue_pc_1228/records/root_report_first/original.jsonl","12fa47e1996c69fbe40e2040412ac13ffc69c2814618c23ccad8ee54e10446cb"],"3363":["cl829_mtr_formal_training_entry/exec/cl1330_mt/speed_front_continue_pc_1228/records/show_coverage28.py","a4a57faef772ef70306052cf526bcebc52e9f78f40b674eccd05a88feded2cf4"],"3364":["cl829_mtr_formal_training_entry/exec/cl1330_mt/speed_front_continue_pc_1228/records/show_coverage28.txt","5da22f317c0d662c169023e605ae1d634cda4b6d0f58d0d9daf90e6896c73e32"],"3365":["cl829_mtr_formal_training_entry/exec/cl1330_mt/speed_front_continue_pc_1228/records/root_report_first/cause.txt","21347ce6db18af26b84c209d2a2187a499b9d467c7e9e87269411889f3d16507"],"3366":["cl829_mtr_formal_training_entry/exec/cl1330_mt/speed_front_continue_pc_1228/records/rename_coverage28.py","50007874e1ef97773f9f975c6e7b98f91a37de4463011e795f7daadba26e3e87"],"3367":["cl829_mtr_formal_training_entry/exec/cl1330_mt/speed_front_continue_pc_1228/records/rename_coverage28.txt","878f7d5e0101a9dffed024f82fdbafcd25c46c2579ad31bbf11adfee99f48b1f"],"3368":["cl829_mtr_formal_training_entry/exec/cl1330_mt/speed_front_continue_pc_1228/records/root_report_first/renamed.diff","721bc439860f53aaae452f8ccb5af0acc0fa005a9b373458d1413e1531c8a0ce"]}
previous={"custody28.py":["cl829_mtr_formal_training_entry/exec/cl1330_mt/speed_remaining_pc_1228/custody28.py","7deb979f16d0dc71e79026e59c5919255facd6f3d7a122bf3aef9e33609e1f4f"],"office28.py":["cl829_mtr_formal_training_entry/exec/cl1330_mt/speed_remaining_pc_1228/office28.py","c60acf4c748a4835b95e4b062e8ce27beb94ba481d2987c9545b5df1c654c1f7"],"peer28.py":["cl829_mtr_formal_training_entry/exec/cl1330_mt/speed_remaining_pc_1228/peer28.py","64a23dca0689fd55fc846e026f7b925a698304ed2e13acfaec9cfc1337cc768d"],"route28.py":["cl829_mtr_formal_training_entry/exec/cl1330_mt/speed_remaining_pc_1228/route28.py","7648664b1b2b6ccf3c96968beadd0d89e031e2f9f7c6491d5aaebe23226f33ed"],"reduce_remaining28.py":["cl829_mtr_formal_training_entry/exec/cl1330_mt/speed_remaining_pc_1228/reduce_remaining28.py","c7b5cc5f4b7a903a50a5fe1253dfb35de147ffa85f0494c533e436b0166c06f5"],"admin27.py":["cl829_mtr_formal_training_entry/exec/cl1330_mt/speed_remaining_pc_1228/admin27.py","1ea1cfed1553013186a514fb47da45eed843fb59852907a2f2f57578fa3afc92"],"speed27.py":["cl829_mtr_formal_training_entry/exec/cl1330_mt/speed_pc_1227/speed27.py","40d4044f6ed4c6001d7718afef8bfa6860f496820e91ad359cbb3c7c5e4eafb0"],"segments.py":["cl829_mtr_formal_training_entry/exec/cl1330_mt/speed_pc_1227/segments01/segments.py","2a99058cf594401b0f79d17d203096f3fd54cb0509b9130aa2af84d926253e09"],"post27.py":["cl829_mtr_formal_training_entry/exec/cl1330_mt/postjoint_pc_1227/post27.py","527b28de253313a97affcde67e4e8575cd7d6acb9db1a188dca83164409b27af"],"front28.py":["cl829_mtr_formal_training_entry/exec/cl1330_mt/speed_front_continue_pc_1228/front28.py","4f2b4998ba4bcc8adf542cc54d342232ce24ac8df6daa02cbd3b7bd5a6884316"],"admission28.py":["cl829_mtr_formal_training_entry/exec/cl1330_mt/speed_front_continue_pc_1228/admission28.py","f21271d1f40c0227b0bace3353a77a05008bc77bf4890f6a71f887094535796c"]}
def section(k):
    if k in (3300,3301,3302,3303,3304,3305) or k<3100:return '1'
    if k in (3306,3307,3308,3309,3336,3337,3338) or 3340<=k<=3345 or k<3300:return '2'
    if k>=3350:return '5'
    if k in (3312,3331,3332,3333):return '4'
    if k in (3334,3335):return '2、4、5'
    return '3'
def cite(tag,f,h):
    ck('retained '+tag+' '+f.name,sha(f.read_bytes()),h)
for key,(fn,h) in sources.items():cite(key,root/fn,h)
for key,(fn,h) in previous.items():cite('old '+key,root/fn,h)
with (rec/'premises_root28.tsv').open('x',encoding='utf8') as ts:
    role('分类与陈述编号','本机文件')
    role('前提5 本会话 Codex 原记录',session)
    for key,(fn,h) in sources.items():
        role(('背景 固定历史行政' if key=='3000' else '前提'+section(int(key)))+' C'+key,root/fn)
    for key,(fn,h) in previous.items():role('前提3、4 旧版及共用源码',root/fn)
    for k in ['research-core','research-analysis']:role('背景 同一会话已载入规范',Path.home()/'.codex/skills'/k/'SKILL.md')
    for f in [sys.executable,rec/'document28.py',root/'cl958_reviewer_tools_v6/r3/gate_all.py',src]:role('工具',f)
    for f in [rec/'document28_RELAY_AND_PATH_28.txt',rec/'document28_PLAN_RUN_ROOT_28.txt',rec/'scan_root28.txt',
              rec/'calls_root28.jsonl',rec/'premises_root28.tsv']:role('前提5 本机留证',f)
    for f in [home/'ROOT_VERSION_HANDOFF_28.md',home/'CLAIMS_ROOT_VERSION_HANDOFF_28.txt',rec/'document28_ROOT_VERSION_HANDOFF_28.txt']:role('工具 截点后交班文证',f)
    role('背景 同会话缓存原摘录',rec/'admin_source28.txt')
for f in [rec/'calls_root28.jsonl',rec/'premises_root28.tsv',rec/'document28_PLAN_RUN_ROOT_28.txt']:
    say('raw',f.name,sha(f.read_bytes()))
say('No live station, SSH command, new SSH log or experiment. Static local source only. Previous scan retained.')
ck('after',sha(src.read_bytes()),sys.argv[1])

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


o=["MT241_ISSUANCE_AND_CHECKPOINT_PC_20261228","029141929ed4619c60b17e59a42274c6a8c8a79ddd25872e3d2ec50a9c28ed7b","d7de77cfd9a31ef12b6f6c04e20b250982cb9887c81fe6648c4dcd9998230945"]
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
with (rec/'calls_issuance28.jsonl').open('x',encoding='utf8') as log:
    for i,b in snapshot():
        if i<36661:continue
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
say('COVER own Codex response_item tool inputs from L36661 to',last,'calls',len(events),'hits',hits)
say('UNCOVERED: text match only, no expansion of shell variables, V8 stored helpers, gate internals, program I/O or operations after snapshot. Calls retained verbatim locally; supplement via premises.')
def role(n,f):print(n,str(f),sep='\t',file=ts)


items={"13":["cl_mainline_coord_resume_20261226\\takeover\\OWNER_1308_20261226.txt","e34f0cf9e8b47067a833482453165a66d11e18ac4a7a7d80835c97f396405a0c"],"27":["cl_mainline_operations_20261222\\REVIEW_RELEASE_07.tsv","36fc431684cd438b7fb9f5c3fb77fdb5952229055c80b4f627df288c56577c6b"],"1800":["cl635_skills_release_active\\DISPATCH_CHECK_DISCIPLINE_v4.md","32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd"],"3096":["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\speed_front_continue_pc_1228\\records\\authority_scope28.txt","317e792c31a5bc9c313aee79a51e3491756770c2016610b8cf511640b1d72cc3"],"3103":["cl_mainline_coord_resume_20261226\\takeover\\MT241_PLANTED_DIRECTORY_DIAG_PC_20261228.md","23473ef06904ccb67def52f1ee30da4af10534acce1a62307b4aba97adf88e82"],"3120":["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\speed_front_continue_pc_1228\\CUSTODY_STOP_CITED_28.md","cdf9e621e6f5b01b9a57a3ef39e60dcad6d4892d4cfddcf48a3b04d84dbd9acd"],"3188":["cl_mainline_coord_resume_20261226\\takeover\\CUSTODY_AND_ROOT_CONTINUE_20261228.md","20903b89976057f91d6c5cc86db8cf6fef8232454b449584f9aa8c998645445b"],"3189":["cl_mainline_coord_resume_20261226\\takeover\\CLAIMS_CUSTODY_AND_ROOT_CONTINUE_20261228.txt","8662f4611b4c3bcaf02066d7928cbd2234a63e5f5022b16bdc1587f1179557ce"],"3226":["cl829_mtr_formal_training_entry/exec/cl1330_mt/speed_front_continue_pc_1228/admission28.py","f21271d1f40c0227b0bace3353a77a05008bc77bf4890f6a71f887094535796c"],"3227":["cl829_mtr_formal_training_entry/exec/cl1330_mt/speed_front_continue_pc_1228/records/check_ingress28.py","1f02f89766b7a3c056934be40e80ed107fec578d38244f4b105b1673a2d1df8f"],"3228":["cl829_mtr_formal_training_entry/exec/cl1330_mt/speed_front_continue_pc_1228/PLAN_INGRESS_28.md","a2db7c98a266e9160e757466635bb4052bec044f4178dcc873ba231578df66a3"],"3229":["cl829_mtr_formal_training_entry/exec/cl1330_mt/speed_front_continue_pc_1228/CLAIMS_PLAN_INGRESS_28.txt","b23046a9fbdf872ed2edc360b69102af5c44399c4ee8fba7b5aa15df250173df"],"3230":["cl829_mtr_formal_training_entry/exec/cl1330_mt/speed_front_continue_pc_1228/records/check_ingress28.txt","7e74a7321c6cdbb01fd35b1571eebcba5db1e26992a57147608bd5a21b9196ae"],"3231":["cl829_mtr_formal_training_entry/exec/cl1330_mt/speed_front_continue_pc_1228/records/admin_contract28.json","8b7fbec7ac5ce04c3cafbfff53569e2278587f221f9788e4751d25b436f930fa"],"3241":["cl829_mtr_formal_training_entry/exec/cl1330_mt/speed_front_continue_pc_1228/records/document28_PLAN_INGRESS_28.txt","53dc4f87443a9009cce4655cd97feb4630ba75230cf7ac6f75e6a452ecfc469a"],"3252":["cl829_mtr_formal_training_entry/exec/cl1330_mt/speed_front_continue_pc_1228/ROOT_VERSION_HANDOFF_28.md","264f021164b08259ae0e468b570f5d454122164f715cb3c43b432dffc119fda3"],"3253":["cl829_mtr_formal_training_entry/exec/cl1330_mt/speed_front_continue_pc_1228/CLAIMS_ROOT_VERSION_HANDOFF_28.txt","a68e60a9e4853481e2c3aceda53af54f65a64f49e2c8fcf68d7d4450ca685f35"],"3314":["cl829_mtr_formal_training_entry/exec/cl1330_mt/speed_front_continue_pc_1228/RELAY_AND_PATH_28.md","3397e9f51d306ee42c98b30b1b5b9d532fad74633e8879cb1e5c55607dfe880f"],"3315":["cl829_mtr_formal_training_entry/exec/cl1330_mt/speed_front_continue_pc_1228/CLAIMS_RELAY_AND_PATH_28.txt","6709752846b30a5cd100870ef085b13528f5ca4b2ee5e49b05c150a7605f7aab"],"3320":["cl829_mtr_formal_training_entry/exec/cl1330_mt/speed_root_pc_1228/custody28.py","55ae2af573fa8d39379e0f16d5bbe347d0ef3ed57be7eea1a2972a40793b96e4"],"3321":["cl829_mtr_formal_training_entry/exec/cl1330_mt/speed_root_pc_1228/office28.py","c60acf4c748a4835b95e4b062e8ce27beb94ba481d2987c9545b5df1c654c1f7"],"3322":["cl829_mtr_formal_training_entry/exec/cl1330_mt/speed_root_pc_1228/peer28.py","64a23dca0689fd55fc846e026f7b925a698304ed2e13acfaec9cfc1337cc768d"],"3327":["cl829_mtr_formal_training_entry/exec/cl1330_mt/speed_root_pc_1228/front28.py","e27e167ddd843421d998cb9af0af08fa13330df17a91b499606db2aa519a929c"],"3328":["cl829_mtr_formal_training_entry/exec/cl1330_mt/speed_root_pc_1228/admission28.py","24e5523562707e714e17ab09f33a317a634ce36ed827894e0ce05b737ad62ae0"],"3329":["cl829_mtr_formal_training_entry/exec/cl1330_mt/speed_root_pc_1228/records/root_chain28.diff","3ca48a8807cef93339d8b914b0179bbf1aa1a7bb6336ffd3f508ca17ea073028"],"3330":["cl829_mtr_formal_training_entry/exec/cl1330_mt/speed_root_pc_1228/records/root_versions28.json","460ea2c8ddb3159a4af705d02d840bd5413f7d418e4bbb98a6a501b68dc734fe"],"3400":["cl_mainline_coord_resume_20261226\\takeover\\MT241_ISSUANCE_AND_CHECKPOINT_PC_20261228.md","029141929ed4619c60b17e59a42274c6a8c8a79ddd25872e3d2ec50a9c28ed7b"],"3401":["cl_mainline_coord_resume_20261226\\takeover\\CLAIMS_MT241_ISSUANCE_AND_CHECKPOINT_PC_20261228.txt","d7de77cfd9a31ef12b6f6c04e20b250982cb9887c81fe6648c4dcd9998230945"],"3402":["cl829_mtr_formal_training_entry/exec/cl1330_mt/speed_front_continue_pc_1228/records/receive_issuance28.py","a4c059766f322068079a55da5184e5657a76e6b2f31cebb555f9ab85c9086ff4"],"3403":["cl829_mtr_formal_training_entry/exec/cl1330_mt/speed_front_continue_pc_1228/records/receive_issuance28.txt","94315bb4f7161b163e008f699226bacb316f03f7408e8f284edf20c02201e5b6"],"3404":["cl829_mtr_formal_training_entry/exec/cl1330_mt/speed_front_continue_pc_1228/records/locate_issuance28.py","869d7816dbe2567ce8e1807b39b69391c2ac4124d9e78b4073a45db64158ef0e"],"3405":["cl829_mtr_formal_training_entry/exec/cl1330_mt/speed_front_continue_pc_1228/records/locate_issuance28.txt","e106fa535ddae74f67db5a80f8d9b9a80367e06b78d8bcdd14bfe0213a6c3f32"],"3406":["cl829_mtr_formal_training_entry/exec/cl1330_mt/speed_front_continue_pc_1228/records/premises_directory28.tsv","6f7fb2e3c6268fe2069f7ed98e872bbcb122ad8a5e5f780776b28a5ef1151cc1"],"3407":["cl829_mtr_formal_training_entry/exec/cl1330_mt/speed_front_continue_pc_1228/records/premises_root28.tsv","3ad01833fc35bfd6f3e206e4f27863d539a07a5251b8c84c5a45259eeaed6c11"],"3408":["cl829_mtr_formal_training_entry/exec/cl1330_mt/speed_front_continue_pc_1228/records/scan_continue28.txt","5f770248e5ee80356f328fb8f2a398ed421df83cca94c221ffdfcf3f672b635d"],"3409":["cl829_mtr_formal_training_entry/exec/cl1330_mt/speed_front_continue_pc_1228/records/scan_directory28.txt","2ad36012d6d9529c7c08ada04a26eab32dccb8863a128b9293e5365ae8b0f817"],"3410":["cl829_mtr_formal_training_entry/exec/cl1330_mt/speed_front_continue_pc_1228/records/names_issuance28.py","ae85af356079e5c0e447ec848d4c5aac6dff16024faceef57b042ebfd9d6cc89"],"3411":["cl829_mtr_formal_training_entry/exec/cl1330_mt/speed_front_continue_pc_1228/records/premises28.tsv","6b1085525f17e51592ef2f7d4fa0a7a29edc8fd26101367a3e6430067898c5c7"],"3412":["cl829_mtr_formal_training_entry/exec/cl1330_mt/speed_front_continue_pc_1228/records/purpose_index28.py","46082aec91a874f25c92d66a7f9815f0ec340ca317e5af45d233db8ea408ebd3"],"3413":["cl829_mtr_formal_training_entry/exec/cl1330_mt/speed_front_continue_pc_1228/records/purpose_index28.txt","a059cd0865670e8d72abc65e700d106c61b4b4e90656ba8e7487147b2f686c3f"],"3414":["cl829_mtr_formal_training_entry/exec/cl1330_mt/speed_front_continue_pc_1228/records/purpose_raw28.py","a3b68519d4ee373c9db5b5c459f738bca23488e9a86dce9a28838953bfa058ce"],"3415":["cl829_mtr_formal_training_entry/exec/cl1330_mt/speed_front_continue_pc_1228/records/purpose_raw28.txt","30fd4df500534ef9e6df89c65362a48fe08f056b7be92ae80041a7c6443d12d3"],"3416":["cl829_mtr_formal_training_entry/exec/cl1330_mt/speed_front_continue_pc_1228/records/purpose_invocation_raw28.py","9414efd05a2a5c4f7cf8f332b3d252cca3b63c799b34b8c4f9b8d97e8ebf775d"],"3417":["cl829_mtr_formal_training_entry/exec/cl1330_mt/speed_front_continue_pc_1228/records/purpose_invocation_raw28.txt","2cd1b42fb8e5614f04ed3e903f9578b5546fe41b76f6e6e1201343e880099469"],"3418":["cl829_mtr_formal_training_entry/exec/cl1330_mt/speed_front_continue_pc_1228/records/purpose_reason28.txt","f0826ad5004962b2a8e600dfbb6439d40ff470df9eb92f49874208fec5bb2d33"],"3419":["cl829_mtr_formal_training_entry/exec/cl1330_mt/speed_front_continue_pc_1228/records/purpose_change28.diff","809b0fba59f27d5955e08ab6f3c476ca1b7ba6261d23508a4f2115793ab4306a"],"3420":["cl829_mtr_formal_training_entry/exec/cl1330_mt/speed_front_continue_pc_1228/records/admin_source28.txt","5a417d03e31bc17cff85b9f7fba2bedf562cffabef14d24146b842a478856437"],"3421":["cl829_mtr_formal_training_entry/exec/cl1330_mt/speed_front_continue_pc_1228/records/source_chain28.txt","39c6c60ad867f841d87b165d286ef64ce6811eec727c948cbfdebc9b8ca1985f"],"3422":["cl829_mtr_formal_training_entry/exec/cl1330_mt/speed_front_continue_pc_1228/records/setting_directory28.txt","39dc963cb3133ae94babe164c4978dcd70c398258f4f0a709005c95db56424dc"],"3423":["cl829_mtr_formal_training_entry/exec/cl1330_mt/speed_front_continue_pc_1228/records/launch_source28.txt","ca5072164c146766c7b9a32935266aa72720f2d9e6cede3cc453c8953c694118"],"3424":["cl829_mtr_formal_training_entry/exec/cl1330_mt/speed_front_continue_pc_1228/records/context_dir28.txt","e4c9ac875922c160288b6d91562b21f665c0434e34a25324f44951f6047bf165"],"3425":["cl829_mtr_formal_training_entry/exec/cl1330_mt/speed_front_continue_pc_1228/records/independent_dir28.txt","59a3e3c12d5fae1be719827cbeea01da0f2845a4cdd5fbfb49fe6768288d768c"],"3426":["cl829_mtr_formal_training_entry/exec/cl1330_mt/speed_front_continue_pc_1228/records/authority_scope28.txt","317e792c31a5bc9c313aee79a51e3491756770c2016610b8cf511640b1d72cc3"],"3427":["cl829_mtr_formal_training_entry/exec/cl1330_mt/speed_front_pc_1228/records/scope_front28.txt","866f417fbf46f7a04ed478e0709f5871d160fe5d3a195e6d107df4da1eebf57f"],"3428":["cl829_mtr_formal_training_entry/exec/cl1330_mt/speed_front_continue_pc_1228/records/index_dispatch_source28.py","0f35ca0eb5b70b215aa1ab55819ca056e63160b3c5cc8c98fefdd9bd15cfcf19"],"3429":["cl829_mtr_formal_training_entry/exec/cl1330_mt/speed_front_continue_pc_1228/records/index_dispatch_source28.txt","bead4a36ca5f9603d47ec1f728c64e4bf52b634a8468bf9c87bced13b3258382"],"3430":["cl829_mtr_formal_training_entry/exec/cl1330_mt/speed_front_continue_pc_1228/records/restore_original_reference28.py","48a052f47ada218665c9e9d62371094467bf3507db7a8b33db8ea1868b057d3f"],"3431":["cl829_mtr_formal_training_entry/exec/cl1330_mt/speed_front_continue_pc_1228/records/restore_original_reference28.txt","2e5768c3c43538f1c95ace5bb4b95462015328133dc38be2baaecd6bf66bba5b"],"3432":["cl829_mtr_formal_training_entry/exec/cl1330_mt/speed_front_continue_pc_1228/records/issuer_cover28.py","d4bca1a9915850aefa22a8ca008a496d775fb792b6db724c0f36834b767e6903"],"3433":["cl829_mtr_formal_training_entry/exec/cl1330_mt/speed_front_continue_pc_1228/records/issuer_cover28.txt","3d5fb97c4b9e18ac44f4e023bbadb305915bdb9fb724d0e143ff93b2fe647a26"],"3434":["cl829_mtr_formal_training_entry/exec/cl1330_mt/first_read_pre06/site241/make_sign.py","48dff91aa6ff6d2562ba0e5696a16f2c9ccb0d493672798218a3afc6fb5bab37"],"3435":["cl829_mtr_formal_training_entry/exec/cl1330_mt/first_read_pre06/site241/follow.py","40f290171b10e13e6b6291a82da0fbbc426b6b3290af3d12b2643281cf4577d2"],"3436":["cl829_mtr_formal_training_entry/exec/cl1330_mt/first_read_pre06/CLAIMS_DELIVERY_PRE06_RUN_MTR_WOMD_20261226_r2.txt","ae511986df02db2ac3dca0bcec888533ea15f03f14be0dfe6d50f867f18faab8"],"3437":["cl829_mtr_formal_training_entry/exec/cl1330_mt/speed_front_continue_pc_1228/records/confirmation_roles28.py","9429dbdee7d297ebdfd2075227807d99314b4757705cdbd966fe92edcfbb93e9"],"3438":["cl829_mtr_formal_training_entry/exec/cl1330_mt/speed_front_continue_pc_1228/records/confirmation_roles28.txt","ad440d9d8d02f20229ad26c778de1909002f8e6225d9154029197c8ad119230e"],"3439":["cl829_mtr_formal_training_entry/exec/cl1330_mt/speed_front_continue_pc_1228/records/registry_root28.txt","12f14b091834c7c27ef5beadc812f0561bfb9d3f99b9e53c649b2e9aefeabd3a"],"3440":["cl829_mtr_formal_training_entry/exec/cl1330_mt/speed_front_continue_pc_1228/records/issued_root28.txt","694317a7a530521cce7c8bd8f7e874947f6f3324bb1d3dfba30c59b7dc69b586"],"3441":["cl829_mtr_formal_training_entry/exec/cl1330_mt/speed_front_continue_pc_1228/records/cover_history28.py","b66313afbe02ec579080948c67c6fd35b756fbae574a6b9c13791a7aca2cb608"],"3442":["cl829_mtr_formal_training_entry/exec/cl1330_mt/speed_front_continue_pc_1228/records/cover_history28.txt","6c62237db82fab6db4ca377fa03d4b42cbe6b448b8ed39c9f196ffedcb62610f"],"3443":["cl829_mtr_formal_training_entry/exec/cl1330_mt/first_read_pre06/CLAIMS_DELIVERY_PRE06_RUN_MTR_WOMD_20261226.txt","3c2734f76d74cc879fd260030b005c59a7e80c2d3a5272e5bbb3acff0250ff8b"]}
def classify(n):
    if n in (3400,3401,3402,3403,3252,3253,27,1800,3188,3189):return '前提1'
    if n in (3410,):return '工具 未执行草稿'
    if n in (13,3103,3120,3096):return '背景 本机原边界'
    if n in (3437,3438) or (3200<n<3350):return '前提3'
    if n in (3427,3428,3429):return '前提2、4'
    if 3412<=n<=3419 or n in (3430,3431):return '前提4'
    return '前提2'
with (rec/'premises_issuance28.tsv').open('x',encoding='utf-8') as ts:
    role('分类与陈述号','本机文件')
    role('前提4、5 本会话自己的工具元数据',session)
    for n,(fn,h) in items.items():
        file=root/fn
        role(classify(int(n))+' C'+n,file)
        if 3400<=int(n)<=3443 and int(n) not in (3434,3435,3436,3443):
            ck('PC helper retention C'+n+' '+file.name,sha(file.read_bytes()),h)
    for k in ('research-core','research-analysis'):
        role('背景 本会话已读取的第07版规范',Path.home()/'.codex/skills'/k/'SKILL.md')
    for n in [mt/'first_read_pre06',mt/'first_read_pre06/records',mt/'first_read_pre06/records/site']:
        role('前提2 仅一级名称范围 详见 locate_issuance28',n)
    role('背景 首误的工具拼接处 未生成于此，列名见 purpose_raw28',rec/'scope_front28.txt')
    for t in (sys.executable,src,rec/'document28.py',root/'cl958_reviewer_tools_v6/r3/gate_all.py'):
        role('工具',t)
    for name in ('document28_ROOT_VERSION_HANDOFF_28.txt','calls_issuance28.jsonl','scan_issuance28.txt','premises_issuance28.tsv'):
        role('前提1、5 本机记录',rec/name)
    for f in (home/'ISSUANCE_CHECKPOINT_HANDOFF_28.md',home/'CLAIMS_ISSUANCE_CHECKPOINT_HANDOFF_28.txt',rec/'document28_ISSUANCE_CHECKPOINT_HANDOFF_28.txt'):
        role('工具 截点后的文证',f)
for file in [rec/'calls_issuance28.jsonl',rec/'premises_issuance28.tsv',rec/'document28_ROOT_VERSION_HANDOFF_28.txt']:
    say('raw',file.name,sha(file.read_bytes()))
say('No live station or SSH command. Static PC sources, earlier helper metadata and administrative covers only.')
ck('after',sha(src.read_bytes()),sys.argv[1])

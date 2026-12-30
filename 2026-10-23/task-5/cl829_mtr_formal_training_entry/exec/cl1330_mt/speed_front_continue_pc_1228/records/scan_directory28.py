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


o=["MT241_PLANTED_DIRECTORY_DIAG_PC_20261228","23473ef06904ccb67def52f1ee30da4af10534acce1a62307b4aba97adf88e82","9f8a7dc4b57bc56af3a7686be4e8b844e8a27728a1fc012101c65348c8b48389"]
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
with (rec/'calls_directory28.jsonl').open('x',encoding='utf8') as log:
    for i,b in snapshot():
        if i<35810:continue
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
say('COVER own Codex response_item tool inputs from L35810 to',last,'calls',len(events),'hits',hits)
say('UNCOVERED: text match only, no expansion of shell variables, V8 stored helpers, gate internals, program I/O or operations after snapshot. Calls retained verbatim locally; supplement via premises.')
def role(n,f):print(n,str(f),sep='\t',file=ts)


links={"3200":["cl_mainline_coord_resume_20261226\\takeover\\MT241_PLANTED_DIRECTORY_DIAG_PC_20261228.md","23473ef06904ccb67def52f1ee30da4af10534acce1a62307b4aba97adf88e82"],"3201":["cl_mainline_coord_resume_20261226\\takeover\\CLAIMS_MT241_PLANTED_DIRECTORY_DIAG_PC_20261228.txt","9f8a7dc4b57bc56af3a7686be4e8b844e8a27728a1fc012101c65348c8b48389"],"3202":["cl829_mtr_formal_training_entry/exec/cl1330_mt/speed_front_continue_pc_1228/records/receive_directory28.py","5ffc8fd524ec03069e30261e7f8b8f61db128c69df54c4d74941c90729f3a822"],"3203":["cl829_mtr_formal_training_entry/exec/cl1330_mt/speed_front_continue_pc_1228/records/receive_directory28.txt","06d5754badf5fa8152dbf04ce6be13bbd2bdab9404c328e22bb10ba347cfab6d"],"3204":["cl829_mtr_formal_training_entry/exec/cl1330_mt/speed_front_continue_pc_1228/records/context_dir28.py","d44683f574ddf809c7ec36cdcaf96f21bf80ad5e1d2b647ff46f3b7a1276d8d3"],"3205":["cl829_mtr_formal_training_entry/exec/cl1330_mt/speed_front_continue_pc_1228/records/context_dir28.txt","e4c9ac875922c160288b6d91562b21f665c0434e34a25324f44951f6047bf165"],"3206":["cl829_mtr_formal_training_entry/exec/cl1330_mt/speed_front_continue_pc_1228/records/citation_dir28.py","07b3e83449afdc10c3bb266543c9f98d65a74861ece466b1de55ae3753ef5903"],"3207":["cl829_mtr_formal_training_entry/exec/cl1330_mt/speed_front_continue_pc_1228/records/citation_dir28.txt","354c0984f7946d18a1824e50fe467aebfc3ca90f4154cc4f8aa750c025a6bb95"],"3208":["cl829_mtr_formal_training_entry/exec/cl1330_mt/speed_front_continue_pc_1228/records/citation_dir28.diff","f575298ad3b49bc810e2ecbc54b7be8e85afce5c56e49878876988d2df76b4a2"],"3209":["cl829_mtr_formal_training_entry/exec/cl1330_mt/speed_front_continue_pc_1228/CUSTODY_STOP_CITED_28.md","cdf9e621e6f5b01b9a57a3ef39e60dcad6d4892d4cfddcf48a3b04d84dbd9acd"],"3210":["cl829_mtr_formal_training_entry/exec/cl1330_mt/speed_front_continue_pc_1228/CLAIMS_CUSTODY_STOP_CITED_28.txt","3168f55686746d73ab46e3cac631b45ce8b4bedb4eb35c6dca26b1a31f34086b"],"3211":["cl829_mtr_formal_training_entry/exec/cl1330_mt/speed_front_continue_pc_1228/records/directory_source28.py","8f91f6a41834b0c6f1407f8ad541ef54c500d8514525e537c5935fc8639bb031"],"3212":["cl829_mtr_formal_training_entry/exec/cl1330_mt/speed_front_continue_pc_1228/records/directory_source28.txt","3f17648bb88008a905900e4e7967d7798cbe95092f7f28fb419c195aaf670dd4"],"3213":["cl829_mtr_formal_training_entry/exec/cl1330_mt/speed_front_continue_pc_1228/records/range_directory28.txt","a56779350dd92e40b13ed3116ca75c51cc03632a91ecc2dd9440c2c46c1f1dea"],"3214":["cl829_mtr_formal_training_entry/exec/cl1330_mt/speed_front_continue_pc_1228/records/read_directory28.py","fc0a142b5678a298e6993fa7b083c7a304059e5fd606a710062b62a8652e269a"],"3215":["cl829_mtr_formal_training_entry/exec/cl1330_mt/speed_front_continue_pc_1228/records/read_directory28.txt","9471cffb76d14a6adfb2c0254e97e791fcd352db8d6af913c294030af6c822a5"],"3216":["cl829_mtr_formal_training_entry/exec/cl1330_mt/speed_front_continue_pc_1228/records/parts_directory28.py","7bb1c03187ae789b48f04a334b798aa3840cc9a2e57a31081c5e613b27d2aa69"],"3217":["cl829_mtr_formal_training_entry/exec/cl1330_mt/speed_front_continue_pc_1228/records/parts_directory28.txt","76989db97372238d9e3cafc2f62de6d823f0fad4657472314565d03c7f51b77a"],"3218":["cl829_mtr_formal_training_entry/exec/cl1330_mt/speed_front_continue_pc_1228/records/launch_source28.py","f3358f81480922010fa3e59a1f1eb50dbbab2957abdd9c6e53a42c43fb3b0000"],"3219":["cl829_mtr_formal_training_entry/exec/cl1330_mt/speed_front_continue_pc_1228/records/launch_source28.txt","ca5072164c146766c7b9a32935266aa72720f2d9e6cede3cc453c8953c694118"],"3220":["cl829_mtr_formal_training_entry/exec/cl1330_mt/speed_front_continue_pc_1228/records/setting_directory28.py","79e732501eb1da49789567927df75ed93eefb965d870da1d6158b1cd55717338"],"3221":["cl829_mtr_formal_training_entry/exec/cl1330_mt/speed_front_continue_pc_1228/records/setting_directory28.txt","39dc963cb3133ae94babe164c4978dcd70c398258f4f0a709005c95db56424dc"],"3222":["cl829_mtr_formal_training_entry/exec/cl1330_mt/speed_front_continue_pc_1228/records/independent_dir28.py","6d054f4244eff28a950323985e19a30b35b3ce743f94c187f78b270c840d5b8d"],"3223":["cl829_mtr_formal_training_entry/exec/cl1330_mt/speed_front_continue_pc_1228/records/independent_dir28.txt","59a3e3c12d5fae1be719827cbeea01da0f2845a4cdd5fbfb49fe6768288d768c"],"3224":["cl829_mtr_formal_training_entry/exec/cl1330_mt/speed_front_continue_pc_1228/records/source_chain28.py","45c024272c2a969182e1980086618cf104f5ca70191dfb3713e8106978db940e"],"3225":["cl829_mtr_formal_training_entry/exec/cl1330_mt/speed_front_continue_pc_1228/records/source_chain28.txt","39c6c60ad867f841d87b165d286ef64ce6811eec727c948cbfdebc9b8ca1985f"],"3226":["cl829_mtr_formal_training_entry/exec/cl1330_mt/speed_front_continue_pc_1228/admission28.py","f21271d1f40c0227b0bace3353a77a05008bc77bf4890f6a71f887094535796c"],"3227":["cl829_mtr_formal_training_entry/exec/cl1330_mt/speed_front_continue_pc_1228/records/check_ingress28.py","1f02f89766b7a3c056934be40e80ed107fec578d38244f4b105b1673a2d1df8f"],"3228":["cl829_mtr_formal_training_entry/exec/cl1330_mt/speed_front_continue_pc_1228/PLAN_INGRESS_28.md","a2db7c98a266e9160e757466635bb4052bec044f4178dcc873ba231578df66a3"],"3229":["cl829_mtr_formal_training_entry/exec/cl1330_mt/speed_front_continue_pc_1228/CLAIMS_PLAN_INGRESS_28.txt","b23046a9fbdf872ed2edc360b69102af5c44399c4ee8fba7b5aa15df250173df"],"3230":["cl829_mtr_formal_training_entry/exec/cl1330_mt/speed_front_continue_pc_1228/records/check_ingress28.txt","7e74a7321c6cdbb01fd35b1571eebcba5db1e26992a57147608bd5a21b9196ae"],"3231":["cl829_mtr_formal_training_entry/exec/cl1330_mt/speed_front_continue_pc_1228/records/admin_contract28.json","8b7fbec7ac5ce04c3cafbfff53569e2278587f221f9788e4751d25b436f930fa"],"3232":["cl829_mtr_formal_training_entry/exec/cl1330_mt/first_read_pre06/site241/b02_start.part","ea8108270ed21137f6f2182f0866715218e72f87e82876240f0de59ef1c9e17b"],"3233":["cl829_mtr_formal_training_entry/exec/cl1330_mt/first_read_pre06/site241/c01_fetch.sh","08dc5446955bb5aae48c8ead6c9c475417317f07e1a720c2bcfbca9999af2d7f"],"3234":["cl829_mtr_formal_training_entry/exec/cl1330_mt/first_read_pre06/rehearsal/pre06_54.py","e6192f7d36ee5cea1c0d4cd8ade9304f5025a35f29f1ab103247a6cfffe5a363"],"3235":["cl829_mtr_formal_training_entry/exec/cl1330_mt/first_read_pre06/rehearsal/issue41.py","3ab8e081dde0f74f2c1db46a75f76fc68eb66fe09cb55601ad8c51d87f81385a"],"3236":["cl829_mtr_formal_training_entry/exec/cl1330_mt/first_read_pre06/site241/fill_design.py","34a07d50b38cc8fae3979a40f26b60ed2a252e3cb4bf00b4155e24534037cae1"]}
groups={3200:1,3201:1,3202:1,3203:1,3204:1,3205:1,
        **{i:2 for i in range(3206,3211)},**{i:3 for i in range(3211,3226)},
        **{i:4 for i in range(3226,3232)},**{i:3 for i in range(3232,3237)}}
for num,(file,h) in links.items():
    ck('retained C'+num+' '+Path(file).name,sha((root/file).read_bytes()),h)
def claimset(f):
    rows=f.read_text(encoding='utf-8-sig').splitlines()
    return {w[0]:root/w[2][3:] for w in (line.split(' | ') for line in rows)
            if len(w)==4 and w[1]=='sha' and w[2].startswith('T5'+chr(92))}
for name in ['check_ingress28','read_directory28','parts_directory28','source_chain28','independent_dir28','directory_source28','context_dir28']:
    v=(rec/(name+'.txt')).read_text(encoding='utf8').splitlines()
    say('line census',name,len(v),'with observed and expected',sum('observed' in l and 'expected' in l for l in v))
    for i,l in enumerate(v,1):
        if any(token in l for token in [' disposition observed','root_ok observed','name_ok observed','seed_ok observed','separators_ok observed','first_difference_0 observed','exact observed','RESULT: PASS','PC component at ordinal','b02_start.part 20','b02_start.part 21','prior refusal 8','C3094 151','C3102 86','C3098 168','C3100 84','pre06_54.py 126','pre06_54.py 102']):
            say('locator',name,i,l[:75])
for file in ['PLAN_INGRESS_28','CUSTODY_STOP_CITED_28']:
    f=rec/('document28_'+file+'.txt')
    say('gate log',f.name,sha(f.read_bytes()))
x=json.loads((rec/'admin_contract28.json').read_bytes())
ck('PC-only request state',(x['status'],x['authorization']),('UNSENT_PC_SPECIFICATION_ONLY',None))
request=x['first_request_for_review']
ck('administrative intake only',[request[k] for k in ['opens_check_or_handed','opens_blank_or_formal','opens_other_material']],[0,0,0])
ck('same visit role order',x['later_same_visit_only_if_separately_admitted']['order'],['planted','blank','formal'])
with (rec/'premises_directory28.tsv').open('x',encoding='utf8') as ts:
    role('分类与陈述编号','本机文件')
    role('前提5 Codex 会话记录',session)
    for n,(path,h) in links.items():role('前提'+str(groups[int(n)])+' C'+n,root/path)
    for k,(path,h) in tab.items():role('前提1 续单 '+k,path)
    for k,path in claimset(home/'PLAN_INGRESS_28.md').items():
        if int(k[1:])<3200:role('前提4 计划引用 '+k,path)
    for k,path in claimset(home/'CUSTODY_STOP_CITED_28.md').items():
        role('前提2 旧停报文证依赖 '+k,path)
    role('前提3 单次读取，副本仅原岗',mt/'first_read_pre06/records/site/final/planted__root__admin__HANDED_20261006.json')
    role('前提3 原端专用行政证，仅本人受托范围',rec/'admin_directory_original28.json')
    role('前提3 原模板定位',mt/'first_read_pre06/records/ed_b01.py')
    role('前提3 原模板旧版，仅解释来源',mt/'first_read_pre06/site241/b01_start.part')
    for f in ['records/ed_54.py','site241/pack53.py']:
        role('背景 本机模板追溯',mt/'first_read_pre06'/f)
    for f in ['scan_continue28.py','initial28.txt','admin_source28.txt','lineage_fixed28.txt','schema28.txt','qualify28.txt','software_titles28.txt','issuer_read28.txt','provenance28.txt','stop_diag28.py','fixture28.py','check_front28.py','document28_STOP_FRONT_ORIGIN_28.txt']:
        role('背景 旧证或源码，未重跑',rec/f)
    for p in ['research-core','research-analysis']:role('工具',Path.home()/'.codex/skills'/p/'SKILL.md')
    for p in [mt/'speed_front_pc_1228/records/receive_continue28.py',rec/'document28.py',
              root/'cl958_reviewer_tools_v6/r3/gate_all.py',Path(sys.executable),src]:role('工具',p)
    for n in ['document28_CUSTODY_STOP_CITED_28.txt','document28_PLAN_INGRESS_28.txt',
              'scan_directory28.txt','calls_directory28.jsonl','premises_directory28.tsv']:
        role('前提5 或前提2、4 文证日志',rec/n)
    for f in sorted((rec/'ingress_fixtures28').rglob('*')):role('背景 仅自造隔离目录',f)
    for f in ['RELAY_AND_PATH_28.md','CLAIMS_RELAY_AND_PATH_28.txt','records/document28_RELAY_AND_PATH_28.txt']:
        role('工具 扫描截点后本报告与文证',home/f)
for f in [rec/'calls_directory28.jsonl',rec/'premises_directory28.tsv']:
    say('raw',f.name,sha(f.read_bytes()))
say('No field activity. No SSH commands, server observations or new remote operation logs. Subdirectories enumerated only in this new synthetic fixture tree.')
ck('after',sha(src.read_bytes()),sys.argv[1])

from pathlib import Path
import hashlib
D=Path(__file__).resolve().parent
T=D.parents[1]
R=D/'records'
def ck(k,x,y):
    print(k,'observed',x,'expected',y,flush=True)
    if x!=y: raise SystemExit(1)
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
ref={
 "13": [
  "cl_mainline_coord_resume_20261226/takeover/OWNER_1308_20261226.txt",
  "e34f0cf9e8b47067a833482453165a66d11e18ac4a7a7d80835c97f396405a0c"
 ],
 "27": [
  "cl_mainline_operations_20261222/REVIEW_RELEASE_07.tsv",
  "36fc431684cd438b7fb9f5c3fb77fdb5952229055c80b4f627df288c56577c6b"
 ],
 "1800": [
  "cl635_skills_release_active/DISPATCH_CHECK_DISCIPLINE_v4.md",
  "32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd"
 ],
 "3800": [
  "cl_mainline_coord_resume_20261226/takeover/records/owner_main_29.json",
  "6385031bacec1b8a57184a80a35c35d97a4648e54133567a4d48833d3f4e6c20"
 ],
 "3895": [
  "cl131_post_seed2_tools/phase_b/ssh_log.py",
  "a921bbcccfaa8e6647291d72f8651666ff7786c9a075389d73f832d0a3abe3a2"
 ],
 "3924": [
  "cl_mainline_coord_resume_20261226/takeover/EXECUTE_AB_AUX_29M_r3.md",
  "690404ba7e54af3d63ca1e6a7b62c07944dab4c2e4e0fe87f59c344fed741232"
 ],
 "3925": [
  "cl_mainline_coord_resume_20261226/takeover/CLAIMS_EXECUTE_AB_AUX_29M_r3.txt",
  "16f27ffedaa39e6a0bf7b3f9127f2b6e333bffb995944c36171272f22a06b713"
 ],
 "4038": [
  "cl_mainline_coord_resume_20261226/takeover/records/owner_primary29h.json",
  "e3fe5bdd6b7acfcc5bb8a567a8ebd15bbb4f2e249324daa20b4403d64375e4d2"
 ],
 "5100": [
  "cl_mainline_coord_resume_20261226/takeover/ORDER_SEPARATE_CELLS_29C.md",
  "017b2aa7378f5f0517b34a5918799eba59b5c274cbab0d2a78544041557340f0"
 ],
 "5114": [
  "cl_mainline_coord_resume_20261226/takeover/records/owner_aux_29l.json",
  "6e26bd29e13ba275e853521550eb6cdafb2dfff7461a13347aebe4d4432e14df"
 ],
 "5121": [
  "cl_mainline_coord_resume_20261226/takeover/aux_ratio_29b/ratio29.py",
  "35465665c28881e8ad9c2d6765aa79ae796e5289b485e5e818e582c127e9f03a"
 ],
 "5123": [
  "cl1329_keyan11/aux_nd_28k_pass/one_pass_k.py",
  "fe0e0479c1818d461e14b99e179bdf5ab442fc9530a947c8247959ef40364b0c"
 ],
 "5124": [
  "cl1329_keyan11/aux_nd_28k/cell_k.py",
  "3f559c49fd04d6a78706f9e90e926a779ba7b8c3fef506373038601ca86c0cea"
 ],
 "5125": [
  "cl1329_keyan11/aux_nd_28j/cells_j.py",
  "8a01bf3f1f27059ad9cd60c35b520d67763ab5daf7e9cd01727ed2ce356b4825"
 ],
 "5160": [
  "cl_mainline_coord_resume_20261226/takeover/DISPATCH_AUX_PARALLEL_29L.md",
  "4c9fe8cf9fa5fb2584e53668eb9e236887da3719c91a0ebcc02d11ffb9237f41"
 ],
 "5161": [
  "cl_mainline_coord_resume_20261226/takeover/CLAIMS_DISPATCH_AUX_PARALLEL_29L.txt",
  "e40b14edeea9eac7f7de41138c58d6ef7e41a8c819a476aaa501ce653371bf76"
 ],
 "5231": [
  "cl_mainline_coord_resume_20261226/takeover/aux_29l_ratio/adapter29l.py",
  "8c68e126edbcc8b00b3f0154b284409c3826c0f751add9de5c60c611ba4eab3a"
 ],
 "5251": [
  "cl1329_keyan11/aux_29l/entry29l.py",
  "fbbb897f5dd741dbe5716b3ae1bfd7f833d9787ec6a1371b3072a0c163bbc55a"
 ],
 "5252": [
  "cl1329_keyan11/four_tables_28g/job_g.py",
  "05be78b70391f69de32b0e3f7218d4a540490dcd76048a3282d80fe0963f5625"
 ],
 "5262": [
  "cl_mainline_coord_resume_20261226/takeover/RECEIPT_WOMD_THREE_28G_COMPLETE_r3.md",
  "f61d355c40e1d18748d990cc66eb88c87149a90d73cdd7435490aff1c733d4ec"
 ],
 "5263": [
  "cl_mainline_coord_resume_20261226/takeover/CLAIMS_RECEIPT_WOMD_THREE_28G_COMPLETE_r3.txt",
  "6ad4f3a2d9483238ec02c9a7fbe2d635dc03257ed90052cf04a4c938189a534c"
 ],
 "5307": [
  "cl436_womd_reader_implementation/s12/records/aux_29l/autobot_projection_29l.py",
  "2f72545e64663eeb69f93cd0dd532649835b7266d2ccf6fa6cc3416862384853"
 ],
 "5322": [
  "cl1329_keyan11/aux_29l/request_ab29l.py",
  "194efd0c9f8c2554965f050ef23a3fa7b855c278a5b39b83064fbee99382a597"
 ],
 "5327": [
  "cl1329_keyan11/aux_28i/aux_i.py",
  "b4aad771745c648c6fbb386d8fd145bce77410f14ea8af315e5b3c130dfa608d"
 ],
 "5410": [
  "cl1329_keyan11/aux_29l_site/site_nd_v2.py",
  "2bd922c8dde0dc2af86d9ff6d24bfb37742456415c5a72a24eb477cfa74b4eb0"
 ],
 "5411": [
  "cl1329_keyan11/aux_29l_site/axis_nd.py",
  "3508efe3b18b1c30384c01a2570ffc3524cddb5a6d237052afe4a1461dc8cac4"
 ],
 "5414": [
  "cl1329_keyan11/aux_29l_site/receive_nd_v2.py",
  "e8cde34c0a8de18dcbd673e94df9c2d25dc57bb8e2b52e60dc5a3f6576bcab66"
 ],
 "5415": [
  "cl1329_keyan11/aux_29l_site/old_draw.py",
  "019c2de0b15346aac955d8850ade533d8d8c44fb93b6f2c3577f4485adca927f"
 ],
 "5422": [
  "cl1329_keyan11/aux_28i_key/aux_i_key.py",
  "125b82840ba47b5e19b8c41662f1c2d5951db21c70798c82970428a7d61e6dfd"
 ],
 "5423": [
  "cl1329_keyan11/aux_nd_28j/reuse_j.py",
  "1c9395538b0e3777ae27cdc7b37aeaa62680154b0364e581a4d453aa150853a0"
 ],
 "5455": [
  "cl_mainline_coord_resume_20261226/takeover/EXECUTE_NDP_A25_A27_29L_r5.md",
  "3135757a1a085c55cac9e0648fe4323d72f668ca224db0af8980ee9cf70d7a51"
 ],
 "5505": [
  "cl131_post_seed2_tools/phase_b/ssh_log/12808_10.4.42.241/meta.json",
  "08f9c21dc755995dd6cbb53a21648eda599eebd54f2b51c013958a189436c6a9"
 ],
 "5509": [
  "cl1329_keyan11/aux_29l_site/records/admin_nd_site.json",
  "40d11ed4862c6221f5a7aa641f00ac65d98bcd70e390d8806d209ee80f34480c"
 ],
 "5514": [
  "cl1329_keyan11/aux_29l_site/records/HANDOFF_ND01.md",
  "1f8107ecc3b963399d1abdc319ce4eb4d8e6db0e67a46c28e186e357b443e96d"
 ],
 "5515": [
  "cl1329_keyan11/aux_29l_site/records/CLAIMS_HANDOFF_ND01.txt",
  "3392b579dd096a50c6cc60a591fbc7ac1ca4c38794a65e27835b6424d3fbec10"
 ],
 "5517": [
  "cl_mainline_coord_resume_20261226/takeover/records/check_ND_29L.txt",
  "3dca6548693a383616660e2799b7b62a6fa5e9d13f217bbff46e2a5ebb628a7c"
 ],
 "5539": [
  "cl_mainline_coord_resume_20261226/takeover/records/P12_scope_29K_09.txt",
  "121df5c6b8adecf42066a428153e80550ae30d1319db6982c245271ed685ac4c"
 ],
 "5600": [
  "cl436_womd_reader_implementation/s12/records/aux_29l_envelope/HANDOFF_AB_29L_ENVELOPE_r2.md",
  "4c46f3c1e1e026d26ae386652d1511ca6f26827fa1c227d656ae547de5dbc720"
 ],
 "5601": [
  "cl436_womd_reader_implementation/s12/records/aux_29l_envelope/CLAIMS_HANDOFF_AB_29L_ENVELOPE_r2.txt",
  "6d70e95d3b7e798f0ec767f5fc5b0b0e48e0cc3b98ca099fa4c33da0bff54cad"
 ],
 "5602": [
  "cl436_womd_reader_implementation/s12/records/aux_29l_envelope/PACKAGE_AB.json",
  "42b6ba0b2ef48125eed759a60d7e72d543a4d862348837f270ddd95fb84040e7"
 ],
 "5603": [
  "cl436_womd_reader_implementation/s12/records/aux_29l_envelope/request_ab_once.sh",
  "00015020b3acb09f0a1227e2a737bbbc389ae704594c07c067e6709e6eb6727d"
 ],
 "5604": [
  "cl436_womd_reader_implementation/s12/records/aux_29l_envelope/receive_ab_once.py",
  "cdcaa64e11fee14a03a446af2f2ab6243496a230e1b67bdf61cf1be0e55791e0"
 ],
 "5605": [
  "cl436_womd_reader_implementation/s12/records/aux_29l_envelope/records/envelope_e.stdout.txt",
  "a8d1e17133a0f7186db1dcb140c6dd618f518e5caffa54e00f3f443034e15d6e"
 ],
 "5606": [
  "cl436_womd_reader_implementation/s12/records/aux_29l_envelope/records/command_scope_ab.txt",
  "399e7b8024599604f7b67284ce2c898ccf256124b1a466d1723fead9a0ed5e71"
 ],
 "5607": [
  "cl436_womd_reader_implementation/s12/records/aux_29l_envelope/site_ab.py",
  "22e603e4e037ad7ee98e054d83aaa9bd96abce74a4f86d695a3da1e8cd006f50"
 ],
 "5608": [
  "cl436_womd_reader_implementation/s12/records/aux_29l_envelope/assemble_ab.py",
  "b239016bd7a7eb012eaafa61dac98a41dc25f0092c61d7e7258a9b50ec48a4fb"
 ],
 "5609": [
  "cl436_womd_reader_implementation/s12/records/aux_29l_envelope/records/draw.stdout.txt",
  "58751b47bb645da99bec6a655dcb70da5ef3ccfc702c5607628494ad32a31460"
 ],
 "5610": [
  "cl436_womd_reader_implementation/s12/records/aux_29l_envelope/check_envelope_ab.py",
  "186822d0b2ac6b10f04f3be007bd2155e5cc1305156d43100a0c6963cbbc2235"
 ],
 "5611": [
  "cl436_womd_reader_implementation/s12/records/aux_29l/remaining/bridge_ab29l.py",
  "d2fc05134905bbe498e3085dd8f3040d41c380be3956012a76ad52935d500367"
 ],
 "5612": [
  "cl_mainline_coord_resume_20261226/takeover/check_ab_envelope_29m.py",
  "329faca8aaedfdf7ccb7fcacee0de879dc4f506c7042c9674ef2012e8f2b8761"
 ],
 "5613": [
  "cl_mainline_coord_resume_20261226/takeover/records/check_ab_envelope_29m.txt",
  "63fc1619d39a2db4bc9bb9a43b56d38c1dfe10d261ea37248ae35b65801fe5cf"
 ],
 "5614": [
  "cl1329_keyan11/aux_29l_site/HANDOFF_ABWF_PC.md",
  "4756c002116eb82f8555badebd0445c54e085ce5ce051144ce57308aa3dabf31"
 ],
 "5615": [
  "cl1329_keyan11/aux_29l_site/CLAIMS_HANDOFF_ABWF_PC.txt",
  "dc674669c8a0a8ee3121be449abd162ce67d9e24131e617de22611e3a8e9c7ff"
 ],
 "40010": [
  "cl436_womd_reader_implementation/s12/records/aux_29l_envelope/worker_ab.py",
  "9a1bb060cf9adb536d5907cfb0904ee714d2bf844af212ca58c28a722eb6f3cb"
 ],
 "40028": [
  "cl436_womd_reader_implementation/s12/records/aux_29l_envelope/PLAN_DRAW_BINDING.md",
  "5522ad6bbd91f4e68fc00ebafe399c0adf9e85d0293ed3ea1775b3a2fcd95052"
 ],
 "40029": [
  "cl436_womd_reader_implementation/s12/records/aux_29l_envelope/PLAN_ENVELOPE_AB.md",
  "52576747c0bfa8dc29d2935b17789103423e5df4f6f11c34940dc6554cd24747"
 ],
 "40037": [
  "cl436_womd_reader_implementation/s12/records/aux_29l_envelope/records/envelope_e.stderr.txt",
  "e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855"
 ],
 "40038": [
  "cl436_womd_reader_implementation/s12/records/aux_29l_envelope/records/envelope_e.exit.txt",
  "9a271f2a916b0b6ee6cecb2426f0b3206ef074578be55d9bc94f6f3fe3ab86aa"
 ]
}
def raw(i):
    p,h=ref[str(i)]
    return read(T/p,h)
import datetime,ast,re,json,os,stat
def digest(x):return hashlib.sha256(x).hexdigest()
def data(i):return (T/ref[str(i)][0]).read_bytes()
def value(code,k):
    x,=[n for n in ast.parse(code).body if isinstance(n,ast.Assign) and getattr(n.targets[0],'id',None)==k]
    return ast.literal_eval(x.value)
def pin(i):return ref[str(i)][1]
body={}
for i in (3924,5600,5160,5262,5514,5614):
    body[i]='\n'.join(pair(T/ref[str(i)][0],pin(i),pin(i+1)))
for i in ref:
    if int(i) not in body:body[int(i)]='\n'.join(raw(i))
for i in (13,27,1800,3800,3895,4038,5100,5160,5161,5262,5307,5322,5411,5415,5455,5505,5514,5517,5539,5600,5601,5602,5603,5604,5605,5606,5607,5608,5609,5610,5611,5612,5613,5614,5615):
    row,=[x for x in body[3924].splitlines() if x.startswith('C'+str(i)+' | ')]
    _,kind,f,h=row.split(' | ')
    ck('r3 C'+str(i),(f[3:].replace(chr(92),'/'),h,kind),(*ref[str(i)],'exec' if i in (3895,5603,5604) else 'sha'))
for line in body[27].splitlines():
    name,h=line.split()
    if name in ('research-core','research-analysis'):
        ck(name,digest((Path('C:/Users/12254/.codex/skills')/name/'SKILL.md').read_bytes()),h)
for i,key in ((13,'工程、排期、资源和验收你代批'),(3800,'同意 A25、A26、A27 三项，分格独立交付'),(3800,'不要为此单独开流'),(5114,'可以并行跑就并行跑'),(3924,'同一原统计保管岗科研（11）'),(5262,'12762')):
    ck('authorization C'+str(i)+' '+key,key in body[i],True)
for i,count in ((5613,37),(5517,17)):
    ck('review C'+str(i),body[i].strip().splitlines()[-1],'ACCEPTED_CHECK '+str(count))
p=value(body[5612],'pins')
ck('reviewed count',len(p),37)
for key,(name,h) in p.items():
    ck('review source '+key,[name.replace(chr(92),'/'),h]==ref[key],True)
prior=json.loads(body[5509]);meta=json.loads(body[5505])
ck('original control only',(prior['order'],prior['n'],prior['state'],prior['rc'],meta['n'],meta['rc'],prior['request']==meta['request_sha256']),('AUX29L-ND01',12808,'STORED',0,12808,0,True))
ck('prior envelope local exit',(body[40038].strip(),len(data(40037))),('0',0))
for key in ('local_shell_syntax','receiver_only_administrative','full_new_envelope','only_authorized_input_reads','control_receipt','wrong_axis','changed_arm','actual_audit_hook_denies_unlisted_open'):
    ck('verified test '+key,any(l.startswith(key+': observed=') and 'expected=' in l for l in body[5605].splitlines()),True)
command='python -IB -X utf8 cl436_womd_reader_implementation/s12/records/aux_29l_envelope/receive_ab_once.py AUX29L-AB01 00015020b3acb09f0a1227e2a737bbbc389ae704594c07c067e6709e6eb6727d'
ck('unique command (r3, handoff)',(body[3924].count(command),body[5600].count(command)),(1,1))
sh=data(5603)
head,rest=sh.split(b"cat > worker.py <<'END_29L_AB'\n")
work,tail=rest.split(b'END_29L_AB\n')
pack=json.loads(body[5602])
ck('identity',(pack['order'],pack['request_sha256']==pin(5603),pack['receiver_sha256']==pin(5604),pack['worker_sha256']==digest(work),work==data(40010)),('AUX29L-AB01',True,True,True,True))
ck('draw',value(work,'expected_draw')==pack['draw_sha256']==body[5609].strip().split()[-1],True)
mods=value(work,'modules')
origin=value(body[5612],'sources')
ck('module count and distinct names',(len(mods),len(origin),{m[0] for m in mods}==set(origin),{m[0]+'.py' for m in mods}==set(pack['members'])),(16,16,True,True))
for name,b,h in mods:
    if name=='receipt_projection':
        names={'TOKEN','SEP','END','nonspace','string_end','skip','limits','structure','pick'}
        nodes=[a for a in ast.parse(body[5410]).body if getattr(a,'name',None) in names or isinstance(a,ast.Assign) and getattr(a.targets[0],'id',None) in names]
        ok=len(nodes)==len(names) and list(map(ast.dump,nodes))==list(map(ast.dump,ast.parse(b).body[2:]))
    else:ok=b==data(origin[name])
    ck(name,(digest(b)==h==pack['members'][name+'.py'],ok),(True,True))
paths=value(work,'locations')
ck('authorized domain only',paths[:2]==(value(body[5252],'AB_ROOT'),value(body[5252],'ROOT')+'/receipt.json') and paths[2].endswith('/AUX29L-ND01/receipt.json') and paths[3].endswith('/AUX29L-AB01') and all(x in body[3924] for x in (paths[0],str(Path(paths[1]).parent).replace(chr(92),'/'),paths[2].rsplit('/',1)[0],paths[3])),True)
ck('head help',head.splitlines()[:2],[b'set -eu',b'nvidia-smi --help >/dev/null 2>&1 || exit $?'])
for t in ('timeout 3600s nice -n 19','CUDA_VISIBLE_DEVICES= OMP_NUM_THREADS=1','AUX29L-AB01 STORED',digest(work)):
    ck('worker control',t.encode() in tail,True)
for word in ('a.st_nlink == 1','reader.used == set(MEMBERS)','support=None','axis_nd.restore','axis-post','draw-binding','write-closure'):
    ck('worker check '+word,word in body[5607],True)
for name in ('DENY','RM'):
    a,=[n for n in ast.parse(body[3895]).body if isinstance(n,ast.Assign) and getattr(n.targets[0],'id',None)==name]
    ck('wrapper '+name,bool(re.search(ast.literal_eval(a.value.args[0]),sh.decode('ascii'))),False)
rc=body[5414]
for a,b in [('29L NDPNet','29L AutoBot'),('AUX29L-ND01','AUX29L-AB01'),('D.parents[1]','D.parents[3]'),('request_nd_v2.sh','request_ab_once.sh'),('claimed_nd_site.json','claimed_ab_site.json'),('admin_nd_site.json','admin_ab_site.json'),(value(rc,'PIN'),pin(5603)),(",result['n'],result['end']",'')]:
    rc=rc.replace(a,b)
ck('single accepted receiver',rc==body[5604] and rc.count('subprocess.run(')==1 and value(rc,'WRAP')==pin(3895),True)
E=(T/ref['5604'][0]).parent
ck('wrapper path',E.parents[3]==T and E.resolve()==E,True)
ck('receipt directory',(E/'records').is_dir() and (E/'records').resolve()==E/'records',True)
for i in (3895,5603,5604):
    x=T/ref[str(i)][0]
    st=x.lstat()
    ck('ordinary '+str(i),(x.resolve()==x,stat.S_ISREG(st.st_mode),st.st_nlink,digest(x.read_bytes())==pin(i)),(True,True,1,True))
for d,names in ((E/'records',('claimed_ab_site.json','admin_ab_site.json')),(R,('number_ab01_m.txt','console_ab01_m.txt','after_ab01_m.txt'))):
    for f in names:ck('unoccupied '+f,os.path.lexists(d/f),False)
log=(T/ref['3895'][0]).parent/'ssh_log'
seq=[d.name for d in log.iterdir() if d.is_dir()]
n=len(seq)+1
print('NEXT_NUMBER',n)
ck('free predicted slot',any(v.startswith('%04d_'%n) for v in seq),False)
now=datetime.datetime.now(datetime.timezone(datetime.timedelta(hours=8))).isoformat()
print('observed Taipei',now,'expected 2026-12-29 12:36 through before 13:05')
ck('time window','2026-12-29T12:36'<=now<'2026-12-29T13:05',True)
print('RESULT: PASS')

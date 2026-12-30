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
 "3770": [
  "cl1329_keyan11/aux_29l_site/HANDOFF_ND_SITE_V2.md",
  "5a61fa48b463b0b36b7fdd9b2759171f98c031559ebde120681dd8c0c12576c8"
 ],
 "3771": [
  "cl1329_keyan11/aux_29l_site/CLAIMS_HANDOFF_ND_SITE_V2.txt",
  "39c1910da1ffec76a143478a98e6496569b4d8fb7d6129a4b05a4637b2f670f7"
 ],
 "3800": [
  "cl_mainline_coord_resume_20261226/takeover/records/owner_main_29.json",
  "6385031bacec1b8a57184a80a35c35d97a4648e54133567a4d48833d3f4e6c20"
 ],
 "3895": [
  "cl131_post_seed2_tools/phase_b/ssh_log.py",
  "a921bbcccfaa8e6647291d72f8651666ff7786c9a075389d73f832d0a3abe3a2"
 ],
 "3931": [
  "cl1329_keyan11/aux_29l_site/records/number_ab01_m.txt",
  "506936e2bcc165154f43de58e81cac358c766e01cfd8eb6123292167e9b65df5"
 ],
 "3934": [
  "cl1329_keyan11/aux_29l_site/records/after_ab01_m.txt",
  "671b40255c8a8ede391ea5b96f745ebe3059f52dc51d019c3b0167607d3d000a"
 ],
 "3936": [
  "cl436_womd_reader_implementation/s12/records/aux_29l_envelope/records/admin_ab_site.json",
  "9bbf3045022a3d5a6f6d98f2caa8a1338b8577cd4ee828b386b56ae62f8cccf2"
 ],
 "3950": [
  "cl_mainline_coord_resume_20261226/takeover/EXECUTE_WF_AUX_29M.md",
  "9bc3b27d939df26a95d64a39c25e6908883661812c43549dbd9dfa40ebf9576e"
 ],
 "3951": [
  "cl_mainline_coord_resume_20261226/takeover/CLAIMS_EXECUTE_WF_AUX_29M.txt",
  "09f54f17445d4e225a55cc84a10d62f9af869a0914a5ec8e22d3b39071dffd9e"
 ],
 "3954": [
  "cl1329_keyan11/aux_29l_site/records/wf01_display_stop.txt",
  "d06884f116163e7c42342a1dec64645d7df8a810506a8853a7c5c3fc96443425"
 ],
 "3955": [
  "cl1329_keyan11/aux_29l_site/records/wf01_display_source.txt",
  "7fd8d09beb1a0a969369ad5bdd3448b263445c07920336de7bb80b71110d8795"
 ],
 "3957": [
  "cl1329_keyan11/aux_29l_site/records/raw_wf_display_m.txt",
  "72489f116c834d21bd235141262dfb1046e9671519177de6d663d55763e78e37"
 ],
 "3959": [
  "cl1329_keyan11/aux_29l_site/records/wf01_display_v2.js",
  "6e4b79d352969dba1fe2c77eac75bdfc70843b6fd668c3a5926069e02648f968"
 ],
 "3960": [
  "cl1329_keyan11/aux_29l_site/records/wf01_display.diff",
  "c511d675b4af4ff5849327c02cb52d6cc2e557e8d051e03ff748b227f3ce1256"
 ],
 "3961": [
  "cl1329_keyan11/aux_29l_site/records/display_wf01_v2.txt",
  "1aee9e56defae4265642cdc2b9bb6fd712d0a6db6162785b9f70f21cd6f95241"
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
 "5323": [
  "cl1329_keyan11/aux_29l/request_wf29l.py",
  "1353dd9e7b2d0c6fdc11f3a201837e35fdb71fcaf16908b348d1085018e332ce"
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
 "5413": [
  "cl1329_keyan11/aux_29l_site/request_nd_v2.sh",
  "5b86eeabe19f6351034086ee6e213b78485c9d42d2dadefd8bd780d35750bee5"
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
 "5512": [
  "cl1328_wf_origin/aux_29l/site_only/HANDOFF_WF_SITE_29L.md",
  "35311f605011ff803f10e6a94e151e69e98a83d9b1b8113ffb13a9b89abca583"
 ],
 "5513": [
  "cl1328_wf_origin/aux_29l/site_only/CLAIMS_HANDOFF_WF_SITE_29L.txt",
  "91403f6297db2c73a24db568b84564b339c0c299cab93ec78b2bae313f158bf3"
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
 "5614": [
  "cl1329_keyan11/aux_29l_site/HANDOFF_ABWF_PC.md",
  "4756c002116eb82f8555badebd0445c54e085ce5ce051144ce57308aa3dabf31"
 ],
 "5615": [
  "cl1329_keyan11/aux_29l_site/CLAIMS_HANDOFF_ABWF_PC.txt",
  "dc674669c8a0a8ee3121be449abd162ce67d9e24131e617de22611e3a8e9c7ff"
 ],
 "5630": [
  "cl1328_wf_origin/aux_29l_envelope/HANDOFF_WF01_ENVELOPE.md",
  "0f86f6fdac5abb669838958e11adfbb13480d7b2516844067750c35f4c54a870"
 ],
 "5631": [
  "cl1328_wf_origin/aux_29l_envelope/CLAIMS_HANDOFF_WF01_ENVELOPE.txt",
  "9f754509990ced608c83b77823baca82f62b0921fc8cd2917a9f935f3bdcaa1f"
 ],
 "5632": [
  "cl1328_wf_origin/aux_29l_envelope/records/worker_sources.tsv",
  "75ce3af3e50ce12c453a7598fb3bc34a176022985a29ed1999404ac986e8333a"
 ],
 "5633": [
  "cl1328_wf_origin/aux_29l_envelope/request_wf01.sh",
  "0954f63a71109606cac19098c8b3f9c20b3fc0281039da54946d1c5c737f6542"
 ],
 "5634": [
  "cl1328_wf_origin/aux_29l_envelope/receive_wf01.py",
  "0b50904791d66ce759b35b7c12ab544ca7e9540582e1168fab328678636e99f8"
 ],
 "5635": [
  "cl1328_wf_origin/aux_29l_envelope/site_wf01.py",
  "1de067d9a45b60fc680cc9f8c3720bbba7daa48ebabab7f7681f1812287f0303"
 ],
 "5636": [
  "cl1328_wf_origin/aux_29l_envelope/assemble_wf01.py",
  "576361f36c670102072c7e46d4245edcf8bfd694297b98e45b1b0719bf32d96d"
 ],
 "5637": [
  "cl1328_wf_origin/aux_29l_envelope/records/validate_wf01.txt",
  "d6deba25f425c2ddef25efdbbbd64d1ac655e24aa15f7681f18645034d834722"
 ],
 "5638": [
  "cl1328_wf_origin/aux_29l_envelope/records/assemble_wf01.txt",
  "b971372ccfe790117dca3e3d5ca6d0b13cce8af394a5894aa75669e959655f70"
 ],
 "5639": [
  "cl1328_wf_origin/aux_29l/site_only/wf_site_l.py",
  "5ba2a6f2fe33ebab2c5c97909bfec1ff220b8709ab43d94fa259f96c66843008"
 ],
 "5640": [
  "cl_mainline_coord_resume_20261226/takeover/check_wf_envelope_29m.py",
  "8b11a1cbc02f075e129433a5ce54f864cee0595123463186eef4562bd9b2a0dc"
 ],
 "5641": [
  "cl_mainline_coord_resume_20261226/takeover/records/check_wf_envelope_29m.txt",
  "82346c0b5d0f134cd6087afda3ed4e459a15107dd20841d3bc9e9d5c44ea7acc"
 ],
 "40889": [
  "cl1329_keyan11/four_tables_28g/request28g_wf.sh",
  "ed624d5a3ee9d2f41eeb8ca81381bb455e0c2779811f2c5d72648e955a71f13f"
 ],
 "41001": [
  "cl1329_keyan11/four_tables_28g/records/admin_g_resume.json",
  "11ae07e7a935cf9c0e28217443d4c31d28e6ee007640db1ba298461d6778b566"
 ],
 "41009": [
  "cl1329_keyan11/four_tables_28g/records/HANDOFF_W28G_RESUME01.md",
  "95d56c0762d32481e2046b78d49c048222da7f3c8d08d35c2789f4be897ba45f"
 ],
 "41010": [
  "cl1329_keyan11/four_tables_28g/records/CLAIMS_HANDOFF_W28G_RESUME01.txt",
  "23d8f94ec9a85db9d8302d009f630348ad2ac3d121593cc81f7ea1c96102ba53"
 ],
 "45410": [
  "cl1329_keyan11/four_tables_28g/job_g_wf.py",
  "7f1d2eb7a4dd5aad70de5739ae3b68f6d1e2d9ef2fcd4dce2b12a07ca7fbc97c"
 ],
 "45443": [
  "cl1328_wf_origin/aux_29l_envelope/PLAN_BUILD_WF01.txt",
  "927e6a41fb4d2380124e1d5ace6b2af16fe05b355bad62b8cf89c8fd023c450e"
 ],
 "45450": [
  "cl1328_wf_origin/aux_29l_envelope/validate_wf01.py",
  "1cfcdda2835b14f76c6638f012f30efbe1925104ad0373a3966790798a06eca4"
 ],
 "45451": [
  "cl1328_wf_origin/aux_29l_envelope/PLAN_VALIDATE_WF01.txt",
  "8a1372eb90775e736e8e5ae62afbc662c9b6cdc8c2d81a5a8a709944a51dbe5c"
 ],
 "45453": [
  "cl1328_wf_origin/aux_29l_envelope/records/outer_validate_wf01.txt",
  "85415c150b944836fa58e352202b12998fd4cce0e0c2b4bcfc670931a99bacf1"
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
for i in (3950,5630,5160,5262,5512,5514,5614,41009,3770):
    body[i]='\n'.join(pair(T/ref[str(i)][0],pin(i),pin(i+1)))
for i in ref:
    if int(i) not in body:body[int(i)]='\n'.join(raw(i))
for i in (13,27,1800,3800,3895,4038,5100,5160,5161,5262,5323,5411,5415,5455,5505,5512,5513,5514,5517,5539,5614,5615,5630,5631,5632,5633,5634,5635,5636,5637,5638,5639,5640,5641):
    row,=[x for x in body[3950].splitlines() if x.startswith('C'+str(i)+' | ')]
    _,kind,f,h=row.split(' | ')
    ck('WF C'+str(i),(f[3:].replace(chr(92),'/'),h,kind),(*ref[str(i)],'exec' if i in (3895,5633,5634) else 'sha'))
for line in body[27].splitlines():
    name,h=line.split()
    if name in ('research-core','research-analysis'):
        ck(name,digest((Path('C:/Users/12254/.codex/skills')/name/'SKILL.md').read_bytes()),h)
for i,key in ((13,'工程、排期、资源和验收你代批'),(3800,'同意 A25、A26、A27 三项，分格独立交付'),(3800,'不要为此单独开流'),(5114,'可以并行跑就并行跑'),(3950,'同一原统计保管岗科研（11）'),(5262,'12762')):
    ck('authorization C'+str(i)+' '+key,key in body[i],True)
for i,count in ((5641,37),(5517,17)):
    ck('review C'+str(i),body[i].strip().splitlines()[-1],'ACCEPTED_CHECK '+str(count))
p=value(body[5640],'pins')
ck('reviewed count',len(p),37)
for key,(name,h) in p.items():
    ck('review source '+key,[name.replace(chr(92),'/'),h]==ref[key],True)
prior=json.loads(body[5509]);meta=json.loads(body[5505])
ck('original control only',(prior['order'],prior['n'],prior['state'],prior['rc'],meta['n'],meta['rc'],prior['request']==meta['request_sha256']),('AUX29L-ND01',12808,'STORED',0,12808,0,True))
ck('ND01 receipt binds actual request',(prior['host'],prior['request']==pin(5413)),('10.4.42.241',True))
for i in (5410,5411,5413,5509):ck('signed ND source '+str(i),pin(i) in body[5514],True)
for i in (45410,40889,41001,41009,41010):ck('independent 28G acceptance '+str(i),pin(i) in body[5262],True)
a=json.loads(body[41001])
ck('28G same custodian terminal',(a['n'],a['order'],a['host'],a['rc'],a['overall'],a['additional'],a['request']==pin(40889)),(12762,'W28G-01','10.4.42.241',0,'IN_DOMAIN_READBACK','STORED',True))
def embedded(i):
    line,=[l for l in body[i].splitlines() if l.startswith('modules=')]
    return {k:(b,h) for k,b,h in ast.literal_eval(line.split('=',1)[1])}
g=embedded(40889)
ck('28G producer',g['job_g']==(data(45410),pin(45410)),True)
ck('all three roles',value(g['table2'][0],'SEEDS')==value(body[5635],'SEEDS') and len(value(body[5635],'SEEDS'))==3,True)
for word in ("paths[s+'wf']=wf_path(WF_ROOT,s)","inputs=store.reads","store.save('receipt'","[len(b),digest(b),marker(a)]",'O_EXCL','0o600','f.read()==b'):
    ck('prior '+word,word in body[45410],True)
nd=embedded(5413)
for i in (5410,5411):ck('ND producer '+str(i),(data(i),pin(i)) in nd.values(),True)
for word in ("reader.save('receipt'","axis=axis[0]","axis_nd.issue(order)",'O_EXCL','0o600','f.read()==b'):
    ck('ND '+word,word in body[5410],True)
def tree(i,n):
    m,=[x for x in ast.parse(data(i)).body if isinstance(x,ast.FunctionDef) and x.name==n]
    return ast.dump(m)
ck('same WF resolver',tree(45410,'wf_path')==tree(5635,'wf_path'),True)
ab=json.loads(body[3936])
ck('AB previous exclusive appointment closed',(ab['n'],ab['order'],ab['state'],ab['rc'],'ACCEPTED_NUMBER 12814' in body[3931],'RESULT: PASS' in body[3934],body[3934].strip().endswith('exit observed 0 expected 0')),(12814,'AUX29L-AB01','STORED',0,True,True,True))
ck('signed validation',body[5637].strip().splitlines()[-1],'MATCHES 58 PASS')
ck('offline packaging',body[5638].strip().splitlines()[-1],'RESULT: PASS')
ck('validator terminal','exit=0' in body[45453].splitlines(),True)
for word in ('axis change','axis permutation','not passed','approved controls only'):
    ck('test '+word,any(l.startswith(word+' expected ') and l.endswith(' MATCH') for l in body[5637].splitlines()),True)
command='python -IB -X utf8 cl1328_wf_origin/aux_29l_envelope/receive_wf01.py AUX29L-WF01 0954f63a71109606cac19098c8b3f9c20b3fc0281039da54946d1c5c737f6542'
ck('unique command (order, handoff)',(body[3950].count(command),body[5630].count(command)),(1,1))
sh=data(5633)
head,rest=sh.split(b"cat > worker.py <<'END_29L_WF'\n")
work,tail=rest.split(b'END_29L_WF\n')
ck('worker bytes',digest(work),'d4f1893ac4251895e1a7081a742e1051237865f9edf93329fbb6faf0f70936ef')
mods=value(work,'modules')
idx=[l.split('\t') for l in body[5632].strip().splitlines()]
origin=(5327,5422,5125,5423,5124,5123,5121,5231,5251,5323,5639,5415,5411,5635)
ck('counts, names, index',(len(mods),len(set(m[0] for m in mods)),len(idx),len(origin)),(14,14,14,14))
for i,(name,b,h),(f,t) in zip(origin,mods,idx):
    ck('embedded '+name,(name==Path(f).stem==Path(ref[str(i)][0]).stem,b==data(i),digest(b)==t==h==pin(i)),(True,True,True))
    ast.parse(b)
paths=ast.literal_eval(work.splitlines()[1].split(b'=',1)[1].decode())
ndroot,ndprior,ndout=ast.literal_eval(next(x for x in body[5413].splitlines() if x.startswith('root,prior,out=')).split('=',1)[1])
ck('same protected prior, axis and approved destination',paths==(value(body[45410],'WF_ROOT'),value(body[45410],'ROOT'),ndout,ndout[:-len('AUX29L-ND01')]+'AUX29L-WF01') and ndprior==paths[1] and ndout.endswith('/AUX29L-ND01') and all(x in body[3950] for x in paths),True)
ck('head help',head.splitlines()[:2],[b'set -eu',b'nvidia-smi --help >/dev/null'])
for t in ('timeout 3600s nice -n 19','CUDA_VISIBLE_DEVICES= OMP_NUM_THREADS=1','AUX29L-WF01 STORED',digest(work)):
    ck('worker control',t.encode() in tail,True)
for word in ('a.st_nlink==1','a.st_uid==os.getuid()','reader.used==READS','axis_nd.restore','axis-after','matrix_pair','input-bytes','input-marker','axis-before','draw-pair','one-cell'):
    ck('worker check '+word,word in body[5635],True)
for name in ('DENY','RM'):
    a,=[n for n in ast.parse(body[3895]).body if isinstance(n,ast.Assign) and getattr(n.targets[0],'id',None)==name]
    ck('wrapper '+name,bool(re.search(ast.literal_eval(a.value.args[0]),sh.decode('ascii'))),False)
rc=body[5414]
for a,b in [('NDPNet','Wayformer WOMD'),('AUX29L-ND01','AUX29L-WF01'),('request_nd_v2.sh','request_wf01.sh'),('_nd_site.json','_wf01.json'),(value(rc,'PIN'),pin(5633))]:
    rc=rc.replace(a,b)
ck('single accepted receiver',rc==body[5634] and rc.count('subprocess.run(')==1 and value(rc,'WRAP')==pin(3895),True)
E=(T/ref['5634'][0]).parent
ck('wrapper path',E.parents[1]==T and E.resolve()==E,True)
ck('receipt directory',(E/'records').is_dir() and (E/'records').resolve()==E/'records',True)
for i in (3895,5633,5634):
    x=T/ref[str(i)][0]
    st=x.lstat()
    ck('ordinary '+str(i),(x.resolve()==x,stat.S_ISREG(st.st_mode),st.st_nlink,digest(x.read_bytes())==pin(i)),(True,True,1,True))
for d,names in ((E/'records',('claimed_wf01.json','admin_wf01.json')),(R,('number_wf01_m.txt','console_wf01_m.txt','after_wf01_m.txt'))):
    for f in names:ck('unoccupied '+f,os.path.lexists(d/f),False)
log=(T/ref['3895'][0]).parent/'ssh_log'
seq=[d.name for d in log.iterdir() if d.is_dir()]
n=len(seq)+1
ck('AB occupied and earlier',('12814_10.4.42.241' in seq,n>12814),(True,True))
print('NEXT_NUMBER',n)
ck('free predicted slot',any(v.startswith('%04d_'%n) for v in seq),False)
now=datetime.datetime.now(datetime.timezone(datetime.timedelta(hours=8))).isoformat()
print('observed Taipei',now,'expected 2026-12-29 12:37 through before 13:12')
ck('time window','2026-12-29T12:37'<=now<'2026-12-29T13:12',True)
print('RESULT: PASS')

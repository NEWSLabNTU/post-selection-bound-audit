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
 "1641": [
  "cl1329_keyan11/aux_28i/aux_i.py",
  "b4aad771745c648c6fbb386d8fd145bce77410f14ea8af315e5b3c130dfa608d"
 ],
 "1714": [
  "cl1329_keyan11/aux_28i_key/aux_i_key.py",
  "125b82840ba47b5e19b8c41662f1c2d5951db21c70798c82970428a7d61e6dfd"
 ],
 "1800": [
  "cl635_skills_release_active/DISPATCH_CHECK_DISCIPLINE_v4.md",
  "32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd"
 ],
 "1939": [
  "cl1329_keyan11/aux_nd_28j/reuse_j.py",
  "1c9395538b0e3777ae27cdc7b37aeaa62680154b0364e581a4d453aa150853a0"
 ],
 "3734": [
  "cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep/first_seed_ledger/aux_29l/ndp29l.py",
  "a3f8cb3b2a90dff9c7759de52388689495bfa5e2c39d781893c3fded33771c64"
 ],
 "3770": [
  "cl1329_keyan11/aux_29l_site/HANDOFF_ND_SITE_V2.md",
  "5a61fa48b463b0b36b7fdd9b2759171f98c031559ebde120681dd8c0c12576c8"
 ],
 "3771": [
  "cl1329_keyan11/aux_29l_site/CLAIMS_HANDOFF_ND_SITE_V2.txt",
  "39c1910da1ffec76a143478a98e6496569b4d8fb7d6129a4b05a4637b2f670f7"
 ],
 "3772": [
  "cl_mainline_coord_resume_20261226/takeover/EXECUTE_NDP_A25_A27_29L_r5.md",
  "3135757a1a085c55cac9e0648fe4323d72f668ca224db0af8980ee9cf70d7a51"
 ],
 "3773": [
  "cl_mainline_coord_resume_20261226/takeover/CLAIMS_EXECUTE_NDP_A25_A27_29L_r5.txt",
  "1677e628243dc046f7d04c97f75def9542f4e61f28f250e40a4ee6500fc7cbb6"
 ],
 "3800": [
  "cl_mainline_coord_resume_20261226/takeover/records/owner_main_29.json",
  "6385031bacec1b8a57184a80a35c35d97a4648e54133567a4d48833d3f4e6c20"
 ],
 "3895": [
  "cl131_post_seed2_tools/phase_b/ssh_log.py",
  "a921bbcccfaa8e6647291d72f8651666ff7786c9a075389d73f832d0a3abe3a2"
 ],
 "5100": [
  "cl_mainline_coord_resume_20261226/takeover/ORDER_SEPARATE_CELLS_29C.md",
  "017b2aa7378f5f0517b34a5918799eba59b5c274cbab0d2a78544041557340f0"
 ],
 "5114": [
  "cl_mainline_coord_resume_20261226/takeover/records/owner_aux_29l.json",
  "6e26bd29e13ba275e853521550eb6cdafb2dfff7461a13347aebe4d4432e14df"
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
 "5250": [
  "cl1329_keyan11/aux_29l/request_nd29l.py",
  "5c5593129b7b9fae4065afed89ca83c469b807e61b261de5d90da07e4581cbb3"
 ],
 "5251": [
  "cl1329_keyan11/aux_29l/entry29l.py",
  "fbbb897f5dd741dbe5716b3ae1bfd7f833d9787ec6a1371b3072a0c163bbc55a"
 ],
 "5252": [
  "cl1329_keyan11/four_tables_28g/job_g.py",
  "05be78b70391f69de32b0e3f7218d4a540490dcd76048a3282d80fe0963f5625"
 ],
 "5254": [
  "cl1329_keyan11/four_tables_28g/old_g.py",
  "23dd39c0a8f1c9f1fa8e0c5c5e208c689691963c770135bc509a1f13ef9669ec"
 ],
 "5262": [
  "cl_mainline_coord_resume_20261226/takeover/RECEIPT_WOMD_THREE_28G_COMPLETE_r3.md",
  "f61d355c40e1d18748d990cc66eb88c87149a90d73cdd7435490aff1c733d4ec"
 ],
 "5263": [
  "cl_mainline_coord_resume_20261226/takeover/CLAIMS_RECEIPT_WOMD_THREE_28G_COMPLETE_r3.txt",
  "6ad4f3a2d9483238ec02c9a7fbe2d635dc03257ed90052cf04a4c938189a534c"
 ],
 "5315": [
  "cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep/first_seed_ledger/aux_29l/HANDOFF_NDP_29L.md",
  "dd69362835b334bdc7ca87dd97e35744130fefd5618a8056863bea70cff33a82"
 ],
 "5320": [
  "cl1329_keyan11/aux_29l/HANDOFF_AUX_29L.md",
  "c1292364f0785df010202dbb9020ab2b2493ced033ed74c9f234f32a01195cbd"
 ],
 "5410": [
  "cl1329_keyan11/aux_29l_site/site_nd_v2.py",
  "2bd922c8dde0dc2af86d9ff6d24bfb37742456415c5a72a24eb477cfa74b4eb0"
 ],
 "5411": [
  "cl1329_keyan11/aux_29l_site/axis_nd.py",
  "3508efe3b18b1c30384c01a2570ffc3524cddb5a6d237052afe4a1461dc8cac4"
 ],
 "5412": [
  "cl1329_keyan11/aux_29l_site/assemble_nd_v2.py",
  "43bea12df03504daa2a61ec5c6be99225590a59e7431a45be352c17517c80351"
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
 "5416": [
  "cl1329_keyan11/aux_29l_site/records/assemble_v2.txt",
  "b19923803879af439e8908d11d98b11bc89dda1cb329569d2c71544437040e64"
 ],
 "5418": [
  "cl1329_keyan11/aux_29l_site/PLAN_ND_SITE.md",
  "6b17ef29836dfd80af5e6a75dfb1e460aaf3f8e08ab3af2535f36c22a467522f"
 ],
 "5419": [
  "cl1329_keyan11/aux_29l_site/CLAIMS_PLAN_ND_SITE.txt",
  "a5483ffd3bff38fa26c35fbbb02f95ec580b0979592c7c69a5fca694f69c3217"
 ],
 "5420": [
  "cl1329_keyan11/aux_29l_site/records/verify_site.txt",
  "95f2317d7313c9f64770a62be2cbddc8145d2ad46ba38403eb60bb3b111c6fb3"
 ],
 "5421": [
  "cl1329_keyan11/aux_29l_site/records/cold_nd.txt",
  "3d42b6e0f5106224d59d622dd4d86f759f984879e13614834f6cf6477a39a91d"
 ],
 "5424": [
  "cl_mainline_coord_resume_20261226/takeover/verify_nd_site_29l.py",
  "404ebb0c69fbccc288989f41437c59ee91696a87afc338abd5202ce111977b7a"
 ],
 "5425": [
  "cl_mainline_coord_resume_20261226/takeover/records/verify_nd_site_29l.txt",
  "46c3db5ada5354babbdead698d1e6c14b145ee9d121d2031a60c9a318a5932a1"
 ],
 "5435": [
  "cl1329_keyan11/aux_29l_site/PLAN_ND_DELTA.md",
  "2e3bcfd47d2121f33cf2dd2cc8ab6714d2a51720ab56a50d526682ff3dcc7255"
 ],
 "5436": [
  "cl1329_keyan11/aux_29l_site/CLAIMS_PLAN_ND_DELTA.txt",
  "348e90de953a9ba9f5041d5074bf1b65160efa346ac60109eaa59690b9e1bb39"
 ],
 "5437": [
  "cl1329_keyan11/aux_29l_site/verify_site_v2.py",
  "f0960abebabd6c25854a79be3c90c107413ae9616bd6a4f30e65ffd542208035"
 ],
 "5438": [
  "cl1329_keyan11/aux_29l_site/records/verify_v2.txt",
  "3963f6d0483a2b125b7a534907dc1582dbcdc7895e430d938beaed0e10cb778f"
 ],
 "5439": [
  "cl_mainline_coord_resume_20261226/takeover/nd_29l_limits.py",
  "4de4953b593b9c6973a3fb07cc603768d4ee53ca6efe3737c2f1b0eb4747c228"
 ],
 "5440": [
  "cl_mainline_coord_resume_20261226/takeover/records/nd_29l_limits.txt",
  "71bd7aa3de920517a3d861efa0b7e36a23c9ee9413b9fbc8b559e4549e8621bc"
 ],
 "5445": [
  "cl1329_keyan11/four_tables_28g/job_g_wf.py",
  "7f1d2eb7a4dd5aad70de5739ae3b68f6d1e2d9ef2fcd4dce2b12a07ca7fbc97c"
 ],
 "5446": [
  "cl1329_keyan11/aux_29l_site/HANDOFF_ND_SITE_V2.md",
  "5a61fa48b463b0b36b7fdd9b2759171f98c031559ebde120681dd8c0c12576c8"
 ],
 "5447": [
  "cl1329_keyan11/aux_29l_site/CLAIMS_HANDOFF_ND_SITE_V2.txt",
  "39c1910da1ffec76a143478a98e6496569b4d8fb7d6129a4b05a4637b2f670f7"
 ],
 "5449": [
  "cl_mainline_coord_resume_20261226/takeover/nd_receipt_source_29l.py",
  "7bd7757710346cb27aafaaa79815dac9072c6f4be8ba61667b61903aeda957fc"
 ],
 "5450": [
  "cl_mainline_coord_resume_20261226/takeover/records/nd_receipt_source_29l.txt",
  "762fe0136f1710a94a62761d0dbb477bb5f0ea2a7f78618283a3ae8aea0e5500"
 ]
}
def raw(i):
    p,h=ref[str(i)]
    return read(T/p,h)
import ast,datetime,os,json,re
body={}
for i in (3772,5446,5160,5262,5418,5435):
    p,h=ref[str(i)]
    v=pair(T/p,h,ref[str(i+1)][1])
    body[i]='\n'.join(v)
for i in ref:
    if int(i) not in body:body[int(i)]='\n'.join(raw(int(i)))
for name,h in (line.split() for line in body[27].splitlines() if line.strip()):
    if name in ('research-core','research-analysis'):
        p=Path('C:/Users/12254/.codex/skills')/name/'SKILL.md'
        ck('skill '+name,hashlib.sha256(p.read_bytes()).hexdigest(),h)
for i in (13,27,1800,3800,3895,5100,5114,5160,5161,5250,5251,5252,5254,5262,5263,5315,5320,5410,5411,5412,5413,5414,5415,5416,5418,5419,5420,5421,5424,5425,5435,5436,5437,5438,5439,5440,5445,5446,5447,5449,5450):
    path,h=ref[str(i)]
    row,=[l for l in body[3772].splitlines() if l.startswith('C'+str(i)+' | ')]
    bits=row.split(' | ')
    ck('dispatch binds C'+str(i),(bits[2][3:].replace(chr(92),'/'),bits[3]),(path,h))
for i,token in [(13,'工程、排期、资源和验收你代批'),(3800,'同意 A25、A26、A27 三项，分格独立交付'),(3800,'不要为此单独开流'),(5114,'可以并行跑就并行跑'),(5262,'12762'),(3772,'原统计保管岗科研（11）独占 241 受理口')]:
    ck('authority '+str(i)+' '+token,token in body[i],True)
for i,n in ((5425,46),(5440,16),(5450,8)):ck('independent '+str(i),body[i].splitlines()[-1],'ACCEPTED_CHECK '+str(n))
for i in (5420,5438):
    ck('first synthetic '+str(i),('RESULT: PASS' in body[i].splitlines(),body[i].splitlines()[-1]),(True,'exit observed 0 expected 0'))
cmd='python -IB -X utf8 cl1329_keyan11/aux_29l_site/receive_nd_v2.py AUX29L-ND01 5b86eeabe19f6351034086ee6e213b78485c9d42d2dadefd8bd780d35750bee5'
ck('command r5 and accepted v2',(body[3772].count(cmd),body[5446].count(cmd)),(1,1))
def data(i):return (T/ref[str(i)][0]).read_bytes()
sh=data(5413)
a,rest=sh.split(b"<<'END_29L_ND'\n")
b,z=rest.split(b'END_29L_ND\n')
ck('platform help',a.splitlines()[:2],[b'set -eu',b'nvidia-smi --help >/dev/null'])
ck('embedded worker',hashlib.sha256(b).hexdigest(),'f4f2914649d9d33b85ab35576cfffcd29266c4f8370bdd5b64fe7adb94e6fff8')
members=ast.literal_eval(b.splitlines()[0][8:].decode('ascii'))
ck('size',len(members),12)
for (name,buf,h),i in zip(members,(1641,1714,5125,1939,5124,5123,5251,5250,3734,5415,5411,5410)):
    ck('member '+name,(name==Path(ref[str(i)][0]).stem,buf==data(i),h==ref[str(i)][1]),(True,True,True))
for name in ('DENY','RM'):
    node,=[n for n in ast.parse(data(3895)).body if isinstance(n,ast.Assign) and getattr(n.targets[0],'id',None)==name]
    ck('wrapper '+name,bool(re.search(ast.literal_eval(node.value.args[0]),sh.decode('ascii'))),False)
for key,i in [('PIN',5413),('WRAP',3895)]:
    node,=[n for n in ast.parse(data(5414)).body if isinstance(n,ast.Assign) and getattr(n.targets[0],'id',None)==key]
    ck('fixed '+key,ast.literal_eval(node.value),ref[str(i)][1])
ck('working root',Path.cwd().resolve()==D,True)
for f in ('claimed_nd_site.json','admin_nd_site.json','console_nd01.txt','number_nd01.txt','after_nd01.txt'):
    ck('unoccupied '+f,os.path.lexists(R/f),False)
log=(T/ref['3895'][0]).parent/'ssh_log'
seq=[d.name for d in log.iterdir() if d.is_dir()]
n=len(seq)+1
print('NEXT_NUMBER',n)
ck('free predicted slot',any(v.startswith('%04d_'%n) for v in seq),False)
now=datetime.datetime.now(datetime.timezone(datetime.timedelta(hours=8))).isoformat()
print('observed Taipei',now,'expected 2026-12-29 12:19 through before 12:42')
ck('transfer window','2026-12-29T12:19'<=now<'2026-12-29T12:42',True)
print('RESULT: PASS')

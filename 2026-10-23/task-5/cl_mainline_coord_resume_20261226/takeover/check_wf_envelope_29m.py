from pathlib import Path
from hashlib import sha256
import sys,json,re,ast
def sha(b): return sha256(b).hexdigest()
def check(key,actual,expected):
    print(key, 'observed',actual,'expected',expected,flush=True)
    if type(actual)!=type(expected) or actual!=expected:raise SystemExit(1)
script=Path(__file__)
check("self",sha(script.read_bytes()),sys.argv[1])
pins={
 "3800": [
  "cl_mainline_coord_resume_20261226\\takeover\\records\\owner_main_29.json",
  "6385031bacec1b8a57184a80a35c35d97a4648e54133567a4d48833d3f4e6c20"
 ],
 "3895": [
  "cl131_post_seed2_tools/phase_b/ssh_log.py",
  "a921bbcccfaa8e6647291d72f8651666ff7786c9a075389d73f832d0a3abe3a2"
 ],
 "5121": [
  "cl_mainline_coord_resume_20261226\\takeover\\aux_ratio_29b/ratio29.py",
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
  "cl_mainline_coord_resume_20261226\\takeover\\DISPATCH_AUX_PARALLEL_29L.md",
  "4c9fe8cf9fa5fb2584e53668eb9e236887da3719c91a0ebcc02d11ffb9237f41"
 ],
 "5161": [
  "cl_mainline_coord_resume_20261226\\takeover\\CLAIMS_DISPATCH_AUX_PARALLEL_29L.txt",
  "e40b14edeea9eac7f7de41138c58d6ef7e41a8c819a476aaa501ce653371bf76"
 ],
 "5231": [
  "cl_mainline_coord_resume_20261226\\takeover\\aux_29l_ratio/adapter29l.py",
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
  "cl_mainline_coord_resume_20261226\\takeover\\RECEIPT_WOMD_THREE_28G_COMPLETE_r3.md",
  "f61d355c40e1d18748d990cc66eb88c87149a90d73cdd7435490aff1c733d4ec"
 ],
 "5263": [
  "cl_mainline_coord_resume_20261226\\takeover\\CLAIMS_RECEIPT_WOMD_THREE_28G_COMPLETE_r3.txt",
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
 "5411": [
  "cl1329_keyan11/aux_29l_site/axis_nd.py",
  "3508efe3b18b1c30384c01a2570ffc3524cddb5a6d237052afe4a1461dc8cac4"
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
  "cl_mainline_coord_resume_20261226\\takeover\\records/check_ND_29L.txt",
  "3dca6548693a383616660e2799b7b62a6fa5e9d13f217bbff46e2a5ebb628a7c"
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
 ]
}
v={}
for k,(file,h) in pins.items():
    data=Path(file).read_bytes()
    check("C"+k,sha(data),h)
    v[int(k)]=data.decode('utf-8-sig').replace('\r\n','\n')
def pair(i):
    lines=v[i+1].strip().splitlines()
    check('filled C'+str(i),lines[1],'draft sha256 after fill: '+pins[str(i)][1])
    check('pass C'+str(i),lines[-1],'RESULT: PASS')

for j in [5160,5262,5512,5514,5614,5630]:pair(j)
def val(code,nm):
    return next(ast.literal_eval(n.value) for n in ast.parse(code).body if isinstance(n,ast.Assign) and getattr(n.targets[0],"id",None)==nm)
worker=v[5633].split("cat > worker.py <<'END_29L_WF'\n")[1].split("END_29L_WF\n")[0]
check('worker digest',sha(worker.encode()),'d4f1893ac4251895e1a7081a742e1051237865f9edf93329fbb6faf0f70936ef')
check('receiver pins',[val(v[5634],z) for z in ('PIN','WRAP')],[pins[str(i)][1] for i in (5633,3895)])
check('wrapper path', (Path(pins['5634'][0]).resolve().parent.parents[1]/'cl131_post_seed2_tools/phase_b/ssh_log.py').resolve()==Path(pins['3895'][0]).resolve(),True)
check('locations',ast.literal_eval(worker.splitlines()[1].split('=',1)[1]),('/home/thsxw/WF-MAIN-CL1313-a01','/home/thsxw/cl1329_b2_01/item28g01','/home/thsxw/cl1329_b2_01/AUX29L-ND01','/home/thsxw/cl1329_b2_01/AUX29L-WF01'))
mods=val(worker,'modules')
idx=[s.split('\t') for s in v[5632].strip().splitlines()]
check('sizes',[len(mods),len(idx)],[14,14])
for i, (n,b,d), (f,g) in zip([5327,5422,5125,5423,5124,5123,5121,5231,5251,5323,5639,5415,5411,5635],mods,idx):
    check(n,[n,Path(f).stem,d,sha(b),g],[Path(pins[str(i)][0]).stem]*2+[pins[str(i)][1]]*3)
    ast.parse(b)
check('nd',json.loads(v[5509])['state'],'STORED')
check('assembly',v[5638].strip().splitlines()[-1],'RESULT: PASS')
check('tests',v[5637].strip().splitlines()[-1],'MATCHES 58 PASS')

check("self after",sha(script.read_bytes()),sys.argv[1])
print("ACCEPTED_CHECK",len(pins))

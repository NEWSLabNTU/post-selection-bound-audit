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

for j in [5160,5262,5514,5600]:pair(j)
S=5603
sources={"aux_i":5327,"aux_i_key":5422,"cells_j":5125,"reuse_j":5423,"cell_k":5124,"one_pass_k":5123,"entry29l":5251,"ratio29":5121,"adapter29l":5231,"request_ab29l":5322,"old_draw":5415,"axis_nd":5411,"autobot_projection_29l":5307,"bridge_ab29l":5611,"site_ab":5607,"receipt_projection":5410}
term='END_29L_AB'
order='AUX29L-AB01'
def value(code,name):
    return next(ast.literal_eval(n.value) for n in ast.parse(code).body if isinstance(n,ast.Assign) and isinstance(n.targets[0],ast.Name) and n.targets[0].id==name)
worker=v[S].split("cat > worker.py <<'"+term+"'\n")[1].split(term+"\n")[0]
m=json.loads(v[S-1])
check('worker',sha(worker.encode()),m['worker_sha256'])
check('script',pins[str(S)][1],m['request_sha256'])
check('receiver',pins[str(S+1)][1],m['receiver_sha256'])
check('pin',value(v[S+1],'PIN'),m['request_sha256'])
check('wrapper',value(v[S+1],'WRAP'),pins['3895'][1])
check('shell order',m['order'],order)
check('shell digest binding',m['worker_sha256'] in v[S],True)
mods=value(worker,'modules')
check('names',sorted(x[0]+'.py' for x in mods),sorted(m['members']))
check('count',len(mods),len(sources))
for n,b,d in mods:
    check(n, [sha(b),d],[m['members'][n+'.py']]*2)
    ast.parse(b)
    if n=='receipt_projection':
        names={'TOKEN','SEP','END','nonspace','string_end','skip','limits','structure','pick'}
        ns=[a for a in ast.parse(v[5410]).body if getattr(a,'name',None) in names or isinstance(a,ast.Assign) and getattr(a.targets[0],'id',None) in names]
        check('same selector', [ast.dump(z) for z in ast.parse(b).body[2:]]==[ast.dump(z) for z in ns] and len(ns)==len(names),True)
    else:check(n+' origin',d,pins[str(sources[n])][1])

check('paths',value(worker,'locations'),(value(v[5252],'AB_ROOT'),value(v[5252],'ROOT')+'/receipt.json','/home/thsxw/cl1329_b2_01/AUX29L-ND01/receipt.json','/home/thsxw/cl1329_b2_01/AUX29L-AB01'))
check('draw', value(worker,'expected_draw'),v[5609].strip().split()[-1])
check('leaves', [value(v[5307],q) for q in ['ARM','WINDOW']],['ARM_GAINS.csv','window_quantities.csv'])
check('path to wrapper',(Path(pins['5604'][0]).resolve().parent.parents[3]/'cl131_post_seed2_tools/phase_b/ssh_log.py').resolve()==Path(pins['3895'][0]).resolve(),True)
check('prior nd store',json.loads(v[5509])['state'],'STORED')

check("self after",sha(script.read_bytes()),sys.argv[1])
print("ACCEPTED_CHECK",len(pins))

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
 "5160": [
  "cl_mainline_coord_resume_20261226\\takeover\\DISPATCH_AUX_PARALLEL_29L.md",
  "4c9fe8cf9fa5fb2584e53668eb9e236887da3719c91a0ebcc02d11ffb9237f41"
 ],
 "5161": [
  "cl_mainline_coord_resume_20261226\\takeover\\CLAIMS_DISPATCH_AUX_PARALLEL_29L.txt",
  "e40b14edeea9eac7f7de41138c58d6ef7e41a8c819a476aaa501ce653371bf76"
 ],
 "5190": [
  "cl_mainline_coord_resume_20261226\\takeover\\P06_BASE_ONLY_29L.md",
  "2a41a2f2b1f427f337f31f89a967f1f150db1231f8becac0f655c2f244b78a3b"
 ],
 "5191": [
  "cl_mainline_coord_resume_20261226\\takeover\\CLAIMS_P06_BASE_ONLY_29L.txt",
  "96cc36ed70d265c0f0ccbad58cfcafd45fb4be3f0bf58e345e22a544223396b5"
 ],
 "5214": [
  "cl_mainline_coord_resume_20261226\\takeover\\recv_base_29l.py",
  "711d5597c2cd590c5380ed3ed273fcc35c6065122d3aae38950661101ca80c5d"
 ],
 "5215": [
  "cl_mainline_coord_resume_20261226\\takeover\\records/recv_base_29l.txt",
  "f12cb4375412acf34b0a593905b72d9e241319eac7f3a39956ebda8dcb9d097e"
 ],
 "5230": [
  "cl_mainline_coord_resume_20261226\\takeover\\aux_29l_ratio/HANDOFF.txt",
  "8d064936e3ca5de58b1e82cc0585bf6f34d6fd64e12c8975fdbed1864c8f426e"
 ],
 "5231": [
  "cl_mainline_coord_resume_20261226\\takeover\\aux_29l_ratio/adapter29l.py",
  "8c68e126edbcc8b00b3f0154b284409c3826c0f751add9de5c60c611ba4eab3a"
 ],
 "5234": [
  "cl_mainline_coord_resume_20261226\\takeover\\aux_29l_ratio/records/synthetic29l.txt",
  "9cceb05df9b35f34c3d85475e7b928b4b41135c8a8a2bf131b17beb87119fedd"
 ],
 "5240": [
  "cl_mainline_coord_resume_20261226\\takeover\\aux_29l_a26/HANDOFF_A26_29L.md",
  "dc63b28ca2034106eaacac40e8e498bc8a62598789a00841713d9accb77459d3"
 ],
 "5241": [
  "cl_mainline_coord_resume_20261226\\takeover\\aux_29l_a26/CLAIMS_HANDOFF_A26_29L.txt",
  "8a32662ff91bb766a5a86cafb293ffb56c34ab2b9af8a35bc0f1c049c6ef6e0d"
 ],
 "5242": [
  "cl_mainline_coord_resume_20261226\\takeover\\aux_29l_a26/admit_a26.py",
  "7a966289d73dc1a41ca8ccdf7b3117e26fab39fa70306b9236f72d4bdcb38a9f"
 ],
 "5243": [
  "cl_mainline_coord_resume_20261226\\takeover\\aux_29l_a26/records/verify_first.txt",
  "45e493455726ab32781a7308ebbf8df07584eccb0eba93f51ecc1d648b9c6b55"
 ],
 "5250": [
  "cl1329_keyan11/aux_29l/request_nd29l.py",
  "5c5593129b7b9fae4065afed89ca83c469b807e61b261de5d90da07e4581cbb3"
 ],
 "5251": [
  "cl1329_keyan11/aux_29l/entry29l.py",
  "fbbb897f5dd741dbe5716b3ae1bfd7f833d9787ec6a1371b3072a0c163bbc55a"
 ],
 "5270": [
  "cl_mainline_coord_resume_20261226\\takeover\\P06_P09_NEXT_29L.md",
  "9878618d2c98e1c4a3213b0df53872c6cfcc8bf1b83f2f7d383c015ee8af8363"
 ],
 "5271": [
  "cl_mainline_coord_resume_20261226\\takeover\\CLAIMS_P06_P09_NEXT_29L.txt",
  "60c1075f9176c34cac588d54ee70499f00c0adb2010fe1b649283aadd69e9fa9"
 ],
 "5280": [
  "cl_mainline_coord_resume_20261226\\takeover\\aux_29l_dev/join_dev.py",
  "23477bc01dddc12f0eb94756d5ea5c1c678e3966c11859d3e199b183e2c6f2ae"
 ],
 "5283": [
  "cl_mainline_coord_resume_20261226\\takeover\\aux_29l_dev/records/first.txt",
  "a194116b9e9e4b36adfda7104045b113f554257855db686cec754d1794eb8899"
 ],
 "5290": [
  "cl_mainline_coord_resume_20261226\\takeover\\records/read_scan_29l.txt",
  "cdd59308e9ac1d49c3f3ae5400c30bffa3c6997371d3cfe891915ca65b156d41"
 ],
 "5291": [
  "cl_mainline_coord_resume_20261226\\takeover\\aux_29l_dev/HANDOFF.txt",
  "2ef32742c6d064086946e4a52f84eba299c030cb27f7a565501ff8cd8065798e"
 ],
 "5315": [
  "cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep/first_seed_ledger/aux_29l/HANDOFF_NDP_29L.md",
  "dd69362835b334bdc7ca87dd97e35744130fefd5618a8056863bea70cff33a82"
 ],
 "5316": [
  "cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep/first_seed_ledger/aux_29l/CLAIMS_HANDOFF_NDP_29L.txt",
  "ae9cda52f218001594aa811db9fe95b3d883b9009e694646fc83e63d1548d380"
 ],
 "5317": [
  "cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep/first_seed_ledger/aux_29l/ndp29l.py",
  "a3f8cb3b2a90dff9c7759de52388689495bfa5e2c39d781893c3fded33771c64"
 ],
 "5318": [
  "cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep/first_seed_ledger/aux_29l/records/first.txt",
  "fc758f3422292ebb2b734a93803b796d77033b51b32543939dedb72d90b8e11d"
 ],
 "5320": [
  "cl1329_keyan11/aux_29l/HANDOFF_AUX_29L.md",
  "c1292364f0785df010202dbb9020ab2b2493ced033ed74c9f234f32a01195cbd"
 ],
 "5321": [
  "cl1329_keyan11/aux_29l/CLAIMS_HANDOFF_AUX_29L.txt",
  "701ddb8f9a5e09a2a745e4e4c368ecc947928c30c7cd2172d29586fc5060bde0"
 ],
 "5322": [
  "cl1329_keyan11/aux_29l/request_ab29l.py",
  "194efd0c9f8c2554965f050ef23a3fa7b855c278a5b39b83064fbee99382a597"
 ],
 "5323": [
  "cl1329_keyan11/aux_29l/request_wf29l.py",
  "1353dd9e7b2d0c6fdc11f3a201837e35fdb71fcaf16908b348d1085018e332ce"
 ],
 "5324": [
  "cl1329_keyan11/aux_29l/records/verify_nd_l.txt",
  "6f5f02fa6a5f25794720ee919201d16f70d1af78ec01e84ddd3f1e6c14663cd2"
 ],
 "5325": [
  "cl1329_keyan11/aux_29l/records/verify_ab_l.txt",
  "fd38b30f44a969a5bfa44c7f7f68c7e5945c907905197cff45f9048b16fad0f7"
 ],
 "5326": [
  "cl1329_keyan11/aux_29l/records/verify_wf_l.txt",
  "b06fc96071cb306a67820cefb78438ab0b70eb0021200488ded0a3947f282047"
 ],
 "5330": [
  "cl_mainline_coord_resume_20261226\\takeover\\ab_ratio_diagnose_29l.py",
  "1c3f6dc07092832354cc5057bc859d6f052ef627c8fecbfa0fd5576f103064ca"
 ],
 "5331": [
  "cl_mainline_coord_resume_20261226\\takeover\\records/ab_ratio_diagnose_29l.txt",
  "e1658b3acf03fe1e1f2976d5523e13af8d209cc076b9b2a9583fbc215ad5f068"
 ],
 "5332": [
  "cl_mainline_coord_resume_20261226\\takeover\\records/29l_dispatch_status.json",
  "a887b86245957c50d19dfcfd4ede77e99135a54c2864c20e595f513a3d683eb2"
 ],
 "5350": [
  "cl1332_mtr_nuplan_118/primary_29a/env_29h/29i/29k/HANDOFF_P06_BASE_29L.md",
  "3a830f8a6880359975ff0459ae07ddf901bf71e1498945c596bd710ddb75b384"
 ],
 "5351": [
  "cl1332_mtr_nuplan_118/primary_29a/env_29h/29i/29k/CLAIMS_HANDOFF_P06_BASE_29L.txt",
  "d2ec1c4190dfa1713c38c29a5dd2aaa9bc5e86a64ed2f3a80c47c8771bbb6bb0"
 ],
 "5360": [
  "cl_mainline_coord_resume_20261226\\takeover\\aux_29l_ndp/HANDOFF_NDP_29L.md",
  "5e3e65b8596be7bbc19482ead674585047d6df822f108742062f77fa09a6f3c4"
 ],
 "5361": [
  "cl_mainline_coord_resume_20261226\\takeover\\aux_29l_ndp/CLAIMS_HANDOFF_NDP_29L.txt",
  "ae07da3049dbd8a93135ad1f51330f9a8e7e3e92688e198c6b9a9fe7ee605f86"
 ],
 "5362": [
  "cl_mainline_coord_resume_20261226\\takeover\\aux_29l_ndp/combine.py",
  "ed4d86cb8912bc84205566f382172c3380c6f99891600b2604651c7a04716321"
 ],
 "5363": [
  "cl_mainline_coord_resume_20261226\\takeover\\aux_29l_ndp/records/first.txt",
  "5d391f4b6342fff323c8fd6277966bb9bef9025a6ac4cec98b8c3e8606a3c0ca"
 ],
 "5364": [
  "cl_mainline_coord_resume_20261226\\takeover\\aux_29l_ndp/records/run.txt",
  "d26247f6db65a57b3c3e1454de16c855e218a0d307df868339657fba0ab7238a"
 ],
 "5370": [
  "cl_mainline_coord_resume_20261226\\takeover\\aux_29l_womd/HANDOFF_WOMD29.md",
  "6212cd08fa49dac1e24b06c14cdd08e8edd84fa8fa50ed8dc6bab83cbe93f153"
 ],
 "5371": [
  "cl_mainline_coord_resume_20261226\\takeover\\aux_29l_womd/CLAIMS_HANDOFF_WOMD29.txt",
  "3ea3f37bf20b78132470550290e7822ba35730922798ecd9b5b18469ee190c19"
 ],
 "5372": [
  "cl_mainline_coord_resume_20261226\\takeover\\aux_29l_womd/womd29.py",
  "658adb7e54536136c60b34085f613a45f94b1faf3b3b9ca8cd39276791f2776e"
 ],
 "5373": [
  "cl_mainline_coord_resume_20261226\\takeover\\aux_29l_womd/verify_womd29.py",
  "33ccaf8176f6bc4ca22e75185e875372589d18f4bb26a36ce68565338149a774"
 ],
 "5374": [
  "cl_mainline_coord_resume_20261226\\takeover\\aux_29l_womd/records/verify_first.txt",
  "02e977868f9a2a4414c7c26295c4b56efd23768e467e2865f38f51667d062677"
 ],
 "5380": [
  "cl993_ndpnet_densetnt_seed08_ledger_criticalpath/range_a04_29l/HANDOFF_DENSE_A04_29L.md",
  "bd8b2c63545d038c8fd3bf3451c680c0166e7328a19e0999297bf4074d0f55de"
 ],
 "5381": [
  "cl993_ndpnet_densetnt_seed08_ledger_criticalpath/range_a04_29l/CLAIMS_HANDOFF_DENSE_A04_29L.txt",
  "8e37608b57f4e3a3cc56c057ba53223a6fab7c22302b9c7879990b155b6a28d1"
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

for j in [5160,5190,5240,5270,5315,5320,5350,5360,5370,5380]:pair(j)
for i,tail in ((5234,"checks 49 pass"),(5243,"RESULT: PASS"),(5283,"PASS 116 synthetic and source checks"),(5290,"ACCEPTED_CHECK 11"),(5318,"RESULT: PASS"),(5363,"FINISHED integration observations 28"),(5374,"RESULT: PASS")):
    check("first %d"%i,v[i].strip().splitlines()[-1],tail)
for i in (5324,5325,5326):
    check("candidate %d"%i,v[i].strip().splitlines()[-1],"exit observed 0 expected 0")
log=json.loads(v[5332])
check("which",[k for k,_,_ in log],['hlink','hab5','hwf4','auxnd','auxdt','hsource','pkenv','pkproducer','hreda'])
for k,qs,status in log:
    check(k+' acknowledged', all(q["t"]==json.loads(q["r"])["threadId"] for q in qs),True)
    check(k+' current',status["id"] in {json.loads(q["r"])["turnId"] for q in qs},True)
    check(k+' accepted',status['status'] in ('inProgress','completed'),True)
    print(k,'phase',status['status'])
check('separate',len(set(qs[0]['t'] for k,qs,t in log)),9)
check("self after",sha(script.read_bytes()),sys.argv[1])
print("ACCEPTED_CHECK",len(pins))

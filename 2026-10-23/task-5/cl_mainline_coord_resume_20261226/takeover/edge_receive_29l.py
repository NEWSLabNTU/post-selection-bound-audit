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
 "5270": [
  "cl_mainline_coord_resume_20261226\\takeover\\P06_P09_NEXT_29L.md",
  "9878618d2c98e1c4a3213b0df53872c6cfcc8bf1b83f2f7d383c015ee8af8363"
 ],
 "5271": [
  "cl_mainline_coord_resume_20261226\\takeover\\CLAIMS_P06_P09_NEXT_29L.txt",
  "60c1075f9176c34cac588d54ee70499f00c0adb2010fe1b649283aadd69e9fa9"
 ],
 "5392": [
  "cl_mainline_coord_resume_20261226/p09_reader_29h/edge_29h/29i/29l/HANDOFF_P09_COMBO_29L.md",
  "c48c08096ff3ed718eda03e819721339b275e6d8e300d123419efb86f108000b"
 ],
 "5393": [
  "cl_mainline_coord_resume_20261226/p09_reader_29h/edge_29h/29i/29l/CLAIMS_HANDOFF_P09_COMBO_29L.txt",
  "471e5571f35e12f00f6d67ce8a6df7f7d1893247a231c8932c534d32afee4396"
 ],
 "5394": [
  "cl_mainline_coord_resume_20261226/p09_reader_29h/edge_29h/29i/29l/check_layers.py",
  "cae648e2e2d01fdb095b9746fed73f13e4b9a4f3bfcb6b8c8d69e5ebe1dbff14"
 ],
 "5395": [
  "cl_mainline_coord_resume_20261226/p09_reader_29h/edge_29h/29i/29l/records/layers/first.txt",
  "1e064dd6abec8450e661f9e6b0ec161e7a31c51d8088a0155980a2e07785e13a"
 ],
 "5396": [
  "cl1332_mtr_nuplan_118/primary_29a/env_29h/29i/29l/P06_DEPLOY_DELTA_29L.sh",
  "a968c7455a009c613512c632aace4b6ce026004f9cf14c7c9013b7dd7be84660"
 ],
 "5430": [
  "cl1331_wf_nuplan_142/primary_29a/host_29h/edge_29h/29i/29l/HANDOFF_P09_RESERVATION_29L.md",
  "899ffc025a766302606962743962384828da930d560fad0eadee8238b48ac1e6"
 ],
 "5431": [
  "cl1331_wf_nuplan_142/primary_29a/host_29h/edge_29h/29i/29l/CLAIMS_HANDOFF_P09_RESERVATION_29L.txt",
  "a820d76d305c40960db199ce4b6a4f6ec6b66a06b69c87de3545fa87a5ada090"
 ],
 "5432": [
  "cl1331_wf_nuplan_142/primary_29a/host_29h/edge_29h/29i/29l/reservation29l.py",
  "2eb884796c862338652709a0c494e17f95b9f157fcca3f93d0077edccfddc797"
 ],
 "5433": [
  "cl_supp04_paired_futures_20261229/HANDOFF_29J_B3_CLOCK.md",
  "93d7da407ea9eed267eae17bbaf49a1a518f86937fa6f815024dc9040e4d2c0c"
 ],
 "5434": [
  "cl_supp04_paired_futures_20261229/CLAIMS_HANDOFF_29J_B3_CLOCK.txt",
  "c61a58091938bc59c8f400c0c4aebcbb56b770fa5dce2a985da22ccf69fdf704"
 ],
 "5455": [
  "cl_mainline_coord_resume_20261226\\takeover\\EXECUTE_NDP_A25_A27_29L_r5.md",
  "3135757a1a085c55cac9e0648fe4323d72f668ca224db0af8980ee9cf70d7a51"
 ],
 "5456": [
  "cl_mainline_coord_resume_20261226\\takeover\\CLAIMS_EXECUTE_NDP_A25_A27_29L_r5.txt",
  "1677e628243dc046f7d04c97f75def9542f4e61f28f250e40a4ee6500fc7cbb6"
 ],
 "5460": [
  "cl1332_mtr_nuplan_118/primary_29a/env_29h/29i/29l/control_list_r2/P06_DEPLOY_DELTA_29L_r2.sh",
  "e0bad52faca36a30b4c92c1b71a5508461badb1e32e58743692fccf646d60b1a"
 ],
 "5461": [
  "cl1332_mtr_nuplan_118/primary_29a/env_29h/29i/29l/control_list_r2/PLAN_LIST_R2.md",
  "667ddbd737bb4eeb39fd87e2967313874a441d9c10cc9191db57d8a94a7bf3cd"
 ],
 "5462": [
  "cl1332_mtr_nuplan_118/primary_29a/env_29h/29i/29l/control_list_r2/CLAIMS_PLAN_LIST_R2.txt",
  "95f8b7d2fdceef09f5eff0baeaf0db00fe28070577c94b2a025ece9c44d589aa"
 ],
 "5463": [
  "cl1332_mtr_nuplan_118/primary_29a/env_29h/29i/29l/control_list_r2/records/accept_list_r2.txt",
  "6631984118ccd6806d0a9722df60099762a837a280d392aba7ac25a7cf42b8a0"
 ],
 "5464": [
  "cl1332_mtr_nuplan_118/primary_29a/env_29h/29i/29l/control_list_r2/records/DIFF_29L_R2.txt",
  "7cd48b2c61234ce30279862a3c4e1025ef6ad2e3f60aebd1f06856ad9c130c75"
 ],
 "5465": [
  "cl1332_mtr_nuplan_118/primary_29a/env_29h/29i/29l/control_list_r2/records/compare_raw.txt",
  "8138f90e1699ff6f1e6346a36d7f425aa1f501a11422a033150b8cadfb776382"
 ],
 "5466": [
  "cl436_womd_reader_implementation/s12/records/aux_29l/site_only/HANDOFF_AB_29L_SITE_BYTES_r2.md",
  "1a56211ca7197f163f6b25c791a1881cb6305855477e6d2a9afb2fdeb45f90f8"
 ],
 "5467": [
  "cl436_womd_reader_implementation/s12/records/aux_29l/site_only/CLAIMS_HANDOFF_AB_29L_SITE_BYTES_r2.txt",
  "9ff8728edf1aec9f69afc9f31bb22b8eb023c1fea7cc3bd552d29d7aa0f063c6"
 ],
 "5468": [
  "cl436_womd_reader_implementation/s12/records/aux_29l/site_only/ab_bytes_29l.py",
  "56d11fc520d79c96d37704e37a98f54f6f2be6e2551b0002adbf9024464474d0"
 ],
 "5469": [
  "cl436_womd_reader_implementation/s12/records/aux_29l/site_only/records/bytes.stdout.txt",
  "f8777a4df8399fafa2fd296e14bd49fada6554cbe7767ff3cd60b1debbfe934f"
 ],
 "5470": [
  "cl436_womd_reader_implementation/s12/records/aux_29l/site_only/../remaining/records/remaining.stdout.txt",
  "e9827e0bf340d50fcc4bd70d219c6a413b889415ae2cd670627df585642096ce"
 ],
 "5471": [
  "cl_mainline_coord_resume_20261226\\takeover\\aux_29l_wf_history/HANDOFF_WF_HISTORY.md",
  "2567f11ab672f03e96392e2a5c359bea8e9d550758e40788109c184e4cc79688"
 ],
 "5472": [
  "cl_mainline_coord_resume_20261226\\takeover\\aux_29l_wf_history/CLAIMS_HANDOFF_WF_HISTORY.txt",
  "29573b08cb2c486f7973ea8ef158f8c0c9b083ccac2d4270d2b20becf6c4f28a"
 ],
 "5473": [
  "cl_mainline_coord_resume_20261226\\takeover\\aux_29l_wf_history/wf_history.py",
  "20ddf78de5533e2fa315c7f9a09e03766f64b30eeef081b47fc9703bf39dabe8"
 ],
 "5474": [
  "cl_mainline_coord_resume_20261226\\takeover\\aux_29l_wf_history/records/verify_first.txt",
  "ad1e3e37925be99b6b32b98c0f8a80ade9f48851d1f5f92ae524422939b9bc46"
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

for j in [5430,5392,5270,5433,5461,5455,5466,5471]:pair(j)
check('new type only',v[5460]==v[5396].replace("control_ids=controls","control_ids=[list(pair) for pair in controls]"),True)
check('r2 bound',pins["5460"][1] in v[5463],True)
check('r2 positive',"CASE positive.full observed (0, True, True) expected (0, True, True)" in v[5463],True)
check('58 cases',sum(line.startswith('CASE ') for line in v[5463].splitlines()),58)
for i in (5463,5395,5474):
    check(str(i),'RESULT: PASS' in v[i].splitlines(),True)
for i in (5394,5432,5468,5473):
    check(str(i)+' tree',type(ast.parse(v[i])) is ast.Module,True)
check("self after",sha(script.read_bytes()),sys.argv[1])
print("ACCEPTED_CHECK",len(pins))

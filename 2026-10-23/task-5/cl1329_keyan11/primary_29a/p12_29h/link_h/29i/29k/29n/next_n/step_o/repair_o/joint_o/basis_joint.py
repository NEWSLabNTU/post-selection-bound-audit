from pathlib import Path
import hashlib
D=Path(__file__).resolve().parent
T=D.parents[10]
A=T/'cl_mainline_coord_resume_20261226/takeover'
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
 "4038": [
  "cl_mainline_coord_resume_20261226/takeover/records/owner_primary29h.json",
  "e3fe5bdd6b7acfcc5bb8a567a8ebd15bbb4f2e249324daa20b4403d64375e4d2"
 ],
 "4456": [
  "cl993_ndpnet_densetnt_seed08_ledger_criticalpath/p12_29m/29n/ready_n/batch_n.py",
  "686ad7b9818ed743164454a471dcef7eeeb22c92c96e4da107fa88701edc7d36"
 ],
 "4535": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/step_o/repair_o/preflight_o.py",
  "83fff191b12f7a9469a583c91cedccdd7fe1c4b707f7684504a06f2b408cd7b8"
 ],
 "4544": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/step_o/repair_o/records/verify_conversion.txt",
  "8c8a4c8a0047b88876c8c758e50d40494f0a26d6503f7cd513fcd398fc583a9f"
 ],
 "4545": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/step_o/repair_o/USE_O.txt",
  "514da76d344f7c22f2d917e439a65ab21d1e8fdf638a099547aa51412398a3e5"
 ],
 "4550": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/step_o/repair_o/HANDOFF_REPAIR_O.md",
  "4aab07d27a7a5af9f0dd838b059e2074310066d51de73b49f919953fd26d437c"
 ],
 "4551": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/step_o/repair_o/CLAIMS_HANDOFF_REPAIR_O.txt",
  "1587099e31b63243324314d94ca5a3d4c98efd84f60252acec463f6e3444b9b8"
 ],
 "4553": [
  "cl_mainline_coord_resume_20261226/takeover/P09_JOIN_P12_ADMISSION_29O.md",
  "941485d5b9cf1d1cd0bb1289a1d9fdc15f8cce89b130094b708f9514cb365005"
 ],
 "4554": [
  "cl_mainline_coord_resume_20261226/takeover/CLAIMS_P09_JOIN_P12_ADMISSION_29O.txt",
  "992c8d2e157851982a181418b91a7a8082ac34987cab62de03da721daf97c81a"
 ],
 "4555": [
  "cl_mainline_coord_resume_20261226/takeover/P12_EFFECTIVE_SPACE_29O.md",
  "2fdfe9997728743e55a8d17cfa358adf5c252551effb40b9ddb9331c22216ee8"
 ],
 "4556": [
  "cl_mainline_coord_resume_20261226/takeover/CLAIMS_P12_EFFECTIVE_SPACE_29O.txt",
  "1e2ef38c1f808f47d06130a18de23dc527672c1d4a5c9616b36ab98b884047f2"
 ],
 "6196": [
  "cl_mainline_coord_resume_20261226/takeover/P12_BUDGET_29N.md",
  "60fe30ee6207a78dcde4f9739dd0730eac6e6c977b9efdb9444f9cb15e381945"
 ],
 "6250": [
  "cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep/first_seed_ledger/p12_29m/29n/next_n/REQUEST_NDP_BATCH_29N.json",
  "3db4d3e369672f315718adff067c7be4e26fe4baeef24a0e9a051656d395b494"
 ],
 "6281": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/foreground_29n.py",
  "ac586a02ae007b992277673645a4faa110a360d4b79fffe7f7b2c09ac5fd3164"
 ],
 "6282": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/run_approved.py",
  "4a561096b09eb1c331e96dd81d6f9fb022101423d68febe9a510787064fa8b66"
 ],
 "6283": [
  "cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep/first_seed_ledger/p12_29m/29n/next_n/owner_bridge.py",
  "737f3125ec8f109309ae7c8f16d1983f993b027c8af0d056ddaa6d50bfd93c9a"
 ],
 "6284": [
  "cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep/first_seed_ledger/p12_29m/29n/next_n/start_n.py",
  "f7dcd0694141700249d70029053f55b3f36d33ebdd396b84c6a71da4b7c325a0"
 ],
 "6294": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/runtime/joint_budget.py",
  "7f87b933d6c139f914f0629bb45fc169b5e85a3bb798af59acafbfcb563838a6"
 ],
 "6305": [
  "cl993_ndpnet_densetnt_seed08_ledger_criticalpath/p12_29m/29n/next_n/launch_dense.py",
  "a287e5c5b417d07b9e758d0fc94e8e1e447aa9bd1d90e88de1aeedea50a4d440"
 ],
 "6306": [
  "cl993_ndpnet_densetnt_seed08_ledger_criticalpath/p12_29m/29n/next_n/render_n.py",
  "0cf906934ac7600696f2c0e66e3ae026d6e80deb363e34ddd862000024821790"
 ],
 "6307": [
  "cl993_ndpnet_densetnt_seed08_ledger_criticalpath/p12_29m/29n/next_n/REQUEST_DENSE_ENTRY_29N.json",
  "4ae97d764adda682efdeafdf2aaf1495cb087a52fbb697abf3fb3b48eafb6218"
 ],
 "6308": [
  "cl993_ndpnet_densetnt_seed08_ledger_criticalpath/p12_29m/29n/joint_n/fit_r3/meter_r3.py",
  "9f49c6ef2a0ba92546cf4d243bcc2353ce09abd378fa532db34ddcf13613f4c8"
 ],
 "6340": [
  "cl_mainline_coord_resume_20261226/takeover/P12_AUDIT_29O.md",
  "a50a4ce6db4d5acfd6ac6085fae9cdbdc2e576f13bd6addf68499d784da97c13"
 ],
 "6366": [
  "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/capacity_29o.sh",
  "fca4b4cbc9bbb9cfe54214fb7a9622b45c7c819ae0666e5a83c18c38220782a8"
 ],
 "6425": [
  "cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep/first_seed_ledger/p12_29m/29n/next_n/step_o/preflight/HANDOFF_NDP_PREFLIGHT_29O.md",
  "7843a6dcd5cacbada595492b8ea180206c62ca3226816b88009df8c80e00cd71"
 ],
 "6429": [
  "cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep/first_seed_ledger/p12_29m/29n/next_n/step_o/preflight/WIRE.txt",
  "c91c6b46e02d1958c8a5b73a25426dddbcf7e2c4f54b34bde9c54d886aaaf380"
 ],
 "6435": [
  "cl_mainline_coord_resume_20261226/takeover/PACKAGE_CONTACT_29O.md",
  "e04f6b1433b7f389ad0faa68da4f82dd35df73df2b3aa5e1727c6241206b2fca"
 ],
 "6438": [
  "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/repair_o/HANDOFF_P12_O.md",
  "aca54cdfcd05a8f5597c3fb4eac49e8707ec4835ad114ad6de20b4f419aaa679"
 ],
 "6439": [
  "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/repair_o/CLAIMS_HANDOFF_P12_O.txt",
  "5e90348fdfdb8132907a37187dddfc2aa5bb36a550cca8f6025d181f878bd5a0"
 ],
 "6443": [
  "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/resource_o.py",
  "14e0de458f360777209b7bf3ce658a53340f03d34896bc9d131cbbce6c340b40"
 ],
 "6481": [
  "cl_mainline_coord_resume_20261226/takeover/records/accept_cg_link_29o.txt",
  "6259826b338df1798fb447d3f46c5993193fffddb7be61adc3e8a267082f0ebc"
 ]
}
def raw(i):
    p,h=ref[str(i)]
    return read(T/p,h)
import re
def bind(i):return pair(T/ref[str(i)][0],ref[str(i)][1],ref[str(i+1)][1])
order=bind(4553)
space=bind(4555)
bind(4550)
bind(6438)
def source(doc,i,j):
    s,=[v for v in doc if v.startswith('C'+str(i)+' | ')]
    _,kind,path,h=s.split(' | ')
    ck('C'+str(i),[kind,path[3:].replace(chr(92),'/'),h],['sha']+ref[str(j)])
for k in (4038,6196,6294,6305,6307,6308,6340,6435,6481):source(order,k,k)
for k,j in ((6449,4555),(6453,4535),(6454,4544),(6456,4545),(6478,4550),(6479,4551)):source(order,k,j)
for k in (6425,6429,6438,6439,6443,6366):source(space,k,k)
for i in ref:raw(i)
for i in (6340,6435,6425,6429,6438,6443,6366,6196,6308):
    for n,v in enumerate(raw(i),1):
        if v.startswith('```claims'):break
        if i in (6340,6435) and ' | sha | ' in v:break
        if i in (6308,) and not any(x in v for x in ('def ','wait','exit','elapsed','return receipt')):continue
        print(i,n,re.sub('[0-9a-fA-F]{64}','[pin]',v))
print('RESULT: PASS')

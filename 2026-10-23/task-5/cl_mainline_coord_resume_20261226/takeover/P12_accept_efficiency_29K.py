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
 "4936": [
  "cl_mainline_coord_resume_20261226\\takeover\\P12_PC_INNER_BAND_29K.md",
  "2d912b598e68321797555535956938e4fd3d0c2a7dfbf943b87f6abed91082a1"
 ],
 "4937": [
  "cl_mainline_coord_resume_20261226\\takeover\\CLAIMS_P12_PC_INNER_BAND_29K.txt",
  "47d887a77f38d7aa14242d302ea27fed1c30ad01f4189c3320d5f9d8e69a0f28"
 ],
 "4938": [
  "cl_mainline_coord_resume_20261226\\takeover\\p12_projection_k/plane_29d.py",
  "a8791fe865c4a3e27586d922af867e190723dbda6f94809a855957a72baf4c24"
 ],
 "4939": [
  "cl_mainline_coord_resume_20261226\\takeover\\p12_projection_k/records/projection.diff",
  "ae3ec23399e82de6c714f076eaaf1896e100b079932539e7a9d1879a292d9bc2"
 ],
 "4940": [
  "cl_mainline_coord_resume_20261226\\takeover\\p12_projection_k/PLAN.txt",
  "0dd756d7c40055f0eda03c50905bc9f43011882069f32551edea17f02ed98547"
 ],
 "4941": [
  "cl_mainline_coord_resume_20261226\\takeover\\p12_projection_k/test_projection.py",
  "4c2caf10f2825b93adf84fa367b75731c3918da6b8018d057bf290c3d99820e0"
 ],
 "4942": [
  "cl_mainline_coord_resume_20261226\\takeover\\p12_projection_k/records/test.txt",
  "3607c381536566278362989385a24abd6d949e791e738747a3ae08010d0a8517"
 ],
 "4964": [
  "cl1331_wf_nuplan_142/primary_29a/host_29h/edge_29h/29i/29j/live29j.py",
  "3a7a76306ecbb4e457ffbc5cec4da46541dfbf47bf479d7b47279a90186859b8"
 ],
 "4965": [
  "cl1331_wf_nuplan_142/primary_29a/host_29h/edge_29h/29i/29j/records/first_live.txt",
  "7d3d5dd86ca403df8f3d515bea18d089ecd72b08cbdccab013630597310fd779"
 ],
 "4983": [
  "cl_mainline_coord_resume_20261226\\takeover\\p12_projection_k/HANDOFF_P12_PROJECTION_PC.md",
  "b99c09fe25ac955f831fdf9f1d80b8921e74bd6d18520dee071dd70ff57478b7"
 ],
 "4984": [
  "cl_mainline_coord_resume_20261226\\takeover\\p12_projection_k/CLAIMS_HANDOFF_P12_PROJECTION_PC.txt",
  "153f5e628cabf16bfb1d659d799f9660524c5692d2d45e0f683d1687ad01de5c"
 ],
 "5014": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/efficiency_join/HANDOFF_JOIN_29K.md",
  "608376765ba165d097819e1a2f77039141b39a97b52ae65b0ba82dce69756710"
 ],
 "5015": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/efficiency_join/CLAIMS_HANDOFF_JOIN_29K.txt",
  "058180febe7525ae1d716c95bb6f41d837d2d61764b801670d256169bb59f0c6"
 ],
 "5016": [
  "cl1332_mtr_nuplan_118/primary_29a/env_29h/29i/29j/HANDOFF_P06_29J.md",
  "ec926f50191aeb736cdf75e31973bfa66388add07952360fd0ebfca47bd2f020"
 ],
 "5017": [
  "cl1332_mtr_nuplan_118/primary_29a/env_29h/29i/29j/CLAIMS_HANDOFF_P06_29J.txt",
  "df95837a5e023deebe1437d403eaae5ad749f98b2f0dad8ca8e228439f972f38"
 ],
 "5018": [
  "cl1331_wf_nuplan_142/primary_29a/host_29h/edge_29h/29i/29j/HANDOFF_P09_ENDPOINTS_29J_r2.md",
  "ced4c8cd0078515e262382783ec797a77ce4c696a100ccd191f0f77d04c56ccc"
 ],
 "5019": [
  "cl1331_wf_nuplan_142/primary_29a/host_29h/edge_29h/29i/29j/CLAIMS_HANDOFF_P09_ENDPOINTS_29J_r2.txt",
  "3db5068592949cf2dffed4078424b011ec85320011f454efeed0e869259cc4b2"
 ],
 "5020": [
  "cl1329_keyan11\\primary_29a\\p12_29h\\link_h\\29i\\29k\\efficiency_join\\records\\join_8.txt",
  "7b7c6388b62c0dc7fb8a052e0fe4cc6768b033ee661b98d9a32eb9a82c867cc4"
 ],
 "5021": [
  "cl1329_keyan11\\primary_29a\\p12_29h\\link_h\\29i\\29k\\efficiency_join\\records\\join_base.txt",
  "7f3edfc9833fd9445729f9afb8e4b0f33eb251e2edc6915bb4307b506e5a3811"
 ],
 "5022": [
  "cl1329_keyan11\\primary_29a\\p12_29h\\link_h\\29i\\29k\\efficiency_join\\records\\join_joined.txt",
  "6f9f502b33f44361a0b85f787bb4e6f764da080191c4465401c8b7d6b0d43030"
 ],
 "5023": [
  "cl1332_mtr_nuplan_118\\primary_29a\\env_29h\\29i\\29j_r3\\records\\accept_29j.txt",
  "79ce04d4628c44a2e080b362628203c34b284203e45653e2e1dc9beaba7486f3"
 ],
 "5024": [
  "cl1329_keyan11\\primary_29a\\p12_29h\\link_h\\29i\\29k\\efficiency_join\\records\\build_join.txt",
  "6fb10029594959715b694148e7d795a72f10bb659d7088fafa1794ea1e355d4f"
 ],
 "5025": [
  "cl1329_keyan11\\primary_29a\\p12_29h\\link_h\\29i\\29k\\efficiency_join\\paired_h.py",
  "eadb285d49669a17c8a59525f114bc458cab9937674955bfce19b7a2f34423e2"
 ],
 "5026": [
  "cl1329_keyan11\\primary_29a\\p12_29h\\link_h\\29i\\29k\\efficiency_join\\reduce_29g.py",
  "b283eaf49b70d0a3200b73e97508e983181b5f8fad5af0b8c96e55ab1beea85f"
 ],
 "5027": [
  "cl1329_keyan11\\primary_29a\\p12_29h\\link_h\\29i\\29k\\efficiency_join\\plane_29d.py",
  "686508b0dd134109879aadfaa65a8340c3c07321d6c885f622d3f36855464bd2"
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

for j in [4936,4983,5014,5016,5018]:pair(j)
for key,s in [(5014, [5020,5021,5022,5024,5025,5026,5027]),(5016,[5023]),(5018,[4964,4965]),(4983,[4938,4939,4940,4941,4942])]:
    for t in s: check('C%d references %d'%(key,t),pins[str(t)][1] in v[key],True)
for t in (5020,5021,5022):
    check('manual '+str(t),('RESULT: PASS' in v[t] and v[t].strip().endswith('exit observed 0 expected 0')),True)
check('81 cases','unique cases observed 81 expected 81' in v[5023] and 'planned observed 81 expected 81' in v[5023] and v[5023].strip().endswith('RESULT: PASS'),True)
check('first gap and timing',[s for s in v[5020].splitlines() if s.startswith('local 8 ')],['local 8 point previous_us 18193900 candidate_us 1171363 rss 42356736 peak_before_old_oracle 42356736 original_phase_peak 42364928 gap_over [3]','local 8 first previous_us 11501949 candidate_us 661410 rss 43253760 peak_before_old_oracle 43253760 original_phase_peak 43134976 gap_over []'])
check('NA preserved','False undefined observed 74 expected 74' in v[5022],True)

check("self after",sha(script.read_bytes()),sys.argv[1])
print("ACCEPTED_CHECK",len(pins))

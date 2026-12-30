from pathlib import Path
import hashlib, re, sys
D=Path(__file__).resolve().parent
T=Path(r"D:\Codex\2026-10-23\task-5")
def sha(data):
    return hashlib.sha256(data).hexdigest()
def ck(key,obs,want):
    print(key,'observed=',obs,'expected=',want,flush=True)
    if obs != want:
        raise SystemExit(1)
def pin(i):
    name,want=P[str(i)]
    file=T/name
    ck(f'C{i} file {name}',file.is_file(),True)
    raw=file.read_bytes()
    ck(f'C{i} hash',sha(raw),want)
    return raw
def self_pin():
    ck('script',sha(Path(__file__).read_bytes()),sys.argv[1])
def ticket(doc,receipt):
    proof=pin(receipt).decode('utf-8-sig').splitlines()
    ck('last',proof[-1],'RESULT: PASS')
    raw=pin(doc)
    ck('filled',[x for x in proof if x.startswith('draft sha256 after fill: ')],['draft sha256 after fill: '+sha(raw)])
    return raw.decode('utf-8-sig').splitlines()
P={
 "22": [
  "cl1332_mtr_nuplan_118\\exec\\scoring_prelaunch\\r3\\bundle_s06\\candidate_01\\f3_inputs.py",
  "8a0ba0883c1305e366ebd538aad13d4f4ad2d00f4c50c0ef9e27ce6958d60064"
 ],
 "23": [
  "cl1332_mtr_nuplan_118\\exec\\scoring_prelaunch\\r3\\bundle_s06\\candidate_01\\access_io.py",
  "bfd80d4318b20d7963af8cea7f77dbc6747eccb0b92d6c28d9acaef7a9039ecb"
 ],
 "24": [
  "cl1332_mtr_nuplan_118\\exec\\scoring_prelaunch\\r3\\bundle_s06\\candidate_01\\scoring_entries.py",
  "c9097faceb75cfebbaafc4cf5f75bb026c6459cebf3738ad62ed26d899e5dcc3"
 ],
 "67": [
  "cl829_mtr_formal_training_entry\\exec\\mtr_scoring_20261212\\bundle_s06_r2\\candidate_01\\wfledger\\history.py",
  "14abf3e9ddaa7e048d6e11e00756505665f08fda87c6377a99f366194024359f"
 ],
 "158": [
  "cl858_handoff_wayformer_review_4\\nuplan_142_short\\posttraining_consult\\executor_prep\\MTR_REPLICATION_PLAN_SIGNATURE_CANDIDATE_v2.md",
  "291d9d0d657f4d10c484b7fc323695c7e056d294e4c356cf1c5e444d6cf9653d"
 ],
 "279": [
  "cl1332_mtr_nuplan_118\\exec\\site241\\remote\\r03_full.sh",
  "454094fcc9cafbf7f07156af6782b6f3b051626fd56d116d173ee546d5a0f109"
 ],
 "285": [
  "cl783_mtr_design_r10\\DESIGN_MTR_THIRD_MODEL_20261130_r10_r7.md",
  "e14decb1144a8547196afdfe2f729b92a7e9120b3f6436adfd2a820e1c2de24a"
 ],
 "540": [
  "cl131_post_seed2_tools\\REPORT_CL131_A.md",
  "5b368db303f6a3fc924ad686d847139c6dad8c2a6bfe45aba3db78cf2704d8e8"
 ],
 "818": [
  "cl100_f3_scorer\\ego_scorer.py",
  "2c422b8302c84369941da6d15eb42ccc5c90c3ce3c6a28035719e65a931c7bb5"
 ],
 "819": [
  "cl100_f3_scorer\\reference_predictors.py",
  "c742eae5f289b9b1df5e3c86caf8b3394b40837e5aae932980cc60ef7dc6d9bb"
 ],
 "820": [
  "cl443_wayformer_plan_v0_3\\out\\WAYFORMER_REPLICATION_PLAN_NUPLAN_v1_0_CANDIDATE_2.md",
  "405f50ad76e8516c7698a1e8c42f4221807cf4481e0422e272f9b4ee0f99a69e"
 ],
 "823": [
  "cl134_registration_amendment\\REGISTRATION_AMENDMENT_STAGE2_v1_0_FROZEN.md",
  "9bc95cf8b327f73cb0d9077c63e60ef1116cfde286b4c7d3f52ea685de3390fd"
 ],
 "824": [
  "cl134_registration_amendment\\REGISTRATION_AMENDMENT_STAGE2_v1_0_ADDENDUM_01.md",
  "7f8aeb9bd1519902ea5d4b4f8ef50aab18bbf718db987b44a7fd5a20507448c5"
 ],
 "5823": [
  "cl131_post_seed2_tools\\tools\\cl131\\scoring.py",
  "3c8b467814eb20aa9fe3df65785c8776c9eef127cfd809133fb70c77845f3231"
 ],
 "7165": [
  "cl_mainline_coord_resume_20261226\\takeover\\records\\release131_29p_source\\cache_build.py",
  "fdafc9f08ac28cdb459d041a8a8957e7d470160f1f2f89702495473f49d6bea2"
 ],
 "7818": [
  "cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\dev08_29n\\next_n\\step_o\\install_ready\\ready2\\r2\\step_p\\release_a\\step_q\\step_q3\\step_q4\\step_q5\\software_5.py",
  "b135741a0619cf0420f81050aa7308a40f4f7c4942621723c605c54c24b3d203"
 ]
}
self_pin()
for i,p in [(823,r'最低可用性门（F3）'),(824,'^$ignored'),(820,r'nuPlan F3 两比较|最低可用性门失败'),(819,'REPORT_CL_v1_01'),(5823,'EGO_SCORER_SHA|REFERENCE_PREDICTORS_SHA'),(540,r'cl100_f3_scorer'),(818,'ELIG_SHA|^def '),(22,'gate\\.|authority|scorer\\.'),(24,'gate\\.|\.gate|read_windows'),(23,r'check_split|super\(\)\.get'),(67,r'def window_id|vehicle_day:|def .*wid'),(279,r'cl149_gate'),(285,r'^C172 \|'),(158,r'^C03 \|'),(7165,'read_window_list|recording_id|anchor_timestamp'),(7818,'^SLOTS|^SOURCE|^ROLE|^def top|^def bind|^def release_parts|^def approved_4|^def anchor_4')]:
    rows=pin(i).decode('utf-8-sig').splitlines()
    for j,x in enumerate(rows,1):
        if re.search(p,x):print('METHOD',i,j,x)
# C819 names only the ordinary method note here. Extract ordinary code identity lines only.
note=T/'cl100_f3_scorer'/'REPORT_CL_v1_01.md'
print('Method note pointer',note,'present',note.is_file())
if note.is_file():
    blob=note.read_bytes()
    print('Method note hash',sha(blob))
    for j,line in enumerate(blob.decode('utf-8-sig').splitlines(),1):
        if re.search(r'eligib|\.py\b|timestamps_us|vehicle_id|_mask\b',line,re.I):
            print('METHOD NOTE',j,line[:650])
self_pin()
print('END METHODS')

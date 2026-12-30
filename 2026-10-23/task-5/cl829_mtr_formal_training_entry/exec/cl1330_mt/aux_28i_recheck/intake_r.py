from pathlib import Path
from hashlib import sha256
import datetime,sys
base=Path(__file__).resolve().parent
root=base.parents[3]
ref={int(i):x for i,x in {
 "1": [
  "cl_mainline_coord_resume_20261226\\takeover\\DISPATCH_AUX_28I.md",
  "545c7e658b59d579ca583bed67e24c4856bfd437b484f0f47519f9e633de35d7"
 ],
 "2": [
  "cl_mainline_coord_resume_20261226\\takeover\\CLAIMS_DISPATCH_AUX_28I.txt",
  "6033627b9ab50031366808a267c5d776c710843f36be120eae1652221046c77c"
 ],
 "6": [
  "cl_mainline_coord_resume_20261226\\takeover\\records\\owner_aux_28i.json",
  "86636aace6cd0e95c5e64c4581c778e8724eac8490e4b810dfcf2b29fa299311"
 ],
 "7": [
  "cl635_skills_release_active\\DISPATCH_CHECK_DISCIPLINE_v4.md",
  "32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd"
 ],
 "8": [
  "cl_mainline_operations_20261222\\REVIEW_RELEASE_07.tsv",
  "36fc431684cd438b7fb9f5c3fb77fdb5952229055c80b4f627df288c56577c6b"
 ],
 "9": [
  "cl958_reviewer_tools_v6\\r3\\gate_all.py",
  "9524f93ead4df66a3d5192bc10c8dd373b52763812d21c19dc0d4c66a8fc17b6"
 ],
 "12": [
  "cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\postjoint_pc_1227\\post27.py",
  "527b28de253313a97affcde67e4e8575cd7d6acb9db1a188dca83164409b27af"
 ],
 "13": [
  "cl1329_keyan11\\b2_1226\\pc_fallback_folds_1226\\fallback.py",
  "409c80c2bed8eb4f3b515158e57a6a420f689c0f1e2babeda045c7b583dbc046"
 ],
 "14": [
  "cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\speed_pc_1227\\segments01\\segments.py",
  "2a99058cf594401b0f79d17d203096f3fd54cb0509b9130aa2af84d926253e09"
 ],
 "15": [
  "cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\speed_remaining_pc_1228\\reduce_remaining28.py",
  "c7b5cc5f4b7a903a50a5fe1253dfb35de147ffa85f0494c533e436b0166c06f5"
 ],
 "34": [
  "cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\speed_remaining_pc_1228\\peer28.py",
  "64a23dca0689fd55fc846e026f7b925a698304ed2e13acfaec9cfc1337cc768d"
 ],
 "45": [
  "cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\aux_28i\\paired_i.py",
  "573e4591ced867284b1486d092a7858f6310aa55bc5e148de96e20ecefd40ad4"
 ],
 "46": [
  "cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\aux_28i\\manual_i.py",
  "33293410c491963eb8755889d01d9061af1015bbdf3ed10c4bd46db304dae7fb"
 ],
 "47": [
  "cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\aux_28i\\check_i.py",
  "e34323237f07fe4f5c6e5ae8ca790fd9fe240f3e3d20a4e01139fc165e9d4efa"
 ],
 "49": [
  "cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\aux_28i\\PLAN_PAIRING_28I.md",
  "99f57056ae617d63c7140ec667ae7a6784a3d2fa4a44f65b39973bd8e7da76c6"
 ],
 "50": [
  "cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\aux_28i\\CLAIMS_PLAN_PAIRING_28I.txt",
  "f807f7c200acb3019d5f34fbd3c462a4603b6c1cbfc6ce69754779b2c950d751"
 ],
 "51": [
  "cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\aux_28i\\records\\check_i.txt",
  "54ccc5cb551d3f983baca80b72b046592844fc8a3b168eba662020e81d3e6d89"
 ],
 "54": [
  "cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\aux_28i\\records\\first_evidence_i.txt",
  "079fd69683f44d16fbf7cb1b70ca841195ef0063d0ab9662e7ec2b44edf69d0c"
 ],
 "60": [
  "cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\aux_28i\\STOP_MTR_WOMD_28I.md",
  "65a90225c9ed6e439d396886b0ebdf27ea3e1a484a240c14f17419124df557d0"
 ],
 "61": [
  "cl_mainline_coord_resume_20261226\\takeover\\DISPATCH_PAIRING_AND_KEY_28I_R2.md",
  "51a33c3dcd6e2d7031215df697a885a1aad270d94292f06e1f76c10a806d5746"
 ],
 "62": [
  "cl_mainline_coord_resume_20261226\\takeover\\CLAIMS_DISPATCH_PAIRING_AND_KEY_28I_R2.txt",
  "00e8f56a17aa680fb45d52da075b522e43e70ad300896c1cfcdca9ea49e02c65"
 ]
}.items()}
def eq(k,obs,want):
    print(k,"observed=",obs,"expected=",want,flush=True)
    if obs!=want:raise SystemExit(1)
def bound(f,h):
    eq(f.name+" present",f.is_file(),True)
    body=f.read_bytes()
    eq(f.name,sha256(body).hexdigest(),h)
    return body
def verify(k):
    p,h=ref[k]
    return bound(root/p,h)
if __name__=="__main__":
    print(datetime.datetime.now().astimezone().isoformat())
    bound(Path(__file__),sys.argv[1])
    for k in [62,61,7,6,2,1,46,51,45,47,49,50,8,9,60,54,12,13,14,15,34]:
        data=verify(k)
        if k in (62,2,50):
            lines=data.decode("utf-8-sig").splitlines()
            eq("last",lines[-1],"RESULT: PASS")
            eq("body",[x for x in lines if x.startswith("draft sha256 after fill:")],["draft sha256 after fill: "+ref[k-1][1]])
    bound(Path(__file__),sys.argv[1])

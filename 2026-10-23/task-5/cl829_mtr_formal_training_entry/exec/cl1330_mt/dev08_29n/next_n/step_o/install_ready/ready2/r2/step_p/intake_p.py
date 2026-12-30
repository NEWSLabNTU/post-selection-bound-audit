from pathlib import Path
from hashlib import sha256
import sys
refs={
 "1": [
  "cl_mainline_coord_resume_20261226\\takeover\\PRIMARY_CONTACT_29P.md",
  "dda09333b57c1af86d934317f0d4e930d5737d432f5acce12ef778d0e31c4cd7"
 ],
 "2": [
  "cl_mainline_coord_resume_20261226\\takeover\\CLAIMS_PRIMARY_CONTACT_29P.txt",
  "1820c8d0fe00e5294b06ea175ffa328175cd789737fb441bf3e768315898789a"
 ],
 "3": [
  "cl635_skills_release_active\\DISPATCH_CHECK_DISCIPLINE_v4.md",
  "32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd"
 ],
 "4": [
  "cl_mainline_operations_20261222\\REVIEW_RELEASE_07.tsv",
  "36fc431684cd438b7fb9f5c3fb77fdb5952229055c80b4f627df288c56577c6b"
 ],
 "5": [
  "cl958_reviewer_tools_v6\\r3\\gate_all.py",
  "9524f93ead4df66a3d5192bc10c8dd373b52763812d21c19dc0d4c66a8fc17b6"
 ],
 "6": [
  "cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\dev08_29n\\next_n\\step_o\\install_ready\\ready2\\r2\\HANDOFF_DEV08_LINKS_R2.md",
  "bbada27ffb1669547167c12f5701066d3836c1765a66992cac3559c26d4bbef0"
 ],
 "7": [
  "cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\dev08_29n\\next_n\\step_o\\install_ready\\ready2\\r2\\CLAIMS_HANDOFF_DEV08_LINKS_R2.txt",
  "a66fcfaf96ec597e09063ad93dd743bdd0eb93a2658ebe916201184bb638e071"
 ],
 "8": [
  "cl_mainline_coord_resume_20261226\\takeover\\OWNER_1308_20261226.txt",
  "e34f0cf9e8b47067a833482453165a66d11e18ac4a7a7d80835c97f396405a0c"
 ],
 "9": [
  "cl_mainline_coord_resume_20261226\\takeover\\P06_CURRENT_BASE_AND_P12_MEASURE_29O.md",
  "6f4bc209a86de3e845eef8e2eb2f06f8302ed0f7c4dd4803718fb0e86b0eb3ec"
 ],
 "10": [
  "cl_mainline_coord_resume_20261226\\takeover\\CLAIMS_P06_CURRENT_BASE_AND_P12_MEASURE_29O.txt",
  "0ccc85c664d1dc2d7e015de6fd09761acc96002d77b2e475bb6f784cb190b318"
 ]
}
mapping={"7005":6,"7012":3,"7013":4,"7014":8,"7020":9,"7030":7,"7038":10}
def eq(key,value,wanted):
    print(key,'observed=',value,'expected=',wanted,flush=True)
    if value!=wanted:raise SystemExit(1)
def checksum(b):return sha256(b).hexdigest()
def check(i):
    p,h=refs[str(i)]
    eq('file C'+str(i),Path(p).is_file(),True)
    b=Path(p).read_bytes()
    eq('sha C'+str(i),checksum(b),h)
    return b.decode('utf-8-sig').splitlines()
def pair(i,j):
    lines=check(j)
    eq('last C'+str(j),lines[-1],'RESULT: PASS')
    eq('filled C'+str(j),[s for s in lines if s.startswith('draft sha256 after fill: ')],['draft sha256 after fill: '+refs[str(i)][1]])
    return check(i)
eq('self',checksum(Path(__file__).read_bytes()),sys.argv[1])
d=pair(1,2)
for tag,i in mapping.items():
    p,h=refs[str(i)]
    eq('order C'+tag,[s for s in d if s.startswith('C'+tag+' | ')],['C'+tag+' | sha | T5\\'+p+' | '+h])
handoff=pair(6,7)
basis=pair(9,10)
for i in (3,4,5,8):
    check(i)
eq('own work item',len([s for s in d if s.startswith('3. MTR 241 ')]),1)
print('order SHA references',len([s for s in d if ' | sha | ' in s]),'applied',len(mapping))
for i,rows in ((1,d),(6,handoff),(9,basis)):
    print('SOURCE',i)
    for n,s in enumerate(rows,1):
        if s.startswith('3. MTR 241 ') or (i==6 and ('**能证明的边界' in s or '**可直接交给原发布' in s or s.startswith('**匹配数')) ) or (i==9 and n<11 and ('cl149' in s or 'CL131' in s)):
            print(n,s)
eq('self after',checksum(Path(__file__).read_bytes()),sys.argv[1])
print('STEP ZERO 29P PASS')

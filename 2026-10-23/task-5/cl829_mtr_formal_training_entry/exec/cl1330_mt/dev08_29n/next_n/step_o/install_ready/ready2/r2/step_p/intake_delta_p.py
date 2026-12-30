from pathlib import Path
from hashlib import sha256
import sys, json
here=Path(__file__).resolve().parent
def eq(name,got,want):
    print(name,'observed=',got,'expected=',want,flush=True)
    if got!=want: raise SystemExit(1)
def sha(raw):return sha256(raw).hexdigest()
def read(i):
    name,pin=pins[str(i)]
    p=Path(name)
    eq('C%s file'%i,p.is_file(),True)
    b=p.read_bytes()
    eq('C%s SHA'%i,sha(b),pin)
    return b
def self_check():
    eq('script',sha(Path(__file__).read_bytes()),sys.argv[1])

pins={"1":["cl_mainline_coord_resume_20261226\\takeover\\PRIMARY_CONTACT_29P.md","dda09333b57c1af86d934317f0d4e930d5737d432f5acce12ef778d0e31c4cd7"],"2":["cl_mainline_coord_resume_20261226\\takeover\\CLAIMS_PRIMARY_CONTACT_29P.txt","1820c8d0fe00e5294b06ea175ffa328175cd789737fb441bf3e768315898789a"],"3":["cl635_skills_release_active\\DISPATCH_CHECK_DISCIPLINE_v4.md","32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd"],"4":["cl_mainline_operations_20261222\\REVIEW_RELEASE_07.tsv","36fc431684cd438b7fb9f5c3fb77fdb5952229055c80b4f627df288c56577c6b"],"6":["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\dev08_29n\\next_n\\step_o\\install_ready\\ready2\\r2\\HANDOFF_DEV08_LINKS_R2.md","bbada27ffb1669547167c12f5701066d3836c1765a66992cac3559c26d4bbef0"],"7":["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\dev08_29n\\next_n\\step_o\\install_ready\\ready2\\r2\\CLAIMS_HANDOFF_DEV08_LINKS_R2.txt","a66fcfaf96ec597e09063ad93dd743bdd0eb93a2658ebe916201184bb638e071"],"8":["cl_mainline_coord_resume_20261226\\takeover\\OWNER_1308_20261226.txt","e34f0cf9e8b47067a833482453165a66d11e18ac4a7a7d80835c97f396405a0c"],"13":["C:\\Users\\12254\\.codex\\skills\\research-core\\SKILL.md","2c40ce9e8df2a7f6ea437966bb872462db6b0bcca6a79527168d98c9852230e2"],"14":["C:\\Users\\12254\\.codex\\skills\\research-analysis\\SKILL.md","c1a08d440bc3a196d2a8fc91361377f59e5af593ef616a17e4979a174955681f"],"158":["cl858_handoff_wayformer_review_4\\nuplan_142_short\\posttraining_consult\\executor_prep\\MTR_REPLICATION_PLAN_SIGNATURE_CANDIDATE_v2.md","291d9d0d657f4d10c484b7fc323695c7e056d294e4c356cf1c5e444d6cf9653d"],"284":["cl783_mtr_design_r10\\SIGNATURE_2026-11-30_0228_MTR_DESIGN_R10_r7.md","8846944c4459a832d5f825225d82b2e6d8ffa95006074f9d93e11da92492b8b5"],"501":["cl_mainline_coord_resume_20261226\\takeover\\MTR_NUPLAN_EXISTING_A_29P.md","bc5d60dfa90d4457d85efb4e853c85ccad29d19dbdcb633bd6e454b348f0afb0"],"502":["cl_mainline_coord_resume_20261226\\takeover\\CLAIMS_MTR_NUPLAN_EXISTING_A_29P.txt","f5924e2157363952b2d8d7532379c6e13bb9c0bba1fb47d76f360145de7b0e8d"],"7061":["cl858_handoff_wayformer_review_4\\nuplan_142_short\\posttraining_consult\\executor_prep\\MTR_REPLICATION_PLAN_SIGNATURE_CANDIDATE_v2.md","291d9d0d657f4d10c484b7fc323695c7e056d294e4c356cf1c5e444d6cf9653d"],"7072":["cl858_handoff_wayformer_review_4\\nuplan_142_short\\posttraining_consult\\signatures_v2\\SIGNATURE_A_NUPLAN.md","52a2caa2770be117925fd28730f5219f57bf379c5bcc386b801bd0bade151258"],"7073":["cl858_handoff_wayformer_review_4\\nuplan_142_short\\posttraining_consult\\signatures_v2\\CLAIMS_SIGNATURE_A_NUPLAN_2.txt","bfd8acc3b4d236d53c9af7da1ea8e5d8dc493968e7c897537da11226d1f4500f"],"7088":["cl_mainline_coord_resume_20261226\\takeover\\records\\contact_p01.txt","2ef789efcc4b95fe37b22bf39aefd3289232de08441e2df81d718d3b03a5d118"]}
self_check()
import re
doc=read(501).decode('utf-8-sig')
links={n:[p,v] for n,p,v in re.findall(r'^C(\d+) \| sha \| T5\\(.+) \| ([a-f0-9]{64})\s*$',doc,re.M)}
for i,j in [(7012,3),(7013,4),(7014,8),(7005,6),(7030,7),(7057,1),(7058,2),(7061,158),(7062,284),(7072,7072),(7073,7073),(7088,7088)]:
    eq('source C%s'%i,links[str(i)],pins[str(j)])
r=read(7073).decode('utf-8-sig').splitlines()
eq('second receipt end',r[-1],'RESULT: PASS')
eq('second receipt target',r[0].split(' on ',1)[1].replace('/','\\'),pins['7072'][0])
eq('second receipt filled',[l for l in r if l.startswith('draft sha256 after fill: ')],['draft sha256 after fill: '+pins['7072'][1]])
eq('different text, signature and earlier record',len({pins[str(i)][1] for i in (7061,7072,7062) if str(i) in pins}|{pins['284'][1]}),3)
obs=read(7088).decode('utf-8-sig').splitlines()
for l in ['declaration count observed 3 expected 3','declaration columns observed [4, 4, 4] expected [4, 4, 4]']:
    eq('administrative control only',obs.count(l),1)
versions=dict(l.split() for l in read(4).decode('utf-8-sig').splitlines() if l.strip())
for i in (13,14):
    eq('v07 '+str(i),sha(read(i)),versions[Path(pins[str(i)][0]).parent.name])
self_check()
print('RESULT: PASS')

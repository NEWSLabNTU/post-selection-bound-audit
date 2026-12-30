from pathlib import Path
from hashlib import sha256
from datetime import datetime
import sys

base=Path(__file__).resolve().parent
root=base.parents[3]
ref={int(k):v for k,v in {
 "1": [
  "cl_mainline_coord_resume_20261226\\takeover\\DISPATCH_AUX_28I.md",
  "545c7e658b59d579ca583bed67e24c4856bfd437b484f0f47519f9e633de35d7"
 ],
 "2": [
  "cl_mainline_coord_resume_20261226\\takeover\\CLAIMS_DISPATCH_AUX_28I.txt",
  "6033627b9ab50031366808a267c5d776c710843f36be120eae1652221046c77c"
 ],
 "3": [
  "cl_mainline_coord_resume_20261226\\takeover\\RECEIPT_AUX_28H_r2.md",
  "e387d046e643b515263bd5f7622bf96a6e66f66ab7a11a8e4fcb46eff3a6a899"
 ],
 "4": [
  "cl_mainline_coord_resume_20261226\\takeover\\CLAIMS_RECEIPT_AUX_28H_r2.txt",
  "ea42cc7232e3e47aa08c3c6d1a2e7a554d946a6d51f19ed463fc371c7291db50"
 ],
 "5": [
  "cl_mainline_coord_resume_20261226\\takeover\\AUX_BOARD_20261228_r11.html",
  "42bced69bb4984845086581b01b7bc67cd8f6580cb637bb75166f995299aae42"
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
 "10": [
  "cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\range_a04_28h\\DELIVERY_MTR_WOMD_28H.md",
  "debcfc3341bab79e99ec08cd47b7ba707f3366bf44f931ca4e5826b111966e11"
 ],
 "11": [
  "cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\range_a04_28h\\CLAIMS_DELIVERY_MTR_WOMD_28H.txt",
  "5486f1cdb0142a348704d988bb573ab53811dddbd6321faf0d8a67d48ea92ac8"
 ]
}.items()}

def eq(k,a,b):
    print(k,'observed=',a,'expected=',b,flush=True)
    if a!=b: raise SystemExit(1)

def bind(p,h):
    eq(str(p)+' present',p.is_file(),True)
    raw=p.read_bytes()
    eq(p.name,sha256(raw).hexdigest(),h)
    return raw.decode('utf-8-sig').splitlines()

if __name__=='__main__':
    print('local',datetime.now().astimezone().isoformat())
    eq('script before',sha256(Path(__file__).read_bytes()).hexdigest(),sys.argv[1])
    for i in (2,1,4,3,5,6,7,8,9,11,10):
        p,h=ref[i]
        lines=bind(root/p,h)
        if i in (2,4,11):
            eq('last',lines[-1],'RESULT: PASS')
            eq('binding',[s for s in lines if s.startswith('draft sha256 after fill:')],['draft sha256 after fill: '+ref[i-1][1]])
        if i==8:
            for line in lines:
                name,digest=line.split()
                if name in ('research-core','research-analysis'):
                    bind(Path.home()/'.codex'/'skills'/name/'SKILL.md',digest)
    eq('script after',sha256(Path(__file__).read_bytes()).hexdigest(),sys.argv[1])
    print('step0 identities PASS')

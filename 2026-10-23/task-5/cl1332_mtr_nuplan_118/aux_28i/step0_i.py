"""NM 28I: fixed PC administrative files. No links are followed."""
from pathlib import Path
import hashlib, sys
W=Path(__file__).resolve().parent
T=W.parents[1]
B={
 "C2": [
  "cl_mainline_coord_resume_20261226/takeover/RECEIPT_AUX_28H_r2.md",
  "e387d046e643b515263bd5f7622bf96a6e66f66ab7a11a8e4fcb46eff3a6a899"
 ],
 "C3": [
  "cl_mainline_coord_resume_20261226/takeover/CLAIMS_RECEIPT_AUX_28H_r2.txt",
  "ea42cc7232e3e47aa08c3c6d1a2e7a554d946a6d51f19ed463fc371c7291db50"
 ],
 "C4": [
  "cl_mainline_coord_resume_20261226/takeover/AUX_BOARD_20261228_r11.html",
  "42bced69bb4984845086581b01b7bc67cd8f6580cb637bb75166f995299aae42"
 ],
 "C13": [
  "cl_mainline_coord_resume_20261226/takeover/OWNER_1308_20261226.txt",
  "e34f0cf9e8b47067a833482453165a66d11e18ac4a7a7d80835c97f396405a0c"
 ],
 "C27": [
  "cl_mainline_operations_20261222/REVIEW_RELEASE_07.tsv",
  "36fc431684cd438b7fb9f5c3fb77fdb5952229055c80b4f627df288c56577c6b"
 ],
 "C1800": [
  "cl635_skills_release_active/DISPATCH_CHECK_DISCIPLINE_v4.md",
  "32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd"
 ],
 "C3100": [
  "cl_mainline_coord_resume_20261226/takeover/records/owner_aux_28i.json",
  "86636aace6cd0e95c5e64c4581c778e8724eac8490e4b810dfcf2b29fa299311"
 ],
 "I0": [
  "cl_mainline_coord_resume_20261226/takeover/DISPATCH_AUX_28I.md",
  "545c7e658b59d579ca583bed67e24c4856bfd437b484f0f47519f9e633de35d7"
 ],
 "I1": [
  "cl_mainline_coord_resume_20261226/takeover/CLAIMS_DISPATCH_AUX_28I.txt",
  "6033627b9ab50031366808a267c5d776c710843f36be120eae1652221046c77c"
 ],
 "28h": [
  "cl1332_mtr_nuplan_118/range_a04_28h/HANDOFF_NM_A04_28H.md",
  "657ba6e3fe52fb624e9f55669cd15e4f461a09d65eafe79aec1c7a32c795d54f"
 ],
 "28hR": [
  "cl1332_mtr_nuplan_118/range_a04_28h/CLAIMS_HANDOFF_NM_A04_28H.txt",
  "f192fd39d606b3aadb1eb6fe98d47084a9f6e61fa8b51bbe42cc7c06dc54f630"
 ],
 "28d": [
  "cl1332_mtr_nuplan_118/range_a04_28d/HANDOFF_NM_A04_28D.md",
  "ccc84ef1a9a05135eec8bc3f0b27d7c0c3c50124b83084bda1e4ea4052a14577"
 ],
 "28dR": [
  "cl1332_mtr_nuplan_118/range_a04_28d/CLAIMS_HANDOFF_NM_A04_28D.txt",
  "a3b9052fd12fb93e278e7d049b87108ac01b8ddba951bd6b8b8164b7a0a1e078"
 ],
 "Core": [
  "C:/Users/12254/.codex/skills/research-core/SKILL.md",
  "2c40ce9e8df2a7f6ea437966bb872462db6b0bcca6a79527168d98c9852230e2"
 ],
 "Analysis": [
  "C:/Users/12254/.codex/skills/research-analysis/SKILL.md",
  "c1a08d440bc3a196d2a8fc91361377f59e5af593ef616a17e4979a174955681f"
 ]
}
def sha(b):return hashlib.sha256(b).hexdigest()
with (W/'records/step0_i.txt').open('x',encoding='utf-8') as out:
    def same(k,value,wanted):
        print(k,'observed',value,'expected',wanted,file=out,flush=True)
        if value!=wanted:raise SystemExit('STOP '+k)
    def read(k):
        p,h=B[k]
        same(k+' file',(T/p).is_file(),True)
        raw=(T/p).read_bytes()
        same(k+' '+p,sha(raw),h)
        return raw.decode('utf-8-sig').splitlines()
    def pair(k,r):
        rows=read(r)
        same(r+' final',rows[-1],'RESULT: PASS')
        same(r+' fill',[s for s in rows if s.startswith('draft sha256 after fill:')],['draft sha256 after fill: '+B[k][1]])
        return read(k)
    order=pair('I0','I1')
    same('before',sha(Path(__file__).read_bytes()),sys.argv[1])
    same('NM scope','N10 补按颗适用、零幅与主账隔离的本机接收校验' in order[10],True)
    same('A04 scope','已有适配不重复' in order[11],True)
    same('restriction','只用本机新造测试值' in order[14],True)
    pair('C2','C3')
    for k in ('C4','C13','C27','C1800','C3100','Core','Analysis'):read(k)
    pair('28h','28hR')
    pair('28d','28dR')
    same('after',sha(Path(__file__).read_bytes()),sys.argv[1])
    print('PC order + adjacent receipt, seven primary pins, two prior NM handoff pairs, two skills. No other receipt targets followed.',file=out)
print('28I NM step zero OK')

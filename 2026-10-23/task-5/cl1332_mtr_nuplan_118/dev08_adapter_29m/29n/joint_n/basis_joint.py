"""29N 08 administrative join only. Assigned sources only, no operational invocation."""
from pathlib import Path
import sys, hashlib, json, re
W=Path(__file__).resolve().parent
T=W.parents[3]
pins={
 "C7800": [
  "cl_mainline_coord_resume_20261226/takeover/P12_AND_DEV08_EXECUTORS_29N.md",
  "37b76810e337d5df0e8acb59da685b88e59204107d700826ddde41a6ab297ad6"
 ],
 "C7801": [
  "cl_mainline_coord_resume_20261226/takeover/CLAIMS_P12_AND_DEV08_EXECUTORS_29N.txt",
  "f5695530a2483f527409e063b31ec0ad05aa624f5f742535ee7412f1f0b5adf0"
 ],
 "C7802": [
  "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/step0_dev_n.py",
  "acdb351b2e5bf1ec510150d79b7ab04afc52d080e4e7c6d6c16f420da7cbf55f"
 ],
 "C7803": [
  "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/records/step0_dev_n.txt",
  "146407d811a62c748d3ddb0c7667715934451ec3376b9c0b46c57fdc51439964"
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
 "C4038": [
  "cl_mainline_coord_resume_20261226/takeover/records/owner_primary29h.json",
  "e3fe5bdd6b7acfcc5bb8a567a8ebd15bbb4f2e249324daa20b4403d64375e4d2"
 ],
 "C5520": [
  "cl_mainline_mtr_nuplan_heldout_20261225/DECISION_MTR_NUPLAN08_AND_HELDOUT_PATH_20261229.md",
  "730d7f168c8367a0fe650b5f34c12372a977ed456329e540aa028df125026dd1"
 ],
 "C5525": [
  "cl_mainline_coord_resume_20261226/takeover/OWNER_MTR_08_SIGN_29M.txt",
  "2dc269c712b500dd745d28e218f68949fead82ac8913a4082b24cfae727ba9a3"
 ],
 "C5800": [
  "cl_mainline_coord_resume_20261226/takeover/records/owner_primary_29n.json",
  "4f496a7374339ebf846b6328c8145c40942b75941931b766bb2ad58bb193732b"
 ],
 "C7600": [
  "cl_mainline_coord_resume_20261226/takeover/DISPATCH_PRIMARY_29N.md",
  "c27f1f6785e34ca5b1bd9f371be454b132a0632693ab8001eb074aba9c734a37"
 ],
 "C7601": [
  "cl_mainline_coord_resume_20261226/takeover/CLAIMS_DISPATCH_PRIMARY_29N.txt",
  "e09818b63f423a9aae2fd28e11c3f34ccc4c061bba4de6fefebdd4fe20139e64"
 ],
 "C7630": [
  "cl_mainline_coord_resume_20261226/takeover/CAPACITY_ORDER_29N.md",
  "f21a542559dc9e9506c46286b1f9e3cf9752f68d4c8033c61c5e17ec9ef713f2"
 ],
 "C7631": [
  "cl_mainline_coord_resume_20261226/takeover/CLAIMS_CAPACITY_ORDER_29N.txt",
  "980ff96afbdf9a9a744d16d88f6a341f37219a4a902d8654431830167cd29df7"
 ],
 "C5909": [
  "cl_mainline_coord_resume_20261226/takeover/CAPACITY_FIXTURE_29N.md",
  "84e127626b496a3200c448b0294529b46b68f69662da344bf59a2437cbcae3e1"
 ],
 "C7668": [
  "cl_mainline_coord_resume_20261226/takeover/CLAIMS_CAPACITY_FIXTURE_29N.txt",
  "e001298d1ba819d4fd9cce453b41f5b0c4b65ed8bf8cdb58bd1c8b2f31d644c5"
 ],
 "C5911": [
  "cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/GAPS_08.tsv",
  "bc57734c0b307da8eb0d1202051689ff4144fb189361e653fd2f40e09c4a1d99"
 ],
 "C5912": [
  "cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/PLAN_08_29N.md",
  "557275ea03188f5f0df3bba117ca26e4f1eaaad21f4130b7753acd0e02764234"
 ],
 "C5913": [
  "cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/CLAIMS_PLAN_08_29N.txt",
  "7c760ad46f2a5562434accbc8443e00e8947c272ad819566f07dd9610950bbd1"
 ],
 "C5915": [
  "cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/records/check_n.txt",
  "4d91eff5321831041a000c4c57ab0146aa7d9c2e07c7cbd052bdffc7e5c7cc29"
 ],
 "C5917": [
  "cl_mainline_coord_resume_20261226/takeover/records/accept_admin_primary_29n.txt",
  "373401a74183e4aa856948ab359db56715228c16a7f4b7a6cad961730144b2a2"
 ]
}
def sha(b):return hashlib.sha256(b).hexdigest()
(W/'records').mkdir(exist_ok=True)
with (W/'records/basis_joint.txt').open('x',encoding='utf-8') as out:
    def log(*args):print(*args,file=out,flush=True)
    def eq(k,a,b):
        log(k,'observed',a,'expected',b)
        if a!=b:raise SystemExit(k)
    def raw(k):
        path,pin=pins[k]
        b=(T/path).read_bytes()
        eq(k+' '+path,sha(b),pin)
        return b
    def lines(k):return raw(k).decode('utf-8-sig').splitlines()
    def pair(d,c):
        r=lines(c)
        eq(c+' last',r[-1],'RESULT: PASS')
        eq(c+' filled',[x for x in r if x.startswith('draft sha256 after fill:')],['draft sha256 after fill: '+pins[d][1]])
        return lines(d)
    def me():eq('self',sha(Path(__file__).read_bytes()),sys.argv[1])
    me()
    q=pair("C7800","C7801")
    pair("C7600","C7601")
    pair("C7630","C7631")
    pair("C5909","C7668")
    pair("C5912","C5913")
    claims={t.split(' | ')[0]:t.split(' | ')[1:] for t in q if re.match('^C[0-9]+ [|] ',t)}
    for k in ('C7802','C7803','C13','C27','C1800','C4038','C5520','C5525','C5800','C7600','C7630','C5909','C5911','C5912','C5913','C5915','C5917'):
        raw(k)
        if k not in ('C7802','C7803'):
            x={'C7600':'C5806','C7630':'C5840'}.get(k,k)
            eq('joint '+x,claims[x],['sha','T5\\'+pins[k][0].replace('/','\\'),pins[k][1]])
    eq('scope','C3、C4 和 S1、S2' in q[7],True)
    for i,t in enumerate(lines('C5911'),1):
        if re.match(r'^(C3|C4|S1|S2)\s',t):log('assigned',i,t)
    me()
    log("RESULT: PASS")

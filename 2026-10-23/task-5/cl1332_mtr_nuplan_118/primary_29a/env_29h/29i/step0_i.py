"""P06 29I. Assigned sources only, no operational invocation."""
from pathlib import Path
import sys, hashlib, json, re
W=Path(__file__).resolve().parent
T=W.parents[3]
pins={
 "C5000": [
  "cl_mainline_coord_resume_20261226/takeover/RESUME_PRIMARY_29I_r2.md",
  "28d154b6a7a86cbee459adc097e85544790422bf3e38aed36c1df5100f9e5180"
 ],
 "C5001": [
  "cl_mainline_coord_resume_20261226/takeover/CLAIMS_RESUME_PRIMARY_29I_r2.txt",
  "97bbd1b5dcec7d0675c3dcb70203f94b2c77f777609f766851ae3b21f98ca460"
 ],
 "C1800": [
  "cl635_skills_release_active/DISPATCH_CHECK_DISCIPLINE_v4.md",
  "32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd"
 ],
 "C27": [
  "cl_mainline_operations_20261222/REVIEW_RELEASE_07.tsv",
  "36fc431684cd438b7fb9f5c3fb77fdb5952229055c80b4f627df288c56577c6b"
 ],
 "Core": [
  "C:/Users/12254/.codex/skills/research-core/SKILL.md",
  "2c40ce9e8df2a7f6ea437966bb872462db6b0bcca6a79527168d98c9852230e2"
 ],
 "Analysis": [
  "C:/Users/12254/.codex/skills/research-analysis/SKILL.md",
  "c1a08d440bc3a196d2a8fc91361377f59e5af593ef616a17e4979a174955681f"
 ],
 "C4802": [
  "cl_mainline_coord_resume_20261226/takeover/records/owner_primary29h.json",
  "e3fe5bdd6b7acfcc5bb8a567a8ebd15bbb4f2e249324daa20b4403d64375e4d2"
 ],
 "C5002": [
  "cl_mainline_coord_resume_20261226/takeover/records/owner_resume_29i.json",
  "1c4b42cccadab2712de105a5409ee88cdf4b39cef7305fd37670d5a1b1574e02"
 ],
 "C4800": [
  "cl_mainline_coord_resume_20261226/takeover/P09_P06_APPOINTMENTS_29H.md",
  "11e5dfdad26e64e2c534e6a5564b3bbfc14a4b90cdc5d91b1e5876b5dfbebc35"
 ],
 "C4801": [
  "cl_mainline_coord_resume_20261226/takeover/CLAIMS_P09_P06_APPOINTMENTS_29H.txt",
  "73ffed96d256d03e637eca93e0843f8da4b71ec3fd56de67e3f7a14508200f57"
 ],
 "C5003": [
  "cl1332_mtr_nuplan_118/primary_29a/env_29h/HANDOFF_P06_29H.md",
  "8391e825fe5ee5c08d04870be3bf5fe4e6dbae7975d8bdfb1a748a4f5c03e01e"
 ],
 "C5004": [
  "cl1332_mtr_nuplan_118/primary_29a/env_29h/CLAIMS_HANDOFF_P06_29H.txt",
  "b4b8dddadba1433f52b5b6500f14758951acb8843e2199cec99e9631394c2c3d"
 ],
 "C4606": [
  "cl1332_mtr_nuplan_118/primary_29a/collect_29f/disks06.py",
  "69dc4635ea075d9783c481b89058aa325aa08be87ef5c50d00ea33d4a4bd09b6"
 ],
 "C4607": [
  "cl1332_mtr_nuplan_118/primary_29a/collect_29f/runtime06.py",
  "82a2600cdd9e562fb755a11b36c5f234e5835507311df95969ea694b270d5996"
 ],
 "C4406": [
  "cl1332_mtr_nuplan_118/primary_29a/admin_29d/ADMIN06_29D.in.json",
  "0c41ca60f6986ca5ac20a2c48c64eb17913abc895096ce0a41030d09849f47a6"
 ],
 "C4407": [
  "cl1332_mtr_nuplan_118/primary_29a/admin_29d/receive06.py",
  "6b09e6be582cb176598139bc7987f7c81b8da7bb55369f8170d3c54256a56f33"
 ],
 "C3201": [
  "cl1332_mtr_nuplan_118/exec/dev0607_gate26_pc01/start_evidence_pc01/witness.py",
  "74c618a2f4574f06c4e76f00a49cdc5bc0571b394755770af8e2b9fe82657158"
 ],
 "C3323": [
  "cl1332_mtr_nuplan_118/exec/dev0607_gate26_pc01/prestart_admin_1228/PREFLIGHT_241.in.json",
  "8caeaeed36831bfca10cfcb073987a2ce312ee9822b07e9fe5d79f1090252f0f"
 ],
 "C3206": [
  "cl1332_mtr_nuplan_118/exec/dev0607_gate26_pc01/start_evidence_pc01/01_s06_f3.in",
  "1cc3075d45a3fc419bb12a6e58eafbd53d6a9473496401af1ffdb4a9b98960fd"
 ],
 "C4807": [
  "cl1332_mtr_nuplan_118/primary_29a/env_29h/P06_ENV_29H.in.json",
  "0f3327aceb50aac03938b5b317dfecabb396f563c34b39c0a0e66a1fbbacc0fd"
 ],
 "C4810": [
  "cl1332_mtr_nuplan_118/primary_29a/env_29h/request_h_r2.py",
  "453800cfe5c692501a4ffe39ab4919d5d8cade1f6ba37f4d87bcc12cb6d019f1"
 ],
 "C4811": [
  "cl1332_mtr_nuplan_118/primary_29a/env_29h/parse_h.py",
  "a59483fb93a49cd89baad4aea0825158c3101b0cd84cb755a8030d0f6af59343"
 ],
 "C4815": [
  "cl1332_mtr_nuplan_118/primary_29a/env_29h/records/accept_h.txt",
  "c9f69e7ba7f37eeda058cc52e2493c886c2efd788152abf3a7d03954d5ed04ab"
 ],
 "C4816": [
  "cl1332_mtr_nuplan_118/primary_29a/env_29h/DELTA_AND_PORTS_P06_29H.txt",
  "0d47ca900911457a5d428d132737af6b94510e7996793d6a05ec145f45d9dbf9"
 ],
 "C4817": [
  "cl1332_mtr_nuplan_118/primary_29a/env_29h/scan_h29.py",
  "416cea903149c9bb05a15478b1647bc6de27a7f1cc9b5423a1ecdc0574aaf9c1"
 ]
}
def sha(b):return hashlib.sha256(b).hexdigest()
with (W/'records/step0_i.txt').open('x',encoding='utf-8') as out:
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
    order=pair('C5000','C5001')
    me()
    for key in ('C1800','C27','Core','Analysis'):lines(key)
    for key in ('C4802','C5002'):
        def narrow(v):
            if type(v) is str:
                for clause in re.split(r'[。；！？\r\n]',v):
                    if len(clause)<=200 and re.search(r'118|P06|241|马上继续|MTR',clause):
                        log(key,'administrative scope',clause)
            elif type(v) is dict:
                for el in v.values():narrow(el)
            elif type(v) is list:
                for el in v:narrow(el)
        narrow(json.loads(raw(key)))
    pair('C4800','C4801')
    hand=pair('C5003','C5004')
    for ref,k in [('C4038','C4802'),('C4200','C5002'),('C4055','C4800'),('C4102','C5003'),('C4103','C5004')]:
        eq('dispatch '+ref,[x.split(' | ')[-1] for x in order if x.startswith(ref+' | sha | ')],[pins[k][1]])
    for k in ('C4406','C4407','C4606','C4607','C3201','C3323','C3206','C4807','C4810','C4811','C4816','C4817','C4815'):
        eq('29H '+k,[x.split(' | ')[-1] for x in hand if x.startswith(k+' | sha | ')],[pins[k][1]])
        raw(k)
    for i in [4,5,10]:log('order',i,order[i-1])
    me()
    log('RESULT: PASS')
print('29I step zero PC only')

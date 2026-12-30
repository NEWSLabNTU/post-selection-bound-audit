"""P06 29H, only assigned PC sources. No references followed."""
from pathlib import Path
import sys,hashlib,json,re
W=Path(__file__).resolve().parent
T=W.parents[2]
P=T/'cl1332_mtr_nuplan_118'
D=P/'exec/dev0607_gate26_pc01'
pins={
 "C4800": [
  "cl_mainline_coord_resume_20261226/takeover/P09_P06_APPOINTMENTS_29H.md",
  "11e5dfdad26e64e2c534e6a5564b3bbfc14a4b90cdc5d91b1e5876b5dfbebc35"
 ],
 "C4801": [
  "cl_mainline_coord_resume_20261226/takeover/CLAIMS_P09_P06_APPOINTMENTS_29H.txt",
  "73ffed96d256d03e637eca93e0843f8da4b71ec3fd56de67e3f7a14508200f57"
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
 "C4803": [
  "cl1332_mtr_nuplan_118/primary_29a/collect_29f/HANDOFF_P06_29F.md",
  "0a813b2a1588ee386d187e2881dac161782369ee5ba844b8bc0eca807a1dcc96"
 ],
 "C4804": [
  "cl1332_mtr_nuplan_118/primary_29a/collect_29f/CLAIMS_HANDOFF_P06_29F.txt",
  "941d6db83368a88168e88f346eb9e294596a55cea06cb43159f1516b51630620"
 ],
 "C4606": [
  "cl1332_mtr_nuplan_118/primary_29a/collect_29f/disks06.py",
  "69dc4635ea075d9783c481b89058aa325aa08be87ef5c50d00ea33d4a4bd09b6"
 ],
 "C4607": [
  "cl1332_mtr_nuplan_118/primary_29a/collect_29f/runtime06.py",
  "82a2600cdd9e562fb755a11b36c5f234e5835507311df95969ea694b270d5996"
 ],
 "C4611": [
  "cl1332_mtr_nuplan_118/primary_29a/collect_29f/records/accept_f.txt",
  "6a8977fd128901509e63d552fd099ace0c441ba0a08a7516ad6c284796025d65"
 ],
 "C4600": [
  "cl_mainline_coord_resume_20261226/takeover/P06_ADMIN_COLLECTION_PREP_29F.md",
  "61b5e189305284777a2b089acd07997b26b65addff2725dfb70e1f908de46e38"
 ],
 "C4601": [
  "cl_mainline_coord_resume_20261226/takeover/CLAIMS_P06_ADMIN_COLLECTION_PREP_29F.txt",
  "eecc091abdb6aeb0612fbd82bae1a872ad199d61dd260ed01a23923548849ecb"
 ],
 "C4602": [
  "cl1332_mtr_nuplan_118/primary_29a/admin_29d/HANDOFF_P06_29D.md",
  "5620de81c765cc74caf3a6b9c0c3a959c4e35e73385ee9c5e478234064b7ab75"
 ],
 "C4603": [
  "cl1332_mtr_nuplan_118/primary_29a/admin_29d/CLAIMS_HANDOFF_P06_29D.txt",
  "55a96cc90dccd92442526eff11742531458ba50a65be46534f7e4dc21c745668"
 ],
 "C4412": [
  "cl1332_mtr_nuplan_118/primary_29a/admin_29d/DELTA_AND_INPUTS_P06_29D.txt",
  "594bde4960a9dd06c23ca9c9c099dcfb7038a357362da4de2149fce59ebcffd5"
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
 "C4612": [
  "cl1332_mtr_nuplan_118/primary_29a/collect_29f/DELTA_P06_29F.txt",
  "fc3b3bb5d995ab8acd02474704601dc049c9884d2f4062ea76b7f96ae8f6744c"
 ]
}
def sha(b):return hashlib.sha256(b).hexdigest()
with (W/'records/step0_h.txt').open('x',encoding='utf-8') as out:
    def log(*args):print(*args,file=out,flush=True)
    def eq(k,a,b):
        log(k,'observed',a,'expected',b)
        if a!=b:raise SystemExit(k)
    def read(k):
        path,pin=pins[k]
        f=T/path
        eq(k+' exists',f.is_file(),True)
        b=f.read_bytes()
        eq(k+' '+path,sha(b),pin)
        return b.decode('utf-8-sig').splitlines()
    def pair(d,c):
        r=read(c)
        eq(c+' last',r[-1],'RESULT: PASS')
        eq(c+' filled',[x for x in r if x.startswith('draft sha256 after fill:')],['draft sha256 after fill: '+pins[d][1]])
        return read(d)
    def me():eq('self',sha(Path(__file__).read_bytes()),sys.argv[1])
    order=pair('C4800','C4801')
    me()
    for key in ('C1800','C27','Core','Analysis'):read(key)
    owner=read('C4802')
    def narrow(item):
        if isinstance(item,str):
            for line in re.split(r'[\r\n。！？]',item):
                if ('118' in line or 'P06' in line or '日志' in line) and len(line)<=360:
                    log('P06 administrative clause',line)
        elif isinstance(item,dict):
            for child in item.values():narrow(child)
        elif isinstance(item,list):
            for child in item:narrow(child)
    narrow(json.loads('\n'.join(owner)))
    f=pair('C4803','C4804')
    for k in ('C4606','C4607','C4611'):read(k)
    pair('C4600','C4601')
    d=pair('C4602','C4603')
    for k in ('C4412','C4406','C4407','C3201','C3323','C3206','C4612'):
        read(k)
    for k,ref in [('C3987','C4602'),('C3990','C4412'),('C3994','C4600'),('C4038','C4802'),
                  ('C4045','C4803'),('C4046','C4804'),('C4051','C4606'),('C4052','C4607'),('C4053','C4611')]:
        eq('29H '+k,[x.split(' | ')[-1] for x in order if x.startswith(k+' | sha | ')],[pins[ref][1]])
    for k in ('C4406','C4407','C3201','C3323','C3206','C4612'):
        eq('29F '+k,[x.split(' | ')[-1] for x in f if x.startswith(k+' | sha | ')],[pins[k][1]])
    for i in (4,12,13,15):log('order',i,order[i-1])
    log('Only P06 original ordinary templates, sources and synthetic evidence. No operational logs, host or data.')
    me()
    log('RESULT: PASS')
print('P06 29H step zero')

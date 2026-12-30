"""29N 08 administrative join only. Assigned sources only, no operational invocation."""
from pathlib import Path
import sys, hashlib, json, re
W=Path(__file__).resolve().parent
T=W.parents[3]
pins={
 "C8150": [
  "cl_mainline_coord_resume_20261226/takeover/PRIMARY_SIGN_AND_ENGINE_29N.md",
  "201f4cc74507c08905872c051412234177a1a09ed2c779379ae419ac5fc71d52"
 ],
 "C8151": [
  "cl_mainline_coord_resume_20261226/takeover/CLAIMS_PRIMARY_SIGN_AND_ENGINE_29N.txt",
  "84b9e8ad8241c6cc71c7659f7a8e21b98cb55f9983bf3117d950b93b878a50a9"
 ],
 "C8152": [
  "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/sign_zero_n.py",
  "4184b8dbeb44064da38c43c38da786731c38d208cc0c936ab3813317c4759688"
 ],
 "C8153": [
  "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/records/sign_zero_n.txt",
  "56e2488bdc5efe16aa02af1a76295891112a88fd5b17f1176744a2c09e174fcb"
 ],
 "C7918": [
  "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/HANDOFF_FIELD_29N.md",
  "8dff326c2e7063392436c397f990d6db7e77d486bd9bc82ed298da3307cff04c"
 ],
 "C7919": [
  "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/CLAIMS_HANDOFF_FIELD_29N.txt",
  "f583b93255f192ff05e6e963ae0c1c01604367ce5ea66ed1bf0ea7760ce44bcf"
 ],
 "C7920": [
  "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/records/first_field_29n.txt",
  "7cd4207f26f19f070ddab52ac5c804d0718305e19d7ecaf500727ea547245a46"
 ],
 "C27": [
  "cl_mainline_operations_20261222/REVIEW_RELEASE_07.tsv",
  "36fc431684cd438b7fb9f5c3fb77fdb5952229055c80b4f627df288c56577c6b"
 ],
 "C13": [
  "cl_mainline_coord_resume_20261226/takeover/OWNER_1308_20261226.txt",
  "e34f0cf9e8b47067a833482453165a66d11e18ac4a7a7d80835c97f396405a0c"
 ],
 "C1800": [
  "cl635_skills_release_active/DISPATCH_CHECK_DISCIPLINE_v4.md",
  "32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd"
 ],
 "C4038": [
  "cl_mainline_coord_resume_20261226/takeover/records/owner_primary29h.json",
  "e3fe5bdd6b7acfcc5bb8a567a8ebd15bbb4f2e249324daa20b4403d64375e4d2"
 ],
 "C5525": [
  "cl_mainline_coord_resume_20261226/takeover/OWNER_MTR_08_SIGN_29M.txt",
  "2dc269c712b500dd745d28e218f68949fead82ac8913a4082b24cfae727ba9a3"
 ],
 "C5800": [
  "cl_mainline_coord_resume_20261226/takeover/records/owner_primary_29n.json",
  "4f496a7374339ebf846b6328c8145c40942b75941931b766bb2ad58bb193732b"
 ],
 "C5806": [
  "cl_mainline_coord_resume_20261226/takeover/DISPATCH_PRIMARY_29N.md",
  "c27f1f6785e34ca5b1bd9f371be454b132a0632693ab8001eb074aba9c734a37"
 ],
 "C5911": [
  "cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/GAPS_08.tsv",
  "bc57734c0b307da8eb0d1202051689ff4144fb189361e653fd2f40e09c4a1d99"
 ],
 "C5934": [
  "cl_mainline_coord_resume_20261226/takeover/p06_later_29n/envpath/HANDOFF_P06_ENVPATH_29N.md",
  "bbc0111f9cd1f70fddc39396815ae9e37851908bc764ecc55b6e269e84904fcf"
 ],
 "C6011": [
  "cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/joint_n/C125_REQUEST.tsv",
  "af75433331e1251a8f77e8514b913a3193a958e23f922c4afae88b90b841e7ba"
 ],
 "C6019": [
  "cl_mainline_coord_resume_20261226/takeover/PRIMARY_ORIGIN_AND_SETUP_29N.md",
  "30b139d4419c2861a5fd13bf643df97b6cfa9d068f26e6f551ea1aa8abd222be"
 ],
 "C7870": [
  "cl_mainline_coord_resume_20261226/takeover/CLAIMS_PRIMARY_ORIGIN_AND_SETUP_29N.txt",
  "f0aa76257eb8bf753407d312086dabe4c581456c5014986f7032cf4d635e91df"
 ],
 "C6039": [
  "cl_mainline_coord_resume_20261226/takeover/P06_DELTA_ACTIONS_29N_r3.md",
  "5cc339bff63849380bac0f21a34e133dadb02115fb4f61933949ad4c2e0ae661"
 ],
 "C7878": [
  "cl_mainline_coord_resume_20261226/takeover/CLAIMS_P06_DELTA_ACTIONS_29N_r3.txt",
  "f9d8a393b8e22961eedc188de99f5e68f794cbd6bf6d725fa0deb9bd38101d8f"
 ],
 "C6142": [
  "cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/ready_n/HANDOFF_READY_08.md",
  "6c6649692f5ec5f573de232d1b836cdf259bd8236e5409cbc8ba40eb77fec91e"
 ],
 "C6143": [
  "cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/ready_n/CLAIMS_HANDOFF_READY_08.txt",
  "c34f499ee152464c37889e8450898c445cbd79c767a6680fa90a75c7ed8060ee"
 ],
 "C7876": [
  "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/ready_n/records/index_c125_n.txt",
  "b0fda77d0581719d5c7a11b8d0c598631e38d7ff2f2d79d90e59ca4083ad4ccd"
 ],
 "C8154": [
  "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/ready_n/scan_c125_n.py",
  "24fdae731e286af399b48060d2839f88766896f30a6af3f63c62331e32d5ed6d"
 ],
 "C8155": [
  "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/ready_n/records/scan_c125_n.txt",
  "61f8a0ebcf1eda8c7b07db66a2e167b425f7eb5f121e7e6ba8570439bf432f6c"
 ],
 "C8173": [
  "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/FIELD_REASON_N.txt",
  "b144c9cf64f9eb3cbd40c003c8f6939c745347876af76ef3049f80fc30b52d82"
 ]
}
def sha(b):return hashlib.sha256(b).hexdigest()
(W/'records').mkdir(exist_ok=True)
with (W/'records/bind_skills_n.txt').open('x',encoding='utf-8') as out:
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
    order=pair('C8150','C8151')
    eq('step zero',lines('C8153')[-1],'RESULT: PASS')
    eq('same scope',all(t in order[9] for t in ['08 三项行政依据由 118 原岗给原版本或点名缺失的生产步骤','118 本机退件只补技能原路径与摘要绑定后另版交，不重测']),True)
    pair('C6019','C7870')
    pair('C6039','C7878')
    ready=pair('C6142','C6143')
    for k in pins:raw(k)
    eq('prior text stage',lines('C7919')[-1],'RESULT: REFUSE')
    eq('prior full history exit',json.loads(raw('C7920'))['exit_code'],1)
    err=[t for t in lines('C7919') if 'not bound (' in t]
    eq('only two skill flags',('flags: 2' in lines('C7919'),len(err)),(True,2))
    rel=lines('C27')
    eq('release names',[x.split()[0] for x in rel],['research-core','research-analysis'])
    for i,row in enumerate(rel):
        label,want=row.split()
        src=Path('C:/Users/12254/.codex/skills')/label/'SKILL.md'
        eq('release07 '+src.as_posix(),sha(src.read_bytes()),want)
        eq('same draft token '+label,row in lines('C7918')[3],True)
        eq('reported flag '+label,err[i].startswith('line 4: digest '+want[:12]),True)
    eq('previous C125 review',lines('C7876')[-1],'RESULT: PASS')
    for j,k in enumerate(['C1','C2','C5']):
        eq('241 documented scope '+k,ready[17+j].split(' | ')[:2],['| '+k,'unverified'])
        log('241 interface',ready[17+j])
    log('Status of original administrative gaps only. No replacement input and no new site or issuer check.')
    me()
    log('RESULT: PASS')

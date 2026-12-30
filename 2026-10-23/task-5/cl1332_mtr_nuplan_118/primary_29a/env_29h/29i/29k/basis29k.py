"""P06 29K. Assigned sources only, no operational invocation."""
from pathlib import Path
import sys, hashlib, json, re
W=Path(__file__).resolve().parent
T=W.parents[4]
pins={
 "C6400": [
  "cl_mainline_coord_resume_20261226/takeover/P06_P09_ORIGIN_29K.md",
  "1c499e9671f60f26cbda58f5e810cf26cc6a15fb1a7e8a86b7d69baaf863976d"
 ],
 "C6401": [
  "cl_mainline_coord_resume_20261226/takeover/CLAIMS_P06_P09_ORIGIN_29K.txt",
  "e5e12d6a1463b42bc95a655ee35fb5fa426c2d38b76dc8d2e177b03efeb1379b"
 ],
 "C4038": [
  "cl_mainline_coord_resume_20261226/takeover/records/owner_primary29h.json",
  "e3fe5bdd6b7acfcc5bb8a567a8ebd15bbb4f2e249324daa20b4403d64375e4d2"
 ],
 "C6402": [
  "cl1332_mtr_nuplan_118/primary_29a/env_29h/29i/29j/HANDOFF_P06_29J.md",
  "ec926f50191aeb736cdf75e31973bfa66388add07952360fd0ebfca47bd2f020"
 ],
 "C6403": [
  "cl1332_mtr_nuplan_118/primary_29a/env_29h/29i/29j/CLAIMS_HANDOFF_P06_29J.txt",
  "df95837a5e023deebe1437d403eaae5ad749f98b2f0dad8ca8e228439f972f38"
 ],
 "C6000": [
  "cl_mainline_coord_resume_20261226/takeover/P06_VOLUME_ORDER_29J.md",
  "ecc33b9e0214ff8bfc3cc19f3b5bd350267b65d4cc95a44342753f1f56dc0beb"
 ],
 "C6001": [
  "cl_mainline_coord_resume_20261226/takeover/CLAIMS_P06_VOLUME_ORDER_29J.txt",
  "5c67993fa75a14c38ccf133d303d67e98d26d2c5697839b6c9e444b12a961263"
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
 "C4550": [
  "cl_mainline_second_use_20261226/NOTE_TO_COORDINATOR_SUPP04_AND_SPEED_20261229.md",
  "3f21254d7968936abd2bb0611b8641bc3346ac274bf3483f3e1fa179ba43f43d"
 ],
 "C4617": [
  "cl1332_mtr_nuplan_118/primary_29a/env_29h/29i/outer_29i/HANDOFF_P06_OUTER_29I.md",
  "6c3be62c02e6a6b35e78032cf9af048dd11079d8763afe725b6e976fee9fc51d"
 ],
 "C4642": [
  "cl_mainline_coord_resume_20261226/takeover/records/owner_29k.json",
  "d71214c20a86139a0b73eda26b78e827433fad3a6558225b796c2f2967587d9f"
 ],
 "C4960": [
  "cl1332_mtr_nuplan_118/primary_29a/env_29h/29i/29j/P06_FIRST_29J.md",
  "6ef9c31d20d6f874342c49438dd2f5c2cdd8b0270f686fa04de323b9fba914b7"
 ],
 "C4961": [
  "cl1332_mtr_nuplan_118/primary_29a/env_29h/29i/29j/CLAIMS_P06_FIRST_29J.txt",
  "c4cd4e050faa59f4a3ac14deb2b5a0a94a19890f0a77031b7b9103d77d9fac94"
 ],
 "C4981": [
  "cl_mainline_coord_resume_20261226/takeover/records/P06_P09_S04_review_29K.txt",
  "0ea59d48a340dcad6123e5c763899528f35d5672822ce2059a21f81026c04bb0"
 ],
 "C5029": [
  "cl_mainline_coord_resume_20261226/takeover/records/P12_accept_efficiency_29K.txt",
  "1541fdf41ff1a47acd4c7f377cfb26678faf50cea17d6d903a8febfca329bad4"
 ],
 "C4063": [
  "cl_mainline_coord_resume_20261226/takeover/P06_REFERENCE_29H.json",
  "a4b4367f82530c0f6ff421caff600a95711eb88edabf0b9b200f9344614d70b0"
 ],
 "C4416": [
  "cl1328_wf_origin/nuplan_service241_import_pc01/short01/request_r2.sh",
  "e64a68a69e00119fca0cfe46620e0842865d651006976410e08e574fcb9678b5"
 ],
 "C4438": [
  "cl_mainline_coord_resume_20261226/takeover/records/bind_admin29i.txt",
  "ccfe6a630607f4dc2787e9b465bc03013f94d0485e60e867337276109845085d"
 ],
 "C5059": [
  "cl1332_mtr_nuplan_118/primary_29a/env_29h/29i/records/receive_i.txt",
  "df34fe1bc41ffd070a7d449d2efd4f8c18e5254b7d4c339948cc70563893d518"
 ],
 "C5302": [
  "cl_mainline_coord_resume_20261226/takeover/records/software_primary29i.txt",
  "0ff93c0bba3eb695c5c58c69bb44de3df0cbbc3dc45db9f7ccec00ae11762b64"
 ],
 "C3895": [
  "cl131_post_seed2_tools/phase_b/ssh_log.py",
  "a921bbcccfaa8e6647291d72f8651666ff7786c9a075389d73f832d0a3abe3a2"
 ],
 "C5705": [
  "cl1332_mtr_nuplan_118/primary_29a/env_29h/29i/outer_29i/P06_OUTER_29I.sh",
  "ecac1d6bb6e00bc26b57cc259d5232e9f2d541f8fdccb12f31eeb6085da8539a"
 ],
 "C5809": [
  "cl1332_mtr_nuplan_118/primary_29a/env_29h/29i/outer_29i/records/check_outer.txt",
  "b198c8d884d393b9ca129751170b1bef6b62b661e9f26a0e4b32dfd9c495b241"
 ],
 "C4618": [
  "cl1332_mtr_nuplan_118/primary_29a/env_29h/29i/outer_29i/CLAIMS_HANDOFF_P06_OUTER_29I.txt",
  "114c8cb451922e7f8fb175e112209660efefbc08ece255d0964eb4c43d50cc20"
 ],
 "C6167": [
  "cl1332_mtr_nuplan_118/primary_29a/env_29h/29i/29j_r3/records/accept_29j.txt",
  "79ce04d4628c44a2e080b362628203c34b284203e45653e2e1dc9beaba7486f3"
 ],
 "C6018": [
  "cl1332_mtr_nuplan_118/primary_29a/env_29h/29i/29j/sources29j.py",
  "c0b20e2bad7d902b2dbef48e3b698e5060e66c1e5d38f6bcc03c29f30ff56043"
 ],
 "C6020": [
  "cl1332_mtr_nuplan_118/primary_29a/env_29h/29i/29j/load29j.py",
  "4b6904cefb17ace292db3bffccfb18981b280dabe7b4c392b669e2200bb185fd"
 ],
 "C3201": [
  "cl1332_mtr_nuplan_118/exec/dev0607_gate26_pc01/start_evidence_pc01/witness.py",
  "74c618a2f4574f06c4e76f00a49cdc5bc0571b394755770af8e2b9fe82657158"
 ],
 "C3206": [
  "cl1332_mtr_nuplan_118/exec/dev0607_gate26_pc01/start_evidence_pc01/01_s06_f3.in",
  "1cc3075d45a3fc419bb12a6e58eafbd53d6a9473496401af1ffdb4a9b98960fd"
 ],
 "C4607": [
  "cl1332_mtr_nuplan_118/primary_29a/collect_29f/runtime06.py",
  "82a2600cdd9e562fb755a11b36c5f234e5835507311df95969ea694b270d5996"
 ],
 "C3323": [
  "cl1332_mtr_nuplan_118/exec/dev0607_gate26_pc01/prestart_admin_1228/PREFLIGHT_241.in.json",
  "8caeaeed36831bfca10cfcb073987a2ce312ee9822b07e9fe5d79f1090252f0f"
 ],
 "C5046": [
  "cl1332_mtr_nuplan_118/exec/dev0607_gate26_pc01/prestart_admin_1228/admin_link.py",
  "0732e2979b63a59401441b77d971ed1c6f2417dd5493e6fb6579787f5f6ef649"
 ],
 "C4231": [
  "cl1332_mtr_nuplan_118/primary_29a/admin_29d/receive06.py",
  "6b09e6be582cb176598139bc7987f7c81b8da7bb55369f8170d3c54256a56f33"
 ],
 "C4493": [
  "cl1332_mtr_nuplan_118/exec/dev0607_gate26_pc01/prepare.py",
  "45493ced8082582b3743a1a20ff813e9565f907bfbe7deee9de9776613788423"
 ],
 "C6404": [
  "cl1332_mtr_nuplan_118/primary_29a/env_29h/29i/29k/step0_29k.py",
  "9e1d80531e7490718ef57bb34077bd779d0d4b20e6edd5be83be40ca940447c5"
 ],
 "C6405": [
  "cl1332_mtr_nuplan_118/primary_29a/env_29h/29i/29k/records/step0_29k.txt",
  "6ca8cc4d6c24a1e313a06fdbcac9cefb95bea6abc21c4194cb7d7dcb08f86327"
 ],
 "C6406": [
  "cl1332_mtr_nuplan_118/primary_29a/env_29h/29i/29k/records/ORIGIN_29K.txt",
  "20360b4f71366858caa7350e79d0f9441ddcd2683afe705b2eb9e1d8b9c71f66"
 ]
}
def sha(b):return hashlib.sha256(b).hexdigest()
with (W/'records/basis29k.txt').open('x',encoding='utf-8') as out:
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
    order=pair('C6400','C6401')
    me()
    pair('C6402','C6403')
    pair('C6000','C6001')
    pair('C4960','C4961')
    pair('C4617','C4618')
    eq('only P06 and common','你就是负责人指定的 241 环境测量岗' in order[4],True)
    eq('no operational authority','禁止探测 241' in order[3] and '所有真实核准、操作和原日志由我另办' in order[4],True)
    for k in pins:
        if k not in ('C6400','C6401','C6402','C6403','C6000','C6001','C4960','C4961','C4617','C4618'):
            raw(k)
    log('pinned source count',len(pins))
    for k in ('C4642','C4981','C5029'):
        for n,x in enumerate((T/pins[k][0]).read_text(encoding='utf-8-sig').splitlines(),1):
            if 'P06' in x or 'HANDOFF_P06_29J' in x:
                log(k,n,x[:210])
    eq('81 receipt only',lines('C6167')[-1],'RESULT: PASS')
    eq('original handoff',lines('C6405')[-1],'RESULT: PASS')
    me()
    log('RESULT: PASS')
print('29K local ordinary sources only.')

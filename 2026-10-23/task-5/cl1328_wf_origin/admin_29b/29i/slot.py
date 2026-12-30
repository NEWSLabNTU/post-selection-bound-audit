"""Fresh A21 slot only, count the wrapper's directory names, never read any past log."""
import datetime as dt,hashlib
from pathlib import Path
D=Path(__file__).resolve().parent
T=D.parents[2]
REFS=[[3,"cl635_skills_release_active/DISPATCH_CHECK_DISCIPLINE_v4.md","32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd"],[12,"cl_mainline_operations_20261222/REVIEW_RELEASE_07.tsv","36fc431684cd438b7fb9f5c3fb77fdb5952229055c80b4f627df288c56577c6b"],[49,"cl131_post_seed2_tools/phase_b/ssh_log.py","a921bbcccfaa8e6647291d72f8651666ff7786c9a075389d73f832d0a3abe3a2"],[56,"cl_mainline_coord_resume_20261226/takeover/KEEPER_SLOT_29B_RESUME_29I.md","81736ee9d802def2cc37230af9bf5bcf6dc73785a8fdd1afd7347aa175e4cded"],[57,"cl_mainline_coord_resume_20261226/takeover/CLAIMS_KEEPER_SLOT_29B_RESUME_29I.txt","a32d3ea986f6cd7219bd69f597128ce519b21083462345fcd8f5952c0bb84f89"],[58,"cl_mainline_coord_resume_20261226/takeover/A21_KEEPER_SAME_29B.md","e1293c7d57d655b171de9a622b2d99b3eb799e140b1bd232a960aef585963b8c"],[59,"cl_mainline_coord_resume_20261226/takeover/CLAIMS_A21_KEEPER_SAME_29B.txt","72f2f46b88d2d33fce4579b280d313161026d06adfc77d3812b23bbe5fab25ef"],[60,"cl1328_wf_origin/admin_29b/STATUS_A21_SAME_29B.md","6e0ed555e109829a07371332953581715bb5dc7c666d09c4850aa866b8804f3d"],[61,"cl1328_wf_origin/admin_29b/CLAIMS_STATUS_A21_SAME_29B.txt","0b5c93093854026f635d6d1b167dd1e234f4cff5f9e3bf2d1f57ae6864d6a518"],[62,"cl1328_wf_origin/admin_29b/HANDOFF_WF_29B.md","3f353562082932df26e4d97c30033b81d4f87eb659f3ba9c70d1831a83299c9d"],[63,"cl1328_wf_origin/admin_29b/CLAIMS_HANDOFF_WF_29B.txt","19f85662d3d49c17aeb27fcdaf683cefe6975cdcdb90150853525f77e05aea0c"],[64,"cl1328_wf_origin/admin_29b/parent29c.sh","7ab88b694fe5e291a1702e4784b946b19b377b908b8c1859b4e1b29ed32c0f96"],[65,"cl1328_wf_origin/admin_29b/review29c.py","df0670e9a1d3f47cedfad9fc42e26f33fcfb4e6918c10eec5d856eab99927ec8"],[66,"cl1328_wf_origin/evidence_link_pc_1228/once28/pc_receipt.py","0cf4a85196fafa0435d27a66555fb334903d9c78400192fc679fab6b017c8728"],[67,"cl_mainline_coord_resume_20261226/takeover/records/owner_main_29.json","6385031bacec1b8a57184a80a35c35d97a4648e54133567a4d48833d3f4e6c20"],[68,"cl_mainline_coord_resume_20261226/takeover/records/review_primary29d.txt","3acad167805fe7cedfbabdac4c936b1f09e712b1a5a1ad8375f1d13660420de2"],[69,"cl_mainline_coord_resume_20261226/takeover/records/receive29i_a.txt","c6b1f8718b96a2276294f5753de34849deb6be70baf4623d72d55d9db453628d"],[70,"cl_mainline_coord_resume_20261226/takeover/OWNER_1308_20261226.txt","e34f0cf9e8b47067a833482453165a66d11e18ac4a7a7d80835c97f396405a0c"],[71,"cl1328_wf_origin/admin_29b/records/check.txt","a026f6e6cd4a3541a87d3fc2d11db512e8df37bad7c2e466b745ffb445f10c53"],[72,"cl1328_wf_origin/admin_29b/PLAN_CHECK29.txt","40a4e8b00792ef66c77d3db095e6c1521e0d7b9355fc9487d14a219745533c72"],[73,"cl1328_wf_origin/admin_29b/records/outer_check.txt","7bc95337936205e8249382df9e1700954bc8fde3a4f3bd96aa728993a9e32e2c"],[74,"cl_mainline_coord_resume_20261226/takeover/ORDER_ONCE_BY_KEEPER_29B.md","54e9b44a93937cf22cbba703cef9ec8949596344bbc64d291f1da54c77557647"],[75,"cl_mainline_coord_resume_20261226/takeover/CLAIMS_ORDER_ONCE_BY_KEEPER_29B.txt","81093421e158868cb79d59b4f8a3f3a89509ec2952a0ca258764cbd16833c9f1"]]
def digest(b):return hashlib.sha256(b).hexdigest()
def check(label,want,got):
    ok=want==got
    print(label,'expected',want,'observed',got,'MATCH' if ok else 'HOLD',file=o,flush=True)
    if not ok:raise SystemExit(2)
def run():
    docs={}
    for i,p,h in REFS:
        raw=(T/p).read_bytes()
        check('pin '+str(i),True,digest(raw)==h)
        if i in (12,56,57,58,59,60,61,62,63,68,69,71,73,74,75):
            docs[i]=raw.decode('utf-8-sig').splitlines()
    ref={i:(p,h) for i,p,h in REFS}
    for i,n in ((56,31),(58,17),(60,19),(62,58),(74,8)):
        check(str(i)+' PASS','RESULT: PASS',docs[i+1][-1])
        check(str(i)+' fill',True,docs[i+1][1]=='draft sha256 after fill: '+ref[i][1])
        check(str(i)+' count','claims: %d (deferred to executor: 0)'%n,docs[i+1][2])
    for name in ('research-core','research-analysis'):
        h=next(t.split()[1] for t in docs[12] if t.startswith(name+' '))
        check(name,True,digest((Path('C:/Users/12254/.codex/skills')/name/'SKILL.md').read_bytes())==h)
    check('old handoff',True,'未查到独立可用的隔离摘录' in docs[62][31])
    check('old unused',True,'未调用摘要比对' in docs[60][10] and '没有实发号' in docs[60][12])
    check('corroboration',True,'A21 not sent observed True expected True' in docs[69])
    check('prior verification','RESULT: PASS',docs[71][-1])
    check('prior comparisons',58,sum(s.endswith(' MATCH') for s in docs[71]))
    check('previous exit',True,'exit=0' in docs[73])
    check('single administrative read',True,'A21 no write or list observed [] expected []' in docs[68])
    print('This role has no independent authorized excerpt or earlier comparison, no other attempt or conflict. Original coordinator explicitly released prior slot after 12769. No reuse of an earlier number.',file=o)
    log=(T/ref[49][0]).parent/'ssh_log'
    names=[p.name for p in log.iterdir() if p.is_dir()]
    check('previous directory',True,'12769_10.4.42.241' in names)
    check('next number',12770,len(names)+1)
    check('unoccupied',False,any(x.startswith('12770_') for x in names))
    now=dt.datetime.now(dt.timezone(dt.timedelta(hours=8))).isoformat(timespec='seconds')
    print('local task clock',now,file=o)
    check('slot before individual cutoff',True,'2026-12-29T09:59:00+08:00'<=now<'2026-12-29T10:22:00+08:00')
    print('RESULT: PASS',file=o)
with (D/'records/slot.txt').open('x',encoding='utf8',newline='\n') as o:run()

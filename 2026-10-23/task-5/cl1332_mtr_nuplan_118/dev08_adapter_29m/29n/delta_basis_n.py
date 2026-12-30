"""Primary 29N item 1. Assigned sources only, no operational invocation."""
from pathlib import Path
import sys, hashlib, json, re
W=Path(__file__).resolve().parent
T=W.parents[2]
pins={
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
 "C3895": [
  "cl131_post_seed2_tools/phase_b/ssh_log.py",
  "a921bbcccfaa8e6647291d72f8651666ff7786c9a075389d73f832d0a3abe3a2"
 ],
 "C4038": [
  "cl_mainline_coord_resume_20261226/takeover/records/owner_primary29h.json",
  "e3fe5bdd6b7acfcc5bb8a567a8ebd15bbb4f2e249324daa20b4403d64375e4d2"
 ],
 "C4201": [
  "cl131_post_seed2_tools/phase_b/ssh_log/12765_10.4.42.241/meta.json",
  "cbebeea7bdfc069fbb0e933c7e287ae674ad63282a6d0ef9ee059bf00c38c474"
 ],
 "C4756": [
  "cl_mainline_coord_resume_20261226/takeover/P12_AB_WATCH_29K_r2.md",
  "eafa14dd60fc3088e6b47ad51c51799fc346d4b1a31b2693ab31f1ab602e9801"
 ],
 "C5460": [
  "cl1332_mtr_nuplan_118/primary_29a/env_29h/29i/29l/control_list_r2/P06_DEPLOY_DELTA_29L_r2.sh",
  "e0bad52faca36a30b4c92c1b71a5508461badb1e32e58743692fccf646d60b1a"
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
 "C5833": [
  "cl_mainline_mtr_nuplan_dev_20261226/GATE_WALK_EVIDENCE_R2_MTR_NUPLAN_DEV_20261226.md",
  "c7a508bfb2102d0b1266a498b307ffac081aedd20feb4b35eb1c7eea1e80bfc8"
 ],
 "C5840": [
  "cl_mainline_coord_resume_20261226/takeover/CAPACITY_ORDER_29N.md",
  "f21a542559dc9e9506c46286b1f9e3cf9752f68d4c8033c61c5e17ec9ef713f2"
 ],
 "C5941": [
  "cl131_post_seed2_tools/phase_b/ssh_log/12823_10.4.42.241/stdout.txt",
  "9fc306f978b9e74a133fce54a2fb3c3d75512c8304f1d550a94a0ff947256c9e"
 ],
 "C5971": [
  "cl_mainline_coord_resume_20261226/takeover/mtr_join3_29m/29n/P06_EXTRA_REASON_29N.sh",
  "60081f7edc50259d5e3d17bc9529cf7fe0b91102771a1d68496ae07912ac22db"
 ],
 "C5974": [
  "cl_mainline_coord_resume_20261226/takeover/mtr_join3_29m/29n/records/extra01.txt",
  "f742d0fb1e00070327723ab042ab561017fe2f9c3f09c1c582fe6e14d1315771"
 ],
 "C5975": [
  "cl_mainline_coord_resume_20261226/takeover/mtr_join3_29m/29n/records/extra01_status.txt",
  "f403b225e45f73de217cd76c018020ad500fe34865c7ebc9fe6b04fb50919a53"
 ],
 "C5985": [
  "cl_mainline_coord_resume_20261226/takeover/P06_EXTRA_29N_ORDER_r3.md",
  "539d5f954e8040e9edf8de2e38ad9704754bc423185b68f2497a74382d25f9a9"
 ],
 "C5986": [
  "cl_mainline_coord_resume_20261226/takeover/CLAIMS_P06_EXTRA_29N_ORDER_r3.txt",
  "5c810071668ab54d3d35c98c1867cdb6981c54ec52ad749da70865aa00afe46d"
 ],
 "C6021": [
  "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/P07_VERSION_29N.sh",
  "725b1c646f38800bbfe41d199abdfd16242dada4f46d911b0b5574c2fea43800"
 ],
 "C6022": [
  "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/accept_n07.py",
  "eb5a80433d5a1bf74959cf66d5812806b12597c32061a4549f179d1616df8a73"
 ],
 "C6023": [
  "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/records/accept_n07.txt",
  "5ff32752c7f77480f1db3351187a5feafcc1f59ffd9528c9424ac6ce79555398"
 ],
 "C6024": [
  "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/records/diag_edges07.txt",
  "fe0c2acf0d31cf4c0e3344cb72d20b4bce0872d1bc919d8048198b2886a76c26"
 ],
 "C6025": [
  "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/records/exit07_versions.txt",
  "7b2bf335190218604e0d76bb46f00a347b831b6360e1130b841447b57469f3bd"
 ],
 "C6026": [
  "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/PLAN_SOFTWARE_29N.md",
  "ecd4708c8f21624f30028a49b5130d18e51b9d2dea8481acc2ea9d251c2b21da"
 ],
 "C6027": [
  "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/CLAIMS_PLAN_SOFTWARE_29N.txt",
  "823b4abf0d1662a60aca1eb6e6e07f887763e2b51dac7534c7d375fc30cbc0d5"
 ],
 "C6028": [
  "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/records/origins_n.txt",
  "8bcb45dca852f4cc8b694b386caddbc88b16280d1cf06dcd691dbfe5c55c8f19"
 ],
 "C6031": [
  "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/pre_extra_n.py",
  "8e3e5ee61ce9f619a6c4eaf8aa740a67e188e97122d5627dfa7bbd894ec77e5a"
 ],
 "C6032": [
  "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/records/pre_extra_n.txt",
  "abe777aa1a7106510afaa242292a7002bb1a912f687aa5b67f6f89d5dd1f3ec5"
 ],
 "C6033": [
  "cl_mainline_coord_resume_20261226/takeover/records/review_extra_and_07.txt",
  "5ff5c1162906cc01f0de4e64bad69175d02ba8e222c31feb735b45d23e0841fd"
 ],
 "C6035": [
  "cl_mainline_coord_resume_20261226/takeover/records/first_delta_actions.txt",
  "25afc21559a74ae3f554563dc88caa4fe494a098c01530bb992998cf64b93187"
 ],
 "C6037": [
  "cl_mainline_coord_resume_20261226/takeover/CLAIMS_P06_DELTA_ACTIONS_29N_r2.txt",
  "8281db82a3167d2edce5e733a7d467eebb6a9cbc1d59cd9b7570f802cb0c7fca"
 ],
 "C6038": [
  "cl_mainline_coord_resume_20261226/takeover/records/P07_VERSION_29N_r2.sh",
  "ea3140f9b3e73d4304080d054a02bb6b3e36774cd3cc40e70415f05e1a3bafa5"
 ],
 "C7877": [
  "cl_mainline_coord_resume_20261226/takeover/P06_DELTA_ACTIONS_29N_r3.md",
  "5cc339bff63849380bac0f21a34e133dadb02115fb4f61933949ad4c2e0ae661"
 ],
 "C7878": [
  "cl_mainline_coord_resume_20261226/takeover/CLAIMS_P06_DELTA_ACTIONS_29N_r3.txt",
  "f9d8a393b8e22961eedc188de99f5e68f794cbd6bf6d725fa0deb9bd38101d8f"
 ],
 "C7879": [
  "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/delta_zero_n.py",
  "e307a6f4d7ebc726c0854e2ac7c55d6d53cdc154236edd7e4b78b6f11bc64ed2"
 ],
 "C7880": [
  "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/records/delta_zero_n.txt",
  "2d3aea4ac6d07cde6c5a56c7544b7b31e7679bd75cfcc12d10477871a4f01da4"
 ],
 "C7881": [
  "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/DELTA_REASON_N.txt",
  "305012f4a1740e3302691ea39bdb5af53093a876e29863db2bcd82f18db11245"
 ],
 "C7882": [
  "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/pre_scope_r2.py",
  "9b74433fecf9173519369c7059abea28e6eda711eff6db8d4d4ea3498e0351f1"
 ],
 "C7873": [
  "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/diag_scope_extra.py",
  "5df2e2f145819d08e1c99032f08eec302ddecb8cf8c498c6effa355835d85f2d"
 ],
 "C7874": [
  "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/records/diag_scope_extra.txt",
  "3a11bead152fb287ae5756da06285c47e765834b9d8d6ac68c82706504fd098e"
 ],
 "C7868": [
  "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/records/extra_pre_exit.txt",
  "2e965b9c81ffbcae455d1e57d42eb9ff8c136f080070f9b39bdf2ad869a9cf40"
 ],
 "C7601": [
  "cl_mainline_coord_resume_20261226/takeover/CLAIMS_DISPATCH_PRIMARY_29N.txt",
  "e09818b63f423a9aae2fd28e11c3f34ccc4c061bba4de6fefebdd4fe20139e64"
 ],
 "C7631": [
  "cl_mainline_coord_resume_20261226/takeover/CLAIMS_CAPACITY_ORDER_29N.txt",
  "980ff96afbdf9a9a744d16d88f6a341f37219a4a902d8654431830167cd29df7"
 ]
}
def sha(b):return hashlib.sha256(b).hexdigest()
with (W/'records/delta_basis_n.txt').open('x',encoding='utf-8') as out:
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
    import difflib
    me()
    doc=pair('C7877','C7878')
    for k,c in [('C5985','C5986'),('C6026','C6027'),('C5806','C7601'),('C5840','C7631')]:pair(k,c)
    refs={l.split(' | ')[0]:l.split(' | ')[1:] for l in doc if re.match(r'C\d+ \| sha \|',l)}
    r=lines('C7878')
    eq('all claims',list(refs),list(pins)[:33])
    for k in pins:
        if k in refs:
            eq(k+' release',refs[k],['sha','T5\\'+pins[k][0].replace('/','\\'),pins[k][1]])
            eq(k+' independent',sum(x.startswith(k+' sha ') and x.endswith('expected '+pins[k][1]+' | observed '+pins[k][1]+' | MATCH') for x in r),1)
        if k not in ('C4201','C4756'):raw(k)
        else:log(k,'supersession only. No other task logs read')
    eq('authority',(doc[2], '先办额外盘' in doc[3], 'appointment 不改' in doc[4], pins['C6038'][1] in doc[5]),('Action: read-only',True,True,True))
    a=raw('C6031')
    b=raw('C7882')
    x="'118 原岗','统筹明确交口才发一次'".encode()
    y="'原 118 岗','统筹明确交口才发一次'".encode()
    eq('original refusal',lines('C6032')[-1],'scope observed False expected True')
    eq('one phrase on scope line', (a.count(x), x in a.splitlines()[183]),(1,True))
    eq('exact correction',b==a.replace(x,y).replace(b'records/pre_extra_n.txt',b'records/pre_scope_r2.txt'),True)
    with (W/'records/scope_n.diff').open('x',encoding='utf-8',newline='\n') as diff:
        diff.writelines(difflib.unified_diff(a.decode().splitlines(True),b.decode().splitlines(True),'pre_extra_n.py','pre_scope_r2.py'))
    me()
    log('RESULT: PASS')

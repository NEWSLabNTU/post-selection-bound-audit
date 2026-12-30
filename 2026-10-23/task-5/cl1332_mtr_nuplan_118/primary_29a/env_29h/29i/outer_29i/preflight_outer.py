"""P06 29I. Assigned sources only, no operational invocation."""
from pathlib import Path
import sys, hashlib, json, re
W=Path(__file__).resolve().parent
T=W.parents[4]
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
 "C4038": [
  "cl_mainline_coord_resume_20261226/takeover/records/owner_primary29h.json",
  "e3fe5bdd6b7acfcc5bb8a567a8ebd15bbb4f2e249324daa20b4403d64375e4d2"
 ],
 "C4063": [
  "cl_mainline_coord_resume_20261226/takeover/P06_REFERENCE_29H.json",
  "a4b4367f82530c0f6ff421caff600a95711eb88edabf0b9b200f9344614d70b0"
 ],
 "C4200": [
  "cl_mainline_coord_resume_20261226/takeover/records/owner_resume_29i.json",
  "1c4b42cccadab2712de105a5409ee88cdf4b39cef7305fd37670d5a1b1574e02"
 ],
 "C4460": [
  "cl1332_mtr_nuplan_118/primary_29a/env_29h/29i/HANDOFF_P06_COMPONENTS_29I.md",
  "a0027dae60e89beec915b34fc56154e6f505df6ce7c181379ecf8a2c5611a135"
 ],
 "C4477": [
  "cl_mainline_coord_resume_20261226/takeover/records/accept_late29i.txt",
  "d1277ec3dce6d22c8eb39777b4c8197d5dd552bcce6fa575cc88448ab8df5b21"
 ],
 "C4494": [
  "cl1332_mtr_nuplan_118/exec/dev0607_gate26_pc01/desk.py",
  "8f7bce5743064e9bef0837788967ecf44a54e1e5aad9dc599afb0079e9600baf"
 ],
 "C4607": [
  "cl1332_mtr_nuplan_118/primary_29a/collect_29f/runtime06.py",
  "82a2600cdd9e562fb755a11b36c5f234e5835507311df95969ea694b270d5996"
 ],
 "C4201": [
  "cl131_post_seed2_tools/phase_b/ssh_log/12765_10.4.42.241/meta.json",
  "cbebeea7bdfc069fbb0e933c7e287ae674ad63282a6d0ef9ee059bf00c38c474"
 ],
 "C3895": [
  "cl131_post_seed2_tools/phase_b/ssh_log.py",
  "a921bbcccfaa8e6647291d72f8651666ff7786c9a075389d73f832d0a3abe3a2"
 ],
 "C4496": [
  "cl_mainline_coord_resume_20261226/takeover/NEXT_RUNTIME_PRIMARY_29I.md",
  "d8b20984fcd6ff5f6c5e1351d893b7e7d03a41460291acb314881ff354557a96"
 ],
 "C4506": [
  "cl1332_mtr_nuplan_118/primary_29a/env_29h/29i/HANDOFF_P06_CREATE_AND_MEASURE_29I.md",
  "3952af60ff4d459272e76be146b5fa3da48e2f0bc7fa417705528266be576409"
 ],
 "C4516": [
  "cl1332_mtr_nuplan_118/primary_29a/env_29h/29i/outer_29i/P06_OUTER_29I.sh",
  "ecac1d6bb6e00bc26b57cc259d5232e9f2d541f8fdccb12f31eeb6085da8539a"
 ],
 "C4517": [
  "cl1332_mtr_nuplan_118/primary_29a/env_29h/29i/outer_29i/receive_outer.py",
  "8b0f3879a437c52111953e6dc3da3ea955f5ddf8b38f65aaa5dbaa51ab00ab1f"
 ],
 "C4520": [
  "cl_mainline_coord_resume_20261226/takeover/static_outer_29i.py",
  "4ba347dcf788a625c8e3dd6ee5fba052990888ef1b9c2c639c877d644e687786"
 ],
 "C4521": [
  "cl_mainline_coord_resume_20261226/takeover/records/static_outer_29i.txt",
  "563d65a3cf3f8c2a1ef76aebd4a1dbf4525e76f6c99521d26c7d1cad6767a4f1"
 ],
 "C4523": [
  "cl1332_mtr_nuplan_118/primary_29a/env_29h/29i/outer_29i/accept_outer.py",
  "48044d394e3a10b553402fa93fa5fb000c7bc2cca3834edd9c4320450e34c6e3"
 ],
 "C5800": [
  "cl_mainline_coord_resume_20261226/takeover/P06_OUTER_ORDER_29I.md",
  "7cfded00510ae8edce235ebfdca58972e82fa3cae1bf9c4d71e17db6d642cf09"
 ],
 "C5801": [
  "cl_mainline_coord_resume_20261226/takeover/CLAIMS_P06_OUTER_ORDER_29I.txt",
  "c61324a8b501e206a2e79d3b437499f824d564178c318f9227e82d3126cf985e"
 ],
 "C5701": [
  "cl_mainline_coord_resume_20261226/takeover/CLAIMS_NEXT_RUNTIME_PRIMARY_29I.txt",
  "b6892363d3d72a8c12b93ac5d68296b3fcce51341115511f897504a50ec3f72b"
 ],
 "C5704": [
  "cl1332_mtr_nuplan_118/primary_29a/env_29h/29i/outer_29i/records/step0_outer.txt",
  "77710b277f298f9cb93453ddb348fd94e3f51b6ef1f17382896ace9e373c95be"
 ],
 "C5708": [
  "cl1332_mtr_nuplan_118/primary_29a/env_29h/29i/outer_29i/PLAN_OUTER_29I.md",
  "6e2cdf42c492f03f587e8a5e75d7a12661e59717719475badcbb85558d05106a"
 ],
 "C5709": [
  "cl1332_mtr_nuplan_118/primary_29a/env_29h/29i/outer_29i/CLAIMS_PLAN_OUTER_29I.txt",
  "fb08acd2048fac61050631dcacba10e1ee94a1faaf78a23fa36b253c315250de"
 ],
 "C5710": [
  "cl1332_mtr_nuplan_118/primary_29a/env_29h/29i/outer_29i/records/accept_outer.txt",
  "465ad2a8db2e148c5e726d87884945a74c4cd20e3d9b500c1a547b47b086cd20"
 ],
 "C5804": [
  "cl1332_mtr_nuplan_118/primary_29a/env_29h/29i/outer_29i/step0_order_outer.py",
  "ae5e48b97dd663417e28eac74c0932e1f0de039c4c44c8cdc1b2574afd93ca67"
 ],
 "C5805": [
  "cl1332_mtr_nuplan_118/primary_29a/env_29h/29i/outer_29i/records/step0_order_outer.txt",
  "aef694003e63c3a656203f99894b6b46e136bd68328a52d3d7d212d8b4da7e9c"
 ],
 "C5715": [
  "cl1332_mtr_nuplan_118/primary_29a/env_29h/29i/CLAIMS_HANDOFF_P06_CREATE_AND_MEASURE_29I.txt",
  "8054b4b38d38e1b1002bf96e71ff0da29b88fe22b073d325d2d7d3adb31eca8f"
 ]
}
def sha(b):return hashlib.sha256(b).hexdigest()
with (W/'records/preflight_outer.txt').open('x',encoding='utf-8') as out:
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
    order=pair('C5800','C5801')
    me()
    import ast, os, datetime
    eq('prior order check',lines('C5805')[-1],'RESULT: PASS')
    raw('C5804')
    keys=["C13","C27","C1800","C4038","C4063","C4200","C4460","C4477","C4494","C4607","C4201","C3895","C4496","C4506","C4516","C4517","C4520","C4521","C4523"]
    rows=[l.split(' | ') for l in order if re.match('^C[0-9]+ [|] ',l)]
    eq('order scope',sorted(r[0] for r in rows),sorted(keys))
    for k,t,path,h in rows:
        eq('binding '+k,(t,path,h),('sha','T5\\'+pins[k][0].replace('/','\\'),pins[k][1]))
        raw(k)
    pair('C4496','C5701')
    pair('C4506','C5715')
    pair('C5708','C5709')
    eq('preparation',lines('C5704')[-1],'RESULT: PASS')
    eq('independent static',lines('C4521')[-1],'ACCEPTED_CHECK 16')
    accept=lines('C5710')
    eq('local full',accept[-1],'RESULT: PASS')
    eq('layouts',sum(' state observed ' in l for l in accept),22)
    eq('positives',sum(' same path size SHA and reads observed True expected True' in l for l in accept),3)
    eq('negative channel and frame',tuple(sum(l.startswith(k+' ') for l in accept) for k in ['R5','R6']),(7,8))
    for label,target,count in [('self','C4523',2),('C5705','C4516',2),('C5706','C4517',2),('C5708','C5708',1),('C5709','C5709',1)]:
        h=pins[target][1]
        eq('test trace '+target,sum(l.startswith(label+' ') and l.endswith('observed '+h+' expected '+h) for l in accept),count)
    eq('issuer constraints',all(s in order[3] for s in ('10.4.42.241','--script C4516 --timeout 90','2026-12-29 11:15','无在途无重复')),True)
    wrapper=raw('C3895').decode('utf-8-sig')
    eq('account and guard',all(s in wrapper for s in ("'thsxw@' + a.host","'BatchMode=yes'","'StrictHostKeyChecking=yes'","'10.4.42.241'")),True)
    req=raw('C4516').decode('ascii')
    head,body=req.split(" -c '\n",1)
    tree=ast.parse(body[:-2])
    roots=ast.literal_eval(tree.body[1].value)
    names=ast.literal_eval(tree.body[2].value)
    eq('roles',names,('cl149_gate','cl131','cl131.common','cl131.scoring'))
    expected=[l.split(' | ')[2] for l in order if l.startswith('READ | 241 | ')]
    eq('all read roots and files',[head.splitlines()[2].split()[1]]+[base+'/'+name.replace('.','/')+tail for base in roots for name in names for tail in ('.py','/__init__.py')],expected)
    eq('read only, no remote writes',([l for l in order if l.startswith('WRITE | 241 | ')],order[2]),([], 'Action: read-only'))
    eq('run', [l.split(' | ')[2][3:].replace('\\','/') for l in order if l.startswith('RUN | ')],[pins['C4516'][0],pins['C3895'][0]])
    eq('T5',Path.cwd(),T)
    home=(T/pins['C3895'][0]).parent/'ssh_log'
    eq('original log permissions',home.is_dir() and os.access(home,os.R_OK|os.W_OK),True)
    names=[p.name for p in home.iterdir() if p.is_dir()]
    eq('prior authorized handback','12774_10.4.42.241' in names,True)
    eq('later 241 entries',[p for p in names if p.endswith('_10.4.42.241') and p.split('_')[0].isdigit() and int(p.split('_')[0])>12774],[])
    next_no=len(names)+1
    eq('next name unused',('%04d_10.4.42.241'%next_no) not in names,True)
    log('number from names only, next',next_no)
    eq('prior capture',any((W/'records'/f).exists() for f in ('return_outer.txt','check_outer.txt')),False)
    raw('C4517')
    raw('C3895')
    raw('C4516')
    now=datetime.datetime.now(datetime.timezone(datetime.timedelta(hours=8)))
    log('PC Taipei',now.isoformat())
    eq('inside after receipt with timeout margin',datetime.datetime.fromisoformat('2026-12-29T10:37:35+08:00')<=now and now+datetime.timedelta(seconds=90)<datetime.datetime.fromisoformat('2026-12-29T11:15:00+08:00'),True)
    log('command',r'python -B cl131_post_seed2_tools\phase_b\ssh_log.py 10.4.42.241 --script cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\outer_29i\P06_OUTER_29I.sh --timeout 90')
    me()
    log('RESULT: PASS')
print('PC only. P06 outer prerequisites, no send.')

"""P06 29I. Assigned sources only, no operational invocation."""
from pathlib import Path
import sys, hashlib, json, re
W=Path(__file__).resolve().parent
T=W.parents[3]
pins={
 "C5300": [
  "cl_mainline_coord_resume_20261226/takeover/P06_COMPONENTS_29I.md",
  "2843b1fec75ac4f9fd5ba79e4e383238a0815e99ba1619e83021ede6a7d4f7ca"
 ],
 "C5301": [
  "cl_mainline_coord_resume_20261226/takeover/CLAIMS_P06_COMPONENTS_29I.txt",
  "d22ccbb25c14561432f8e6392438903e0f79f41a4f4c94a8350fed4588ab8faa"
 ],
 "C5302": [
  "cl_mainline_coord_resume_20261226/takeover/records/software_primary29i.txt",
  "0ff93c0bba3eb695c5c58c69bb44de3df0cbbc3dc45db9f7ccec00ae11762b64"
 ],
 "C5060": [
  "cl1332_mtr_nuplan_118/primary_29a/env_29h/29i/P06_PATHS_MANIFEST_29I.sh",
  "b790c56e955aca7afc95308aca75f460d1d540c82a6e5935570cd06512cb2d50"
 ],
 "C1800": [
  "cl635_skills_release_active/DISPATCH_CHECK_DISCIPLINE_v4.md",
  "32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd"
 ],
 "C4802": [
  "cl_mainline_coord_resume_20261226/takeover/records/owner_primary29h.json",
  "e3fe5bdd6b7acfcc5bb8a567a8ebd15bbb4f2e249324daa20b4403d64375e4d2"
 ],
 "C5002": [
  "cl_mainline_coord_resume_20261226/takeover/records/owner_resume_29i.json",
  "1c4b42cccadab2712de105a5409ee88cdf4b39cef7305fd37670d5a1b1574e02"
 ],
 "C5000": [
  "cl_mainline_coord_resume_20261226/takeover/RESUME_PRIMARY_29I_r2.md",
  "28d154b6a7a86cbee459adc097e85544790422bf3e38aed36c1df5100f9e5180"
 ],
 "C5001": [
  "cl_mainline_coord_resume_20261226/takeover/CLAIMS_RESUME_PRIMARY_29I_r2.txt",
  "97bbd1b5dcec7d0675c3dcb70203f94b2c77f777609f766851ae3b21f98ca460"
 ],
 "C27": [
  "cl_mainline_operations_20261222/REVIEW_RELEASE_07.tsv",
  "36fc431684cd438b7fb9f5c3fb77fdb5952229055c80b4f627df288c56577c6b"
 ],
 "C5061": [
  "cl1332_mtr_nuplan_118/primary_29a/env_29h/29i/verify_paths_i.py",
  "2d9de9e32ce9d3dd5c775a0a460408c0eb418c3043c71d5ef953b84d8629ec68"
 ],
 "C5062": [
  "cl1332_mtr_nuplan_118/primary_29a/env_29h/29i/PLAN_PATHS_29I.md",
  "02ec02b3d97527a605a1e329dfc5683e3815a9584517a63f9c1990458b8662cf"
 ],
 "C5063": [
  "cl1332_mtr_nuplan_118/primary_29a/env_29h/29i/CLAIMS_PLAN_PATHS_29I.txt",
  "64ac286420ea5b27ac2505b2b25b463babb1d8b47bae4d375434a792127cf57c"
 ],
 "C5064": [
  "cl1332_mtr_nuplan_118/primary_29a/env_29h/29i/records/verify_paths_i.txt",
  "e467ca5d048fecedb2b684b641696d043b05df591e5b97a76c78da32d84e8cfd"
 ],
 "C3895": [
  "cl131_post_seed2_tools/phase_b/ssh_log.py",
  "a921bbcccfaa8e6647291d72f8651666ff7786c9a075389d73f832d0a3abe3a2"
 ],
 "C5306": [
  "cl131_post_seed2_tools/phase_b/ssh_log/12771_10.4.42.241/request.txt",
  "b8ef96ab72f12d989df4f5f5ceb8fb04dd43e4baa641a22fc644a0775b567d8b"
 ],
 "C5307": [
  "cl131_post_seed2_tools/phase_b/ssh_log/12771_10.4.42.241/stdout.txt",
  "c8ad8bb3d3693ca796242f871c3e5095a48b0e8f6ef4e6dd1ef75c2e94ce7dae"
 ],
 "C5308": [
  "cl131_post_seed2_tools/phase_b/ssh_log/12771_10.4.42.241/stderr.txt",
  "e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855"
 ],
 "C5309": [
  "cl131_post_seed2_tools/phase_b/ssh_log/12771_10.4.42.241/meta.json",
  "206e781d753c1dd6d5d5fb1b60650e487cce88e1fd84bf8581e4e291b56badf5"
 ],
 "C5320": [
  "cl1332_mtr_nuplan_118/exec/scoring_prelaunch/r3/bundle_s06/candidate_01/access_io.py",
  "bfd80d4318b20d7963af8cea7f77dbc6747eccb0b92d6c28d9acaef7a9039ecb"
 ],
 "C5321": [
  "cl1332_mtr_nuplan_118/exec/scoring_prelaunch/r3/bundle_s06/candidate_01/scoring_entries.py",
  "c9097faceb75cfebbaafc4cf5f75bb026c6459cebf3738ad62ed26d899e5dcc3"
 ],
 "C5322": [
  "cl1332_mtr_nuplan_118/exec/scoring_prelaunch/r3/bundle_s06/candidate_01/registered_scores.py",
  "74459d6e5716784bdb3c448908eecfb132f72e04295888a5fe9cebfccee887f9"
 ],
 "C5323": [
  "cl1332_mtr_nuplan_118/exec/scoring_prelaunch/r3/bundle_s06/candidate_01/preconditions.py",
  "f16d687fd0378a01af7ecd1a05c3771ae61d24a577c00804f694209c058f0d60"
 ],
 "C5324": [
  "cl1332_mtr_nuplan_118/exec/scoring_prelaunch/r3/bundle_s06/candidate_01/packing_gate.py",
  "9119af799c85100e1df7f6c95dbbefdf98fdfa5f6047986f6a6c51cceda10b45"
 ],
 "C5325": [
  "cl1332_mtr_nuplan_118/exec/scoring_prelaunch/r3/bundle_s06/candidate_01/wfledger/scoring.py",
  "0b5cd29df584a2491e69c55aa114da418c5a4c683398e1fcacc778013f9fd07e"
 ],
 "C5326": [
  "cl1332_mtr_nuplan_118/exec/scoring_prelaunch/r3/bundle_s06/candidate_01/f3_inputs.py",
  "8a0ba0883c1305e366ebd538aad13d4f4ad2d00f4c50c0ef9e27ce6958d60064"
 ],
 "C5327": [
  "cl1332_mtr_nuplan_118/exec/scoring_prelaunch/r3/bundle_s06/candidate_01/wfledger/storage.py",
  "3cc9ddaa5fa62276485ecfc46a34a9a0ccd09a6d286f7eeaa362cfa7a91e2c65"
 ],
 "C4063": [
  "cl_mainline_coord_resume_20261226/takeover/P06_REFERENCE_29H.json",
  "a4b4367f82530c0f6ff421caff600a95711eb88edabf0b9b200f9344614d70b0"
 ],
 "C4293": [
  "cl_mainline_coord_resume_20261226/takeover/dep29i/dep.py",
  "c42a3d7cf24db5ce412a0f36354fd1fedb05fc5740ebe28701a4182050528fe8"
 ],
 "C4294": [
  "cl_mainline_coord_resume_20261226/takeover/dep29i/records/dep.txt",
  "4ecf1ce002c233b7230a677d0af90e6931d23abbfbd2345dd2e534fea49f52b7"
 ],
 "C4350": [
  "cl_mainline_coord_resume_20261226/takeover/software_primary29i.py",
  "2d32649e69dfc60024d8ce96f0ee7e08f6a3b16db1e76b9cf358f66f9e5eb196"
 ],
 "C4607": [
  "cl1332_mtr_nuplan_118/primary_29a/collect_29f/runtime06.py",
  "82a2600cdd9e562fb755a11b36c5f234e5835507311df95969ea694b270d5996"
 ],
 "C3201": [
  "cl1332_mtr_nuplan_118/exec/dev0607_gate26_pc01/start_evidence_pc01/witness.py",
  "74c618a2f4574f06c4e76f00a49cdc5bc0571b394755770af8e2b9fe82657158"
 ],
 "C4406": [
  "cl1332_mtr_nuplan_118/primary_29a/admin_29d/ADMIN06_29D.in.json",
  "0c41ca60f6986ca5ac20a2c48c64eb17913abc895096ce0a41030d09849f47a6"
 ],
 "C3323": [
  "cl1332_mtr_nuplan_118/exec/dev0607_gate26_pc01/prestart_admin_1228/PREFLIGHT_241.in.json",
  "8caeaeed36831bfca10cfcb073987a2ce312ee9822b07e9fe5d79f1090252f0f"
 ],
 "C4807": [
  "cl1332_mtr_nuplan_118/primary_29a/env_29h/P06_ENV_29H.in.json",
  "0f3327aceb50aac03938b5b317dfecabb396f563c34b39c0a0e66a1fbbacc0fd"
 ],
 "C5041": [
  "cl1332_mtr_nuplan_118/exec/dev0607_gate26_pc01/prepare.py",
  "45493ced8082582b3743a1a20ff813e9565f907bfbe7deee9de9776613788423"
 ],
 "C5042": [
  "cl1332_mtr_nuplan_118/exec/dev0607_gate26_pc01/desk.py",
  "8f7bce5743064e9bef0837788967ecf44a54e1e5aad9dc599afb0079e9600baf"
 ],
 "C5043": [
  "cl1332_mtr_nuplan_118/exec/dev0607_gate26_pc01/HANDOFF_DEV0607_PC26.md",
  "223eb743d0e434d18acd933267b586649fd730c98e0add765c04beeefc9b6365"
 ],
 "C5045": [
  "cl1332_mtr_nuplan_118/exec/WALK_MTR_NUPLAN_DEV_SCORING_0607_20261225_r2.md",
  "bdfd614325522acca5300bdc8be1ea93abcac7d07d0c540bebce20d20dbf740e"
 ],
 "C5046": [
  "cl1332_mtr_nuplan_118/exec/dev0607_gate26_pc01/prestart_admin_1228/admin_link.py",
  "0732e2979b63a59401441b77d971ed1c6f2417dd5493e6fb6579787f5f6ef649"
 ],
 "C5059": [
  "cl1332_mtr_nuplan_118/primary_29a/env_29h/29i/records/receive_i.txt",
  "df34fe1bc41ffd070a7d449d2efd4f8c18e5254b7d4c339948cc70563893d518"
 ],
 "C5303": [
  "cl1332_mtr_nuplan_118/primary_29a/env_29h/29i/step0_c.py",
  "59efa08d866812f138e2111326a4b8e9bb402549c1a6d41852234e6c7c23ec46"
 ],
 "C5304": [
  "cl1332_mtr_nuplan_118/primary_29a/env_29h/29i/records/step0_c.txt",
  "ff5a21fca2f107ee9d4ecc9bd6493f2ddb22224d032cd3a211a710d377a5f658"
 ],
 "C5305": [
  "cl1332_mtr_nuplan_118/primary_29a/env_29h/29i/records/return_paths_i.txt",
  "e19bdd9d33d538b2f80d007dcecc3a2c337e1a8afcfeafcc6b038832399d76ec"
 ],
 "C5310": [
  "cl1332_mtr_nuplan_118/primary_29a/env_29h/29i/HANDOFF_P06_29I.md",
  "9ed1b802e8908984c839be4fedad75623c53d69356e0fede90880f1659bae080"
 ],
 "C5311": [
  "cl1332_mtr_nuplan_118/primary_29a/env_29h/29i/CLAIMS_HANDOFF_P06_29I.txt",
  "b3b065f00691050331bc0266c03cea59f003c678e22b2194fe5bd18d1059e7a1"
 ]
}
def sha(b):return hashlib.sha256(b).hexdigest()
with (W/'records/receive_c.txt').open('x',encoding='utf-8') as out:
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
    import ast,datetime
    me()
    order=pair('C5300','C5301')
    pair('C5310','C5311')
    eq('precheck',lines('C5304')[-1],'RESULT: PASS')
    eq('tested',lines('C5064')[-1],'RESULT: PASS')
    record=lines('C5305')
    console=json.loads(record[2])
    eq('wrapper exit',(type(console['exit_code']) is int,console['exit_code']),(True,0))
    eq('command evidence',[s for s in lines('C5304') if s.startswith('command ')],['command '+record[1]])
    m=json.loads(raw('C5309'))
    eq('number, host, true exit',(m['n'],m['host'],type(m['rc']) is int,m['rc']),(12771,'10.4.42.241',True,0))
    eq('footer',console['output'],'[ssh_log] #12771 host=10.4.42.241 rc=0')
    parse=datetime.datetime.fromisoformat
    eq('window',parse('2026-12-29T10:07:00+08:00')<=parse(m['start'])<=parse(m['end'])<parse('2026-12-29T10:45:00+08:00'),True)
    log('observed seconds',m['start'],m['end'])
    request=raw('C5060')
    eq('wire',m['request_sha256'],sha(request))
    eq('PC text log exactly CRLF',raw('C5306')==request.replace(b'\n',b'\r\n'),True)
    so,se=raw('C5307'),raw('C5308')
    eq('stdout verification',sha(so),m['stdout_sha256'])
    eq('stderr verification',sha(se),m['stderr_sha256'])
    eq('stderr bytes',len(se),0)
    frame=json.loads(so)
    eq('canonical response',so==(json.dumps(frame,sort_keys=True,separators=(',',':'),allow_nan=False)+'\n').encode(),True)
    eq('envelope',sorted(frame),['kind','origin','results'])
    eq('source',(frame['kind'],frame['origin']),('paths_manifest','P06_29I_241_PATHS_MANIFEST_118'))
    results=frame['results']
    eq('separate branches',sorted(results),['control','evo','home','software'])
    cfg=json.loads(raw('C4807'))['branches']
    routes=dict(cfg['disks']['parents'],control=cfg['disks']['control'])
    eq('read scope',list(routes.values()),[s.split(' | ')[-1] for s in order[12:15]])
    for k,path in routes.items():
        row=results[k]
        eq(k+' shape',sorted(row),['anchor','depth','state','wx'])
        eq(k+' permitted shape',row['state'] in ('PRESENT','MISSING') and type(row['wx']) is bool and
             type(row['depth']) is int and len(row['anchor'])==2 and all(type(v) is int and v>0 for v in row['anchor']),True)
        pieces=path.strip('/').split('/')
        nd=row['depth']
        eq(k+' count legal',2<=nd<=len(pieces) and (row['state']=='PRESENT')==(nd==len(pieces)),True)
        log('measured',k,row['state'],'depth',nd,'wx',row['wx'],'anchor_ref C5307','remaining_suffix','/'.join(pieces[nd:]))
    sw=results['software']
    slots=[x for x in order if x.startswith('READ | 241 | ')][4:]
    eq('listed software count',len(slots),25)
    eq('all listed proof',sw,dict(at=None,matched=len(slots),state='ALL_LISTED_MATCH'))
    ref=json.loads(raw('C4063'))
    eq('reference edition',ref['state'],'PC_REFERENCE_ONLY_NOT_ISSUED')
    eq('ordinary member origin',ref['bundle'],cfg['runtime_observed']['bundle'])
    def literal(buf,key):
        return next(ast.literal_eval(a.value) for a in ast.parse(buf).body if isinstance(a,ast.Assign)
                    and getattr(a.targets[0],'id',None)==key)
    shell=ast.parse(request.decode('ascii').split(" -c '\n",1)[1][:-2])
    hashes=dict(next(ast.literal_eval(a.value) for a in shell.body if isinstance(a,ast.Assign)
                     and getattr(a.targets[0],'id',None)=='expected'))
    fixed=raw('C4607')
    inner,outer=literal(fixed,'INNER'),literal(fixed,'OUTER')
    eq('inner names',sorted(ref['inner']),sorted(inner))
    for name in inner:
        rec=ref['inner'][name]
        rel='wfledger/__init__.py' if name=='wfledger' else name.replace('.','/')+'.py'
        eq('independent named inner '+name,rec==dict(path=ref['bundle']+'/'+rel,real=ref['bundle']+'/'+rel,sha256=hashes[rel]),True)
    eq('outer and libraries',ref['unresolved_external'],[*outer,'numpy','h5py'])
    log('pending entries in PC reference',ref['pending'])
    app=raw('C5046').decode('utf-8-sig')
    eq('independent origin and same environment guards',all(s in app for s in ("source['origin'] != actual['origin']","pin(source) == reviewed['env_pin']","actual['runtime'] == env")),True)
    for k in ('C5320','C5321','C5322','C5323','C5324','C5325','C5326','C5327'):
        rel=pins[k][0].split('candidate_01/')[1]
        b=raw(k)
        eq('local ordinary source matches original '+k,sha(b),hashes[rel])
        for node in ast.walk(ast.parse(b)):
            if isinstance(node,ast.ImportFrom) and node.module and node.module.split('.')[0] in outer:
                log('ordinary direct import',k,node.lineno,node.module)
            if isinstance(node,ast.Import):
                for alias in node.names:
                    if alias.name.split('.')[0] in outer:log('ordinary direct import',k,node.lineno,alias.name)
    for k in ('C3201','C4406','C3323','C5041','C5042','C5043','C5045','C4293','C4294','C4350','C5302'):raw(k)
    me()
    log('RESULT: PASS')
print('12771 receipt, authorized locations and named software provenance only')

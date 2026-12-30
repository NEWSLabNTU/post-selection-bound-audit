"""P06 29L administrative receipt #12811. Assigned sources only, no operational invocation."""
from pathlib import Path
import sys, hashlib, json, re
W=Path(__file__).resolve().parent
T=W.parents[5]
pins={
 "C7000": [
  "cl_mainline_coord_resume_20261226/takeover/P06_DEPLOY_READ_29L.md",
  "9d75ff08c944fdbd67174c2c4fe147c0fe34ea68c272fe74674125a59d29b0da"
 ],
 "C7001": [
  "cl_mainline_coord_resume_20261226/takeover/CLAIMS_P06_DEPLOY_READ_29L.txt",
  "bdc61fe7d780c5c95eac0eb85e21508a174f5ed3a8fece8588b0e60ba56fd351"
 ],
 "C7002": [
  "cl1332_mtr_nuplan_118/primary_29a/env_29h/29i/29l/control_list_r2/step0_deploy.py",
  "545c6e0e9d749e89261494e7eed144093a603f39ecafc841b7a912304073e5c8"
 ],
 "C7003": [
  "cl1332_mtr_nuplan_118/primary_29a/env_29h/29i/29l/control_list_r2/records/step0_deploy.txt",
  "88af1ac8e2aa0d543a1a2f79db3d53d9497a332b71836cc34d6c840e12a41c51"
 ],
 "C7004": [
  "cl1332_mtr_nuplan_118/primary_29a/env_29h/29i/29l/control_list_r2/preflight_deploy.py",
  "c0b419b4ee052350cb53cce78963c8ffaa63f691ff4181520c3bdea5fe13844c"
 ],
 "C7005": [
  "cl1332_mtr_nuplan_118/primary_29a/env_29h/29i/29l/control_list_r2/records/preflight_deploy.txt",
  "7c35f3506edd9f2be269d4448481a88b88cb6ad49c07721da3560ba82762e641"
 ],
 "C7006": [
  "cl1332_mtr_nuplan_118/primary_29a/env_29h/29i/29l/control_list_r2/records/return_deploy.txt",
  "e4743d39c08458947316c645ea1f4c294c5e44a7f71c9dbe827846a440dff564"
 ],
 "C3895": [
  "cl131_post_seed2_tools/phase_b/ssh_log.py",
  "a921bbcccfaa8e6647291d72f8651666ff7786c9a075389d73f832d0a3abe3a2"
 ],
 "C4038": [
  "cl_mainline_coord_resume_20261226/takeover/records/owner_primary29h.json",
  "e3fe5bdd6b7acfcc5bb8a567a8ebd15bbb4f2e249324daa20b4403d64375e4d2"
 ],
 "C5397": [
  "cl1332_mtr_nuplan_118/primary_29a/env_29h/29i/29l/read_delta29l.py",
  "f6947a1b0b27db2325f021f545de3f0c20785fa780482757d7c0b6a57c5dde2f"
 ],
 "C5460": [
  "cl1332_mtr_nuplan_118/primary_29a/env_29h/29i/29l/control_list_r2/P06_DEPLOY_DELTA_29L_r2.sh",
  "e0bad52faca36a30b4c92c1b71a5508461badb1e32e58743692fccf646d60b1a"
 ],
 "C5463": [
  "cl1332_mtr_nuplan_118/primary_29a/env_29h/29i/29l/control_list_r2/records/accept_list_r2.txt",
  "6631984118ccd6806d0a9722df60099762a837a280d392aba7ac25a7cf42b8a0"
 ],
 "C5490": [
  "cl1332_mtr_nuplan_118/primary_29a/env_29h/29i/29l/control_list_r2/HANDOFF_P06_ORIGIN_29L.md",
  "73055eb2e89e29980ed50b2853373442908979d7e83ce556366b3d981629c8b1"
 ],
 "C5491": [
  "cl1332_mtr_nuplan_118/primary_29a/env_29h/29i/29l/control_list_r2/CLAIMS_HANDOFF_P06_ORIGIN_29L.txt",
  "e387d72372f1a942dc56aff6b453ef3683d61ceb821959f9b0d08d32372b68d7"
 ],
 "C4063": [
  "cl_mainline_coord_resume_20261226/takeover/P06_REFERENCE_29H.json",
  "a4b4367f82530c0f6ff421caff600a95711eb88edabf0b9b200f9344614d70b0"
 ],
 "C3206": [
  "cl1332_mtr_nuplan_118/exec/dev0607_gate26_pc01/start_evidence_pc01/01_s06_f3.in",
  "1cc3075d45a3fc419bb12a6e58eafbd53d6a9473496401af1ffdb4a9b98960fd"
 ],
 "C4430": [
  "cl1332_mtr_nuplan_118/primary_29a/env_29h/29i/P06_DIRS_29I.sh",
  "fe96a568145f42de62d375cc8821bb076d4662aaf401d63110372b98457e71f7"
 ],
 "C5510": [
  "cl1332_mtr_nuplan_118/primary_29a/env_29h/29i/records/check_make.txt",
  "207d3a86c16f9ec96f96a9c9c5662bb26c5c17662d1d03c4ba0033333f7f85fd"
 ],
 "C5182": [
  "cl1332_mtr_nuplan_118/primary_29a/env_29h/29i/29k/P06_BASE_29K.sh",
  "e39495d184dab9764d5fab7cf427ca0f93f65e50f0bb2b23f9293abfdea5bde7"
 ],
 "C5809": [
  "cl1332_mtr_nuplan_118/primary_29a/env_29h/29i/outer_29i/records/check_outer.txt",
  "b198c8d884d393b9ca129751170b1bef6b62b661e9f26a0e4b32dfd9c495b241"
 ],
 "C4607": [
  "cl1332_mtr_nuplan_118/primary_29a/collect_29f/runtime06.py",
  "82a2600cdd9e562fb755a11b36c5f234e5835507311df95969ea694b270d5996"
 ],
 "C5505": [
  "cl131_post_seed2_tools/phase_b/ssh_log/12773_10.4.42.241/stdout.txt",
  "f6b01f34de73cad9e8a8b2da30578779eab1a6675a738b147c0b9c3b8a576049"
 ],
 "C5507": [
  "cl131_post_seed2_tools/phase_b/ssh_log/12773_10.4.42.241/meta.json",
  "895773b0dc3f9ba2da0fce71f83ce6fbf433b7ab1b8790a24587037129b531da"
 ],
 "C7010": [
  "cl131_post_seed2_tools/phase_b/ssh_log/12811_10.4.42.241/request.txt",
  "615cc2d1977a88ce90a76d96411551cd5152b55099f4931ce10fde80e35abe75"
 ],
 "C7011": [
  "cl131_post_seed2_tools/phase_b/ssh_log/12811_10.4.42.241/stdout.txt",
  "f10d291e60ce872bb518daba2f65eed192a65c0f62fc51a9896f870b53fd52bb"
 ],
 "C7012": [
  "cl131_post_seed2_tools/phase_b/ssh_log/12811_10.4.42.241/stderr.txt",
  "e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855"
 ],
 "C7013": [
  "cl131_post_seed2_tools/phase_b/ssh_log/12811_10.4.42.241/meta.json",
  "e9b7128485b5ae00e2272d2645d73f29c560222ae8fcfd01f83053c98ca7c17e"
 ]
}
def sha(b):return hashlib.sha256(b).hexdigest()
with (W/'records/check_deploy.txt').open('x',encoding='utf-8') as out:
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
    import ast,types,datetime as dt
    me()
    order=pair('C7000','C7001')
    hand=pair('C5490','C5491')
    for k in ('C7002','C7004','C3895','C4038'):raw(k)
    for k in ('C7003','C7005','C5463'):eq('prior '+k,lines(k)[-1],'RESULT: PASS')
    before=lines('C7005')
    command=order[5].split('本次从 T5 执行 ')[1].split(' 。唯一脚本')[0]
    eq('command in preflight',[x for x in before if x.startswith('command ')],['command '+command])
    ret=lines('C7006')
    eq('called',ret[1],command)
    terminal=json.loads(ret[2])
    eq('PC command exit',(type(terminal['exit_code']) is int,terminal['exit_code']),(True,0))
    eq('PC footer',terminal['output'],'[ssh_log] #12811 host=10.4.42.241 rc=0')
    req=raw('C5460')
    audit,so,se,mb=[raw('C'+str(i)) for i in range(7010,7014)]
    m=json.loads(mb)
    eq('exact meta keys',sorted(m),sorted('n host start end rc request_sha256 stdout_sha256 stderr_sha256'.split()))
    eq('real exit',(m['n'],m['host'],type(m['rc']) is int,m['rc']),(12811,'10.4.42.241',True,0))
    a,z=map(dt.datetime.fromisoformat,[m['start'],m['end']])
    lo,hi=map(dt.datetime.fromisoformat,['2026-12-29T12:23:00+08:00','2026-12-29T12:51:00+08:00'])
    log('actual Taipei',m['start'],m['end'],'expected acceptance in',lo.isoformat(),hi.isoformat(),'end exclusive')
    eq('on time',lo<=a<hi and a<=z,True)
    eq('sent bytes',m['request_sha256'],sha(req))
    eq('request transcript exactly CRLF',audit==req.replace(b'\n',b'\r\n'),True)
    eq('stdout transcript',sha(so),m['stdout_sha256'])
    eq('stderr transcript',sha(se),m['stderr_sha256'])
    eq('stderr length',len(se),0)
    for name,buf in [('request',audit),('stdout',so),('stderr',se),('meta',mb)]:
        log('local evidence',name,len(buf),'bytes, lines',len(buf.splitlines()))
    # All independent references pinned and verified before issuance.
    def literal(src,name):
        node,=[n for n in ast.parse(src).body if isinstance(n,ast.Assign) and getattr(n.targets[0],'id',None)==name]
        return ast.literal_eval(node.value)
    old=raw('C5505')
    om=json.loads(raw('C5507'))
    eq('creation provenance',(om['n'],om['host'],om['rc'],om['request_sha256'],om['stdout_sha256']),
       (12773,'10.4.42.241',0,pins['C4430'][1],sha(old)))
    eq('verified receipt 12773',lines('C5510')[-1],'RESULT: PASS')
    saved=json.loads(old)['verified']
    ids=[saved[k] for k in ('control1','control2')] if all(k in saved for k in ('control1','control2')) else None
    if ids is not None:eq('independent ids available before send','old control reference only '+str(ids) in before,True)
    orig=raw('C4430').decode('ascii').split(" -c '\n",1)[1].rsplit("\n'",1)[0]
    _,root,parts,anchor=next(x for x in literal(orig,'plan') if x[0]=='control')
    lock=literal(raw('C5182').decode('utf8').split("<<'P06_BASE_PY'\n",1)[1].rsplit('\nP06_BASE_PY\n',1)[0],'LOCK')
    q=json.loads(raw('C3206'))['spec_template']
    eq('original control',q['control'],'/'+'/'.join(root+parts))
    b=json.loads(raw('C4063'))
    eq('prior source',b['source_template'],pins['C3206'][1])
    old_outer=lines('C5809')
    runtime=raw('C4607')
    inside,outside=literal(runtime,'INNER'),literal(runtime,'OUTER')
    prior={}
    for i,key in enumerate(outside):
        _,name,path,size,version,*rest=old_outer[37+2*i].split()
        eq('order of prior outer observations',name,key)
        prior[key]=[path,int(size),version]
    scope={k:v[0] for k,v in lock['external'].items()}
    reader=types.ModuleType('p06_pinned_reader')
    exec(compile(raw('C5397'),pins['C5397'][0],'exec'),vars(reader))
    result=reader.receive(so,se,m['rc'],expected_host=lock['host'],control_path=q['control'],
                          historical_ids=ids,anchor=anchor,inner=b['inner'],outer_paths=scope,prior_outer=prior)
    eq('receipt type',result['kind'],'STATIC_OBSERVATION_ONLY')
    eq('frame identity',result['stdout_sha256'],sha(so))
    eq('control identity',result['control'],'MATCHED_CREATION' if ids is not None else 'IDENTITY_PENDING')
    eq('inner receipt',result['inner'],'LISTED_MATCH')
    eq('outer receipt',result['outer'],'CONTINUITY_ONLY')
    frame=json.loads(so)
    if ids is not None:eq('control1/control2 vs original 12773',frame['control_ids'],ids)
    for name in inside:
        rel='wfledger/__init__.py' if name=='wfledger' else name.replace('.','/')+'.py'
        item=frame['files'][name]
        eq('inner '+name,[item['path'],item['real'],item['sha256']],[q['bundle']+'/'+rel]*2+[q['members'][rel]])
    for name in outside:
        item=frame['files'][name]
        eq('continuity '+name,[item['path'],item['size'],item['sha256']],prior[name])
    eq('counts',(len(inside),len(outside),len(frame['files'])),(15,4,19))
    log('Static version observation only. No deployment origin, installation origin, real load or approval inferred.')
    for k in ['C3895','C5460','C5397']:raw(k)
    me()
    log('RESULT: PASS')
print('P06 #12811 original receipt only.')

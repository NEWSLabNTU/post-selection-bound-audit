"""Primary 29N item 1. Assigned sources only, no operational invocation."""
from pathlib import Path
import sys, hashlib, json, re
W=Path(__file__).resolve().parent
T=W.parents[2]
pins={
 "C7877": [
  "cl_mainline_coord_resume_20261226/takeover/P06_DELTA_ACTIONS_29N_r3.md",
  "5cc339bff63849380bac0f21a34e133dadb02115fb4f61933949ad4c2e0ae661"
 ],
 "C7878": [
  "cl_mainline_coord_resume_20261226/takeover/CLAIMS_P06_DELTA_ACTIONS_29N_r3.txt",
  "f9d8a393b8e22961eedc188de99f5e68f794cbd6bf6d725fa0deb9bd38101d8f"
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
 "C6038": [
  "cl_mainline_coord_resume_20261226/takeover/records/P07_VERSION_29N_r2.sh",
  "ea3140f9b3e73d4304080d054a02bb6b3e36774cd3cc40e70415f05e1a3bafa5"
 ],
 "C3895": [
  "cl131_post_seed2_tools/phase_b/ssh_log.py",
  "a921bbcccfaa8e6647291d72f8651666ff7786c9a075389d73f832d0a3abe3a2"
 ],
 "C7894": [
  "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/P07_VERSION_29N_r2.sh",
  "ea3140f9b3e73d4304080d054a02bb6b3e36774cd3cc40e70415f05e1a3bafa5"
 ],
 "C7895": [
  "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/accept_member_r2.py",
  "64d5e77456e2f1a85985f5a6907db04a4800206573fbbd6e9ec549e8a349cc20"
 ],
 "C7898": [
  "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/records/accept_member_r2.txt",
  "087480af403712a3b735fcfdde4dd0c51368758266cb9324503a3dad69943342"
 ],
 "C7901": [
  "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/pre_member_n.py",
  "8c7911b5853cab2374344fb87b72c4e2cde605633e6ef6ab7a1fa8d343412ca4"
 ],
 "C7902": [
  "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/records/pre_member_n.txt",
  "20e9fda0972c5c323e4fa2643ff8560b010726ba8610b727fcef51656bf9f9af"
 ],
 "C7903": [
  "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/records/member_terminal.txt",
  "7e1895cced6b15fe6023b31e3567fbdc45a928c2b13625e96ff47fbf737ccf1d"
 ],
 "C7904": [
  "cl131_post_seed2_tools/phase_b/ssh_log/12829_10.4.42.241/request.txt",
  "d04d9e79b4e2bc2b57bb079ab92cbed9121953ae3598e7c79347533695031c65"
 ],
 "C7905": [
  "cl131_post_seed2_tools/phase_b/ssh_log/12829_10.4.42.241/stdout.txt",
  "c92f9004aef6432b513b443b4366fbd34f8b9b1b2ecd0c89305ecee58155d12e"
 ],
 "C7906": [
  "cl131_post_seed2_tools/phase_b/ssh_log/12829_10.4.42.241/stderr.txt",
  "e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855"
 ],
 "C7907": [
  "cl131_post_seed2_tools/phase_b/ssh_log/12829_10.4.42.241/meta.json",
  "224b2618e377273a7dd451f1ef110d5327e5052b651e3f59953463a0bf77f86d"
 ],
 "C7692": [
  "cl1332_mtr_nuplan_118/exec/dev0607_gate26_pc01/review/03_s07_f3.bindings.in",
  "37c8cf9c9659ef0cc67c5363af69e0f137b25fcf8b63c68b171218b55152c61a"
 ],
 "C7693": [
  "cl1332_mtr_nuplan_118/exec/dev0607_gate26_pc01/review/04_s07_score.bindings.in",
  "f7bbdec0053016f6132eda3126f45431288f721fd5dc3b53cc6cf38c3b2f61ee"
 ],
 "C5040": [
  "cl1332_mtr_nuplan_118/exec/site241/remote/d03_scoring_r3.sh",
  "3c09888670a906ee223316bf89ea3d62179566dfd33e2c5881a732ebc5690230"
 ],
 "C5831": [
  "cl_mainline_coord_resume_20261226/takeover/bind131_29n.py",
  "f7fae0513abaf5342b520edb5ba27fda9cc3bd44641203ed412b59e9872f928c"
 ],
 "C5832": [
  "cl_mainline_coord_resume_20261226/takeover/records/bind131_29n.txt",
  "6c828e0d7c9e88219346b580fa2b7c5a0d67f778a973c27958a77e5ff02d128c"
 ],
 "C5878": [
  "cl_mainline_coord_resume_20261226/takeover/PRIMARY_BIND_AND_PREP_29N.md",
  "74f6c68806aef20d0b156072a22fe2eb3b953e4fc5bde1fd975dc8b6c3727287"
 ],
 "C5490": [
  "cl1332_mtr_nuplan_118/primary_29a/env_29h/29i/29l/control_list_r2/HANDOFF_P06_ORIGIN_29L.md",
  "73055eb2e89e29980ed50b2853373442908979d7e83ce556366b3d981629c8b1"
 ],
 "C5597": [
  "cl1332_mtr_nuplan_118/primary_29a/env_29h/29i/29l/control_list_r2/HANDOFF_P06_DEPLOY_29L.md",
  "ab8b4210379643924121ef1a2f80d3d091f3c1d3d9030a8fdb6f4fc96d68877c"
 ]
}
def sha(b):return hashlib.sha256(b).hexdigest()
with (W/'records/receipt_member_n.txt').open('x',encoding='utf-8') as out:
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
    import datetime as dt
    me()
    doc=pair('C7877','C7878')
    pair('C6026','C6027')
    for k in pins:raw(k)
    for k in ('C7898','C7902'):eq(k+' preflight',lines(k)[-1],'RESULT: PASS')
    command=doc[6].split('唯一命令 ')[1].split(' 。首句')[0]
    eq('preflight command',[s for s in lines('C7902') if s.startswith('command ')],['command '+command])
    term=lines('C7903')
    eq('one actual command',term[1],command)
    actual=json.loads(term[2])
    eq('PC real exit',(type(actual['exit_code']) is int,actual['exit_code']),(True,0))
    req=raw('C7894')
    transcript,so,se,mb=[raw('C'+str(i)) for i in range(7904,7908)]
    m=json.loads(mb)
    eq('exact meta keys',sorted(m),sorted('n host start end rc request_sha256 stdout_sha256 stderr_sha256'.split()))
    eq('real exit',(m['n'],m['host'],type(m['rc']) is int,m['rc']),(12829,'10.4.42.241',True,0))
    a,z=map(dt.datetime.fromisoformat,[m['start'],m['end']])
    lo,hi=map(dt.datetime.fromisoformat,['2026-12-29T13:23:00+08:00','2026-12-29T14:00:00+08:00'])
    log('Taipei',m['start'],m['end'],'expected acceptance in',lo.isoformat(),hi.isoformat(),'end exclusive')
    eq('on time',lo<=a<hi and a<=z,True)
    eq('sent bytes',m['request_sha256'],sha(req))
    eq('request transcript exactly CRLF',transcript==req.replace(b'\n',b'\r\n'),True)
    eq('stdout transcript',sha(so),m['stdout_sha256'])
    eq('stderr transcript',sha(se),m['stderr_sha256'])
    eq('stderr length',len(se),0)
    for name,buf in [('request',transcript),('stdout',so),('stderr',se),('meta',mb)]:
        log('local evidence',name,len(buf),'bytes, lines',len(buf.splitlines()))
    eq('terminal vs wrapper',actual['output'].replace('\r\n','\n').strip(),so.decode('ascii').rstrip()+'\n\n[ssh_log] #12829 host=10.4.42.241 rc=0')
    v=json.loads(so)
    eq('canonical one-line payload',so==(json.dumps(v,sort_keys=True,separators=(',',':'))+'\n').encode('ascii'),True)
    eq('frame',sorted(v),sorted('kind seed hashes installation_verified loaded authorization'.split()))
    eq('scope',(v['kind'],v['seed'],all(v[k] is False for k in ['installation_verified','loaded','authorization'])),('P07_STATIC_ONLY',20261007,True))
    eq('independent fixed bytes',req==raw('C6038'),True)
    pins07=json.loads(next(x[8:] for x in lines('C6028') if x.startswith('TARGETS ')))
    eq('07 total',len(v['hashes']),15)
    eq('07 names',sorted(v['hashes']),sorted(pins07))
    table=lines('C5040')[1721:1746]
    a,b=[json.loads(raw(k))['fixed'] for k in ('C7692','C7693')]
    for name,(path,h) in pins07.items():
        rel='wfledger/__init__.py' if name=='wfledger' else name.replace('.','/')+'.py'
        eq('07 actual '+name,v['hashes'][name],h)
        eq('07 original '+name,[(q['bundle']+'/'+rel,q['members'][rel]) for q in (a,b)],[(path,h)]*2)
        eq('07 deployment '+name,sum(x.split()==[h,'bundle_s07/candidate_01/'+rel] for x in table),1)
    eq('06 engineering only','06 首步三件包外程序的工程版本' in lines('C5878')[4],True)
    eq('06 only three',sorted(json.loads(next(t.split(' ',1)[1] for t in lines('C5832') if t.startswith('INDEPENDENT_LOCAL_3 ')))),['cl131','cl131.common','cl131.scoring'])
    log('07 original static observations 15/15. No runtime loading, approval, or comparison of other files.')
    me()
    log('RESULT: PASS')

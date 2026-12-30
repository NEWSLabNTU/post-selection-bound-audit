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
 "C7862": [
  "cl_mainline_coord_resume_20261226/takeover/P06_EXTRA_29N_ORDER_r3.md",
  "539d5f954e8040e9edf8de2e38ad9704754bc423185b68f2497a74382d25f9a9"
 ],
 "C7863": [
  "cl_mainline_coord_resume_20261226/takeover/CLAIMS_P06_EXTRA_29N_ORDER_r3.txt",
  "5c810071668ab54d3d35c98c1867cdb6981c54ec52ad749da70865aa00afe46d"
 ],
 "C3895": [
  "cl131_post_seed2_tools/phase_b/ssh_log.py",
  "a921bbcccfaa8e6647291d72f8651666ff7786c9a075389d73f832d0a3abe3a2"
 ],
 "C4038": [
  "cl_mainline_coord_resume_20261226/takeover/records/owner_primary29h.json",
  "e3fe5bdd6b7acfcc5bb8a567a8ebd15bbb4f2e249324daa20b4403d64375e4d2"
 ],
 "C7882": [
  "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/pre_scope_r2.py",
  "9b74433fecf9173519369c7059abea28e6eda711eff6db8d4d4ea3498e0351f1"
 ],
 "C7884": [
  "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/records/delta_basis_n.txt",
  "24ff111ef5b5c9d6dfea5e0165df1607e4c8beeacec158bf1595eb2b585cd6ce"
 ],
 "C7886": [
  "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/records/pre_scope_r2.txt",
  "f098316778f1ba4f85e122be8cc4ca12ef314397c61b45e4deb2fca0cd3ffe2a"
 ],
 "C7887": [
  "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/records/extra_terminal.txt",
  "e422350e16a949dc0c22cc3d642a790515ac4c7a00b0d3adcd6f5725fcd95e69"
 ],
 "C5971": [
  "cl_mainline_coord_resume_20261226/takeover/mtr_join3_29m/29n/P06_EXTRA_REASON_29N.sh",
  "60081f7edc50259d5e3d17bc9529cf7fe0b91102771a1d68496ae07912ac22db"
 ],
 "C7888": [
  "cl131_post_seed2_tools/phase_b/ssh_log/12828_10.4.42.241/request.txt",
  "371e259060dc339657800e7852c4a5283d94c420410ec49b169cd9919b7f51ae"
 ],
 "C7889": [
  "cl131_post_seed2_tools/phase_b/ssh_log/12828_10.4.42.241/stdout.txt",
  "a21eb0d95f7fa9b39f5c8cfba8a18860885fc80d6c1e32b4ec950bcfae29e440"
 ],
 "C7890": [
  "cl131_post_seed2_tools/phase_b/ssh_log/12828_10.4.42.241/stderr.txt",
  "e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855"
 ],
 "C7891": [
  "cl131_post_seed2_tools/phase_b/ssh_log/12828_10.4.42.241/meta.json",
  "847e3194b47f106f9bf2edc2916a6b6fe195e9974218b2ce7679f2a3344aca21"
 ]
}
def sha(b):return hashlib.sha256(b).hexdigest()
with (W/'records/receipt_extra_n.txt').open('x',encoding='utf-8') as out:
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
    doc=pair('C7862','C7863')
    pair('C7877','C7878')
    for k in pins:raw(k)
    for k in ('C7884','C7886'):eq(k+' preflight',lines(k)[-1],'RESULT: PASS')
    command=doc[4].split('唯一命令 ')[1].split(' 。SHA256')[0]
    eq('preflight command',[s for s in lines('C7886') if s.startswith('command ')],['command '+command])
    term=lines('C7887')
    eq('one actual command',term[1],command)
    actual=json.loads(term[2])
    eq('PC real exit',(type(actual['exit_code']) is int,actual['exit_code']),(True,0))
    req=raw('C5971')
    transcript,so,se,mb=[raw('C'+str(i)) for i in range(7888,7892)]
    m=json.loads(mb)
    eq('exact meta keys',sorted(m),sorted('n host start end rc request_sha256 stdout_sha256 stderr_sha256'.split()))
    eq('real exit',(m['n'],m['host'],type(m['rc']) is int,m['rc']),(12828,'10.4.42.241',True,0))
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
    eq('terminal vs wrapper',actual['output'].replace('\r\n','\n').strip(),so.decode('ascii').rstrip()+'\n\n[ssh_log] #12828 host=10.4.42.241 rc=0')
    v=json.loads(so)
    eq('canonical one-line payload',so==(json.dumps(v,sort_keys=True,separators=(',',':'))+'\n').encode('ascii'),True)
    flags='historical_match independent_volume quota_clearance commitment_clearance authorization'.split()
    eq('frame',sorted(v),sorted(['kind','reasons',*flags]))
    eq('status',v['kind'],'P06_EXTRA_REASON_29N')
    eq('no clearance',all(v[k] is False for k in flags),True)
    g=v['reasons']
    eq('positive counts',type(g) is dict and all(type(n) is int and n>0 for n in g.values()),True)
    eq('known',sorted(set(g)-set('no_approved_anchor access_and_space_only no_remaining_capacity vfs_unknown io_unknown permission_unknown anchor_uncertain no_write_access missing_or_unsafe'.split())),[])
    eq('total',sum(g.values()),2)
    log('actual aggregate',g)
    me()
    log('RESULT: PASS')

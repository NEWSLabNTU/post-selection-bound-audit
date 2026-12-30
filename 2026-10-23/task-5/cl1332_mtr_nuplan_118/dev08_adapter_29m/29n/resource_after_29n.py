"""P12 resource receipt. Assigned sources only, no operational invocation."""
from pathlib import Path
import sys, hashlib, json, re
W=Path(__file__).resolve().parent
T=W.parents[2]
pins={
 "C8160": [
  "cl_mainline_coord_resume_20261226/takeover/P12_RESOURCE_ONLY_29N.md",
  "2071d874f195c060079bcf968af81732d5cd87908cab5a02e0c1c2bd2add8541"
 ],
 "C8161": [
  "cl_mainline_coord_resume_20261226/takeover/CLAIMS_P12_RESOURCE_ONLY_29N.txt",
  "7e111644a0678de72d7c3d600188cda91e2c812fc4c590d84f6c9f4d64ca4aad"
 ],
 "C8162": [
  "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/res_zero_29n.py",
  "869be7fed9a0eed8327d9e6ded8d390f43d52f1fa583a3c20546604e14ec9959"
 ],
 "C8163": [
  "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/records/res_zero_29n.txt",
  "0414a2c9292a45fd1fb2afe2bd464fa34c325e50734a38dde03418027cd969a7"
 ],
 "C8164": [
  "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/resource_before_29n.py",
  "b121b40a2349f4ae913fc95e5baa1700b01f43d8487e7fd2bf34bc77f71e5d12"
 ],
 "C8165": [
  "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/records/resource_before_29n.txt",
  "9736ec3425bc929d727056445024c61bb2dc85f922256766024b7c75edb495c3"
 ],
 "C8166": [
  "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/records/resource_terminal_29n.txt",
  "4863d08834a3dc3a125e6ff9d3ce00a856cac07a045a8cddb0a903a40181787a"
 ],
 "C8167": [
  "cl131_post_seed2_tools/phase_b/ssh_log/12835_10.4.42.241/request.txt",
  "0da09e7cf90f33e42d1d0f7d2861d9df56c3cc741da41bab5e1d57849c0d9a45"
 ],
 "C8168": [
  "cl131_post_seed2_tools/phase_b/ssh_log/12835_10.4.42.241/stdout.txt",
  "d4832d31a484d80a480f61d3b6fe9831a39e1dae7fb6490dc7f4aa76be41a9d7"
 ],
 "C8169": [
  "cl131_post_seed2_tools/phase_b/ssh_log/12835_10.4.42.241/stderr.txt",
  "e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855"
 ],
 "C8170": [
  "cl131_post_seed2_tools/phase_b/ssh_log/12835_10.4.42.241/meta.json",
  "7c9de6154287492bededef21484d84a7a2dd42c5968c250dcba6a174a97e2fd0"
 ],
 "C6137": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/runtime/HANDOFF_RUNTIME.md",
  "783912e2d5ac3926ae669cbcd544d015a16981f6af331976b061c116280513d9"
 ],
 "C6138": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/runtime/CLAIMS_HANDOFF_RUNTIME.txt",
  "e662fb0130adfec5c2f4cabf70797c0c17b96bd88db8fb1c8abb5963806ca3d6"
 ],
 "C6139": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/runtime/capacity_29n.sh",
  "1b524cce5f8703ef36f9a1a318ebb16c85717a8501a210a6cf2529172c40f4ad"
 ],
 "C6156": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/runtime/records/verify_runtime.txt",
  "d80aa2ff1f60741790ea0e4bcb52ef1df1a4540eba52b8499caf6e5cd6670031"
 ],
 "C3895": [
  "cl131_post_seed2_tools/phase_b/ssh_log.py",
  "a921bbcccfaa8e6647291d72f8651666ff7786c9a075389d73f832d0a3abe3a2"
 ]
}
def sha(b):return hashlib.sha256(b).hexdigest()
with (W/'records/resource_after_29n.txt').open('x',encoding='utf-8') as out:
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
    order=pair('C8160','C8161')
    pair('C6137','C6138')
    for k in pins:raw(k)
    for k in ('C8163','C8165'):eq(k+' before',lines(k)[-1],'RESULT: PASS')
    command=order[4].split('唯一命令 ')[1].split(' 。按原包装器')[0]
    eq('preflight command',[l for l in lines('C8165') if l.startswith('command ')],['command '+command])
    term=lines('C8166')
    eq('one actual command',term[1],command)
    actual=json.loads(term[2])
    eq('PC real exit',(type(actual['exit_code']) is int,actual['exit_code']),(True,0))
    req=raw('C6139')
    transcript,so,se,mb=[raw('C'+str(i)) for i in range(8167,8171)]
    m=json.loads(mb)
    eq('exact meta keys',sorted(m),sorted('n host start end rc request_sha256 stdout_sha256 stderr_sha256'.split()))
    eq('real exit',(m['n'],m['host'],type(m['rc']) is int,m['rc']),(12835,'10.4.42.241',True,0))
    a,z=map(dt.datetime.fromisoformat,[m['start'],m['end']])
    lo,hi=map(dt.datetime.fromisoformat,['2026-12-29T13:38:00+08:00','2026-12-29T14:30:00+08:00'])
    log('Taipei',m['start'],m['end'],'expected acceptance in',lo.isoformat(),hi.isoformat(),'end exclusive')
    eq('on time',lo<=a<hi and a<=z,True)
    eq('sent bytes',m['request_sha256'],sha(req))
    eq('request transcript exactly CRLF',transcript==req.replace(b'\n',b'\r\n'),True)
    eq('stdout transcript',sha(so),m['stdout_sha256'])
    eq('stderr transcript',sha(se),m['stderr_sha256'])
    eq('stderr length',len(se),0)
    for name,buf in [('request',transcript),('stdout',so),('stderr',se),('meta',mb)]:
        log('local evidence',name,len(buf),'bytes, lines',len(buf.splitlines()))
    eq('terminal vs wrapper',actual['output'].replace('\r\n','\n').strip(),so.decode('ascii').rstrip()+'\n\n[ssh_log] #12835 host=10.4.42.241 rc=0')
    eq('one frame',len(so.splitlines()),1)
    v=json.loads(so)
    eq('unique sample_only',(v['state'],so.count(b'"state"'),so.count(b'"sample_only"')),('sample_only',1,1))
    eq('shape from script L96-101',sorted(v),sorted('version state start_ns end_ns host_bytes hard_headroom_bytes usable_bytes visible_levels affinity_count quota_microcores pid_headroom soft_limits'.split()))
    eq('soft names',sorted(v['soft_limits']),sorted('AS CPU NPROC NOFILE'.split()))
    eq('reported levels',sorted(v['visible_levels']),sorted('memory cpu pids'.split()))
    eq('frame bytes per L109',so==(json.dumps(v,separators=(',',':'))+'\n').encode('ascii'),True)
    log('sample at server ns',v['start_ns'],v['end_ns'],'snapshot only',so.decode('ascii').strip())
    me()
    log('RESULT: PASS')

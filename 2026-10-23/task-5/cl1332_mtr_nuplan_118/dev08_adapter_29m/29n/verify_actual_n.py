"""Primary 29N item 1. Assigned sources only, no operational invocation."""
from pathlib import Path
import sys, hashlib, json, re
W=Path(__file__).resolve().parent
T=W.parents[2]
pins={
 "C7630": [
  "cl_mainline_coord_resume_20261226/takeover/CAPACITY_ORDER_29N.md",
  "f21a542559dc9e9506c46286b1f9e3cf9752f68d4c8033c61c5e17ec9ef713f2"
 ],
 "C7631": [
  "cl_mainline_coord_resume_20261226/takeover/CLAIMS_CAPACITY_ORDER_29N.txt",
  "980ff96afbdf9a9a744d16d88f6a341f37219a4a902d8654431830167cd29df7"
 ],
 "C7650": [
  "cl_mainline_coord_resume_20261226/takeover/RECOVERY_PC_PRIMARY_29N_r2.md",
  "a1e442faeb173709c03271498c959402cef184be2061e57e0845ea0d8f841709"
 ],
 "C7651": [
  "cl_mainline_coord_resume_20261226/takeover/CLAIMS_RECOVERY_PC_PRIMARY_29N_r2.txt",
  "01124a9729cec8600023bcb78bfa121727f6a9e81e735121eda0c2d60850c288"
 ],
 "C7667": [
  "cl_mainline_coord_resume_20261226/takeover/CAPACITY_FIXTURE_29N.md",
  "84e127626b496a3200c448b0294529b46b68f69662da344bf59a2437cbcae3e1"
 ],
 "C7668": [
  "cl_mainline_coord_resume_20261226/takeover/CLAIMS_CAPACITY_FIXTURE_29N.txt",
  "e001298d1ba819d4fd9cce453b41f5b0c4b65ed8bf8cdb58bd1c8b2f31d644c5"
 ],
 "C3895": [
  "cl131_post_seed2_tools/phase_b/ssh_log.py",
  "a921bbcccfaa8e6647291d72f8651666ff7786c9a075389d73f832d0a3abe3a2"
 ],
 "C4038": [
  "cl_mainline_coord_resume_20261226/takeover/records/owner_primary29h.json",
  "e3fe5bdd6b7acfcc5bb8a567a8ebd15bbb4f2e249324daa20b4403d64375e4d2"
 ],
 "C7616": [
  "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/P06_CAPACITY_29N.sh",
  "35daa79d3e2c82f64a0ca081423e09e2d796bc02ef62b87aee3800a3850a3d45"
 ],
 "C7672": [
  "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/check_mode_29n.py",
  "a07a161f81233ba69205ba33a209d5c451c308014ee1d0a6e9367a2de1313706"
 ],
 "C7676": [
  "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/records/check_mode_29n.txt",
  "e88f31ad8ac191fe542b4dd96e8a1f85aabbd7eec6953bfef21b6c30db785f7a"
 ],
 "C7677": [
  "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/preflight_n.py",
  "76bd8c510ae77c6d4876b2daeeb6201fa0c6c6de2a7d5c137a5a57b20578665d"
 ],
 "C7678": [
  "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/records/preflight_n.txt",
  "077fefb116655967aa2d782a3e18b7db74b0d31e71c681b926668100cc33c065"
 ],
 "C7679": [
  "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/records/capacity_terminal.txt",
  "fe3449e0da5a21560863374be1a231308132c5bf44184469896aeb35947f417e"
 ],
 "C7680": [
  "cl131_post_seed2_tools/phase_b/ssh_log/12823_10.4.42.241/request.txt",
  "acad3b9c9c346c0d0cb61e755b6445323ce169b70f4b408df1ad2fdd45aab90a"
 ],
 "C7681": [
  "cl131_post_seed2_tools/phase_b/ssh_log/12823_10.4.42.241/stdout.txt",
  "9fc306f978b9e74a133fce54a2fb3c3d75512c8304f1d550a94a0ff947256c9e"
 ],
 "C7682": [
  "cl131_post_seed2_tools/phase_b/ssh_log/12823_10.4.42.241/stderr.txt",
  "e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855"
 ],
 "C7683": [
  "cl131_post_seed2_tools/phase_b/ssh_log/12823_10.4.42.241/meta.json",
  "fbd362fc0d2f806fb63c4267e6b9c1ccfcd686c928d34c21cb847749ec406b8e"
 ]
}
def sha(b):return hashlib.sha256(b).hexdigest()
with (W/'records/verify_actual_n.txt').open('x',encoding='utf-8') as out:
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
    doc=pair('C7630','C7631')
    pair('C7650','C7651')
    pair('C7667','C7668')
    for key in ('C3895','C4038','C7672','C7677'):raw(key)
    for key in ('C7676','C7678'):eq('accepted '+key,lines(key)[-1],'RESULT: PASS')
    command=doc[4].split('唯一命令 ')[1].split(' 。原脚本')[0]
    eq('preflight command',[s for s in lines('C7678') if s.startswith('command ')],['command '+command])
    term=lines('C7679')
    eq('one actual command',term[1],command)
    actual=json.loads(term[2])
    eq('PC real exit',(type(actual['exit_code']) is int,actual['exit_code']),(True,0))
    req=raw('C7616')
    transcript,so,se,mb=[raw('C'+str(i)) for i in range(7680,7684)]
    m=json.loads(mb)
    eq('exact meta keys',sorted(m),sorted('n host start end rc request_sha256 stdout_sha256 stderr_sha256'.split()))
    eq('real exit',(m['n'],m['host'],type(m['rc']) is int,m['rc']),(12823,'10.4.42.241',True,0))
    a,z=map(dt.datetime.fromisoformat,[m['start'],m['end']])
    lo,hi=map(dt.datetime.fromisoformat,['2026-12-29T13:02:00+08:00','2026-12-29T14:00:00+08:00'])
    log('Taipei',m['start'],m['end'],'expected acceptance in',lo.isoformat(),hi.isoformat(),'end exclusive')
    eq('on time',lo<=a<hi and a<=z,True)
    eq('sent bytes',m['request_sha256'],sha(req))
    eq('request transcript exactly CRLF',transcript==req.replace(b'\n',b'\r\n'),True)
    eq('stdout transcript',sha(so),m['stdout_sha256'])
    eq('stderr transcript',sha(se),m['stderr_sha256'])
    eq('stderr length',len(se),0)
    for name,buf in [('request',transcript),('stdout',so),('stderr',se),('meta',mb)]:
        log('local evidence',name,len(buf),'bytes, lines',len(buf.splitlines()))
    eq('terminal vs wrapper',actual['output'].replace('\r\n','\n').strip(),so.decode('ascii').rstrip()+'\n\n[ssh_log] #12823 host=10.4.42.241 rc=0')
    v=json.loads(so)
    eq('canonical one-line payload',so==(json.dumps(v,sort_keys=True,separators=(',',':'))+'\n').encode('ascii'),True)
    eq('top level',sorted(v),sorted('kind wall_ns interval_ns distinct home evo extra unresolved positive_extra commitment_clearance quota_clearance authorization'.split()))
    eq('identities and scope',(v['kind'],v['distinct'] is True,v['commitment_clearance'] is False,v['quota_clearance'] is False,v['authorization'] is False),('P06_CAPACITY_29N_ONLY',True,True,True,True))
    nat=lambda n:type(n) is int and n>=0
    ns=v['interval_ns']
    eq('interval positive ns and two ordered wall clocks',nat(ns) and ns>0 and len(v['wall_ns'])==2 and all(map(nat,v['wall_ns'])) and 0<v['wall_ns'][0]<v['wall_ns'][1],True)
    log('sampling interval ns',ns,'two station wall starts ns',v['wall_ns'])
    eq('additional scope',type(v['extra']) is list and nat(v['unresolved']) and nat(v['positive_extra']),True)
    for key,x in [('home',v['home']),('evo',v['evo'])]+[('extra',y) for y in v['extra']]:
        eq(key+' exact fields',sorted(x),sorted('available_bytes available_inodes wx quota_options uid_quota upper_bytes upper_inodes written_sectors bytes_per_hour_ceil rate_ok'.split()))
        eq(key+' wx',x['wx'] is True,True)
        eq(key+' options',type(x['quota_options']) is list and set(x['quota_options'])<=set('usrquota uquota quota usrjquota grpquota gquota prjquota pquota noquota uqnoenforce gqnoenforce pqnoenforce'.split()),True)
        eq(key+' UID observations',len(x['uid_quota']),2)
        for q in x['uid_quota']:
            eq(key+' UID evidence',set(q)=={'status','byte_ceiling','inode_ceiling'} and q['status'] in ['UNVERIFIED','UID_QUERY'] and all(q[n] is None or (q['status']=='UID_QUERY' and nat(q[n])) for n in ('byte_ceiling','inode_ceiling')),True)
        for field,cap in [('bytes','byte_ceiling'),('inodes','inode_ceiling')]:
            both=x['available_'+field]
            eq(key+' '+field+' paired',len(both)==2 and all(map(nat,both)),True)
            eq(key+' '+field+' conservative upper',x['upper_'+field],min(both+[q[cap] for q in x['uid_quota'] if q[cap] is not None]))
        eq(key+' sector count',nat(x['written_sectors']),True)
        rate=x['written_sectors']*512*3600*10**9
        eq(key+' rate/hour ceil',x['bytes_per_hour_ceil'],-(-rate//ns))
        eq(key+' line status',x['rate_ok'] is (rate<=ns*10**10),True)
        log(key,'observed',x,'expected sample only, no clearance')
    eq('positive extra',v['positive_extra'],sum(y['upper_bytes']>0 and y['upper_inodes']>0 for y in v['extra']))
    log('unresolved',v['unresolved'],'not a count of eligible disks. No grant or assumption of full quota.')
    me()
    log('RESULT: PASS')

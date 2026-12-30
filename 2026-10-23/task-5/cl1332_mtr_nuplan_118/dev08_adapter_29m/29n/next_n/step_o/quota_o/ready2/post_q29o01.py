"""29O P12 and P06 local engineering. Assigned sources only, no operational invocation."""
from pathlib import Path
import sys, hashlib, json, re
W=Path(__file__).resolve().parent
T=W.parents[6]
pins={
 "C8700": [
  "cl_mainline_coord_resume_20261226/takeover/PRIMARY_PREP_LIVE_LINKS_29O.md",
  "71dab0e3cdd06edab71606e4262862c4d4160c4b21691e436d59461e08fde57d"
 ],
 "C8701": [
  "cl_mainline_coord_resume_20261226/takeover/CLAIMS_PRIMARY_PREP_LIVE_LINKS_29O.txt",
  "3f67eee2372fb98f68883a1a0f93dbfbdde4d4eb7a7a9d0591bcbea83defd637"
 ],
 "C8750": [
  "cl_mainline_coord_resume_20261226/takeover/P12_HOME_OBSERVE_29O_r2.md",
  "d42b53513caa7602a91826dd30401ead197223c3eade8a2f8c42d443c9d22c40"
 ],
 "C8751": [
  "cl_mainline_coord_resume_20261226/takeover/CLAIMS_P12_HOME_OBSERVE_29O_r2.txt",
  "fde05f2708b21c52ae44c80dfa331c7c7ffcb95fa3ab5d6308d3548279eec723"
 ],
 "C8753": [
  "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/records/step0_q29o01.txt",
  "42ee7bcdf10c4e1ca185f1f4c8b24cba7f2008057e8bad4682c9a8e65ccb3f71"
 ],
 "C8754": [
  "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/quota_o/ready2/pre_q29o01.py",
  "b75edc6ee19c653de67c2c6d9e2a3bd45e3bc71409a86ddaaa91af8cb54f3b59"
 ],
 "C8755": [
  "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/quota_o/ready2/records/pre_q29o01.txt",
  "0067a8e19221ef94b819ec70593dbddc5b642d41aa77a3f6409adc20a8eba4d6"
 ],
 "C8756": [
  "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/quota_o/ready2/records/q29o01_terminal.txt",
  "f3ddbf7d0b4a7de0d64d0ae0d62fe4f20e11788d0e2f78d55091fdd94adc2575"
 ],
 "C3895": [
  "cl131_post_seed2_tools/phase_b/ssh_log.py",
  "a921bbcccfaa8e6647291d72f8651666ff7786c9a075389d73f832d0a3abe3a2"
 ],
 "C8706": [
  "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/quota_o/ready2/P12_HOME_EFFECTIVE_29O.sh",
  "064507542809db0db5c9b89d55912ac5a472ba89db2737b21d1b3e6adf6e5ec8"
 ],
 "C8708": [
  "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/quota_o/ready2/PLAN_HOME2.md",
  "95663752bdf1f69d70f06f67f52fe57200c08a6527229e77e614d89b3fb0b64a"
 ],
 "C8709": [
  "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/quota_o/ready2/CLAIMS_PLAN_HOME2.txt",
  "4e1c1838740c9dec1fc7196f83394eb013771898fd081f7040c4684d66f10ddc"
 ],
 "C8710": [
  "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/quota_o/ready2/records/accept_home2.txt",
  "3679d352abe3a702403df3f43ded10e3154b2d11fdbfd08ef8618994ed40f7a1"
 ]
}
def sha(b):return hashlib.sha256(b).hexdigest()
(W/'records').mkdir(exist_ok=True)
with (W/'records/post_q29o01.txt').open('x',encoding='utf-8') as out:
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
    pair('C8750','C8751')
    pair('C8708','C8709')
    for k in pins:raw(k)
    for k in ['C8753','C8755','C8710']:eq(k+' pre-pass',lines(k)[-1],'RESULT: PASS')
    start,actual=json.loads(raw('C8756'))
    eq('one original handle',(start.get('session_id'),start.get('output'),actual.get('session_id')),(78065,'',None))
    eq('PC real exit',(type(actual['exit_code']) is int,actual['exit_code']),(True,0))
    req=raw('C8706')
    directory=(T/pins['C3895'][0]).parent/'ssh_log'/'12852_10.4.42.241'
    transcript,so,se,mb=[(directory/f).read_bytes() for f in ('request.txt','stdout.txt','stderr.txt','meta.json')]
    for name,buf in [('request.txt',transcript),('stdout.txt',so),('stderr.txt',se),('meta.json',mb)]:
        log('raw', (directory/name).relative_to(T).as_posix(),sha(buf),len(buf),'B',len(buf.splitlines()),'lines')
    log('original metadata',mb.decode('utf8'))
    m=json.loads(mb)
    eq('exact meta keys',sorted(m),sorted('n host start end rc request_sha256 stdout_sha256 stderr_sha256'.split()))
    eq('real exit',(m['n'],m['host'],type(m['rc']) is int,m['rc']),(12852,'10.4.42.241',True,0))
    a,z=map(dt.datetime.fromisoformat,[m['start'],m['end']])
    lo,hi=map(dt.datetime.fromisoformat,['2026-12-29T14:48:00+08:00','2026-12-29T15:48:00+08:00'])
    log('Taipei',m['start'],m['end'],'expected acceptance in',lo.isoformat(),hi.isoformat(),'end exclusive')
    eq('on time',lo<=a<hi and a<=z,True)
    eq('sent bytes',m['request_sha256'],sha(req))
    eq('request transcript exactly CRLF',transcript==req.replace(b'\n',b'\r\n'),True)
    eq('stdout transcript',sha(so),m['stdout_sha256'])
    eq('stderr transcript',sha(se),m['stderr_sha256'])
    eq('stderr length',len(se),0)
    for name,buf in [('request',transcript),('stdout',so),('stderr',se),('meta',mb)]:
        log('local evidence',name,len(buf),'bytes, lines',len(buf.splitlines()))
    eq('terminal vs wrapper',actual['output'].replace('\r\n','\n').strip(),so.decode('ascii').rstrip()+'\n\n[ssh_log] #12852 host=10.4.42.241 rc=0')
    eq('one frame',len(so.splitlines()),1)
    v=json.loads(so)
    eq('raw frame exact',so,(json.dumps(v,separators=(',',':'))+'\n').encode('ascii'))
    eq('frame fields',list(v),'scope interval device inode fs free status account_candidate policy'.split())
    eq('scope',v['scope'],'P12_HOME_29O')
    eq('no policy',v['policy'],None)
    eq('station and ownership checks in successful exact request',all(s in req for s in [b'u.nodename=="newslab-server-241"',b'io.geteuid()==io.getuid()==UID',b'st.st_uid==UID',b'io.path.samestat(st,after)',b'st.st_gid==after.st_gid',b'st.st_mode==after.st_mode',b'os,time.time_ns']),True)
    eq('positive identities',all(type(v[k])==int and v[k]>0 for k in ['device','inode']),True)
    eq('interval ns',len(v['interval'])==2 and all(type(x)==int for x in v['interval']) and 0<v['interval'][0]<=v['interval'][1],True)
    log('server interval ns',v['interval'],'Taipei',*(dt.datetime.fromtimestamp(n//1000000000,dt.timezone(dt.timedelta(hours=8))).isoformat() for n in v['interval']))
    eq('file system category',v['fs'] in ['ext-family','xfs','other'],True)
    eq('two dimensions',len(v['free'])==len(v['account_candidate'])==2 and all(type(x) is int and x>=0 for x in v['free']),True)
    eq('quota scope',len(v['status']),3)
    for j,q in enumerate(v['status']):
        choices=[['active','inactive_report','incomplete'],['active','inactive_report','active_unresolved','incomplete'],['inactive_report','active_unresolved']][j] if v['fs']!='other' else ['unknown']
        log('user group project'.split()[j],'observed',q,'expected one of',choices)
        eq('allowed '+str(j),q in choices,True)
    known=all(s in ('active','inactive_report') for s in v['status'])
    for label,x,y in zip(['bytes','nodes'],v['free'],v['account_candidate']):
        log(label,'observed free and account',x,y,'expected null if unresolved, else [0,free], same if all inactive_report')
        eq(label+' bound',type(y) is int and 0<=y<=x if known else y is None,True)
        if v['status']==['inactive_report']*3:eq(label+' low',y,x)
    log('frame only, no policy or deployment clearance',so.decode('ascii').strip())
    me()
    log('RESULT: PASS')

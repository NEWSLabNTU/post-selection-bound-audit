"""P06 29I. Assigned sources only, no operational invocation."""
from pathlib import Path
import sys, hashlib, json, re
W=Path(__file__).resolve().parent
T=W.parents[4]
pins={
 "C5800": [
  "cl_mainline_coord_resume_20261226/takeover/P06_OUTER_ORDER_29I.md",
  "7cfded00510ae8edce235ebfdca58972e82fa3cae1bf9c4d71e17db6d642cf09"
 ],
 "C5801": [
  "cl_mainline_coord_resume_20261226/takeover/CLAIMS_P06_OUTER_ORDER_29I.txt",
  "c61324a8b501e206a2e79d3b437499f824d564178c318f9227e82d3126cf985e"
 ],
 "C4516": [
  "cl1332_mtr_nuplan_118/primary_29a/env_29h/29i/outer_29i/P06_OUTER_29I.sh",
  "ecac1d6bb6e00bc26b57cc259d5232e9f2d541f8fdccb12f31eeb6085da8539a"
 ],
 "C4517": [
  "cl1332_mtr_nuplan_118/primary_29a/env_29h/29i/outer_29i/receive_outer.py",
  "8b0f3879a437c52111953e6dc3da3ea955f5ddf8b38f65aaa5dbaa51ab00ab1f"
 ],
 "C4523": [
  "cl1332_mtr_nuplan_118/primary_29a/env_29h/29i/outer_29i/accept_outer.py",
  "48044d394e3a10b553402fa93fa5fb000c7bc2cca3834edd9c4320450e34c6e3"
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
 "C3895": [
  "cl131_post_seed2_tools/phase_b/ssh_log.py",
  "a921bbcccfaa8e6647291d72f8651666ff7786c9a075389d73f832d0a3abe3a2"
 ],
 "C5810": [
  "cl131_post_seed2_tools/phase_b/ssh_log/12775_10.4.42.241/request.txt",
  "380980f8cdf8c1250a3b34719a6f3702361b2129a61fde42bf39b6aca73d7a0e"
 ],
 "C5811": [
  "cl131_post_seed2_tools/phase_b/ssh_log/12775_10.4.42.241/stdout.txt",
  "4c95abb28da9ad730e284198efc2625d6924fa16cc718edfc2bf124681d196e8"
 ],
 "C5812": [
  "cl131_post_seed2_tools/phase_b/ssh_log/12775_10.4.42.241/stderr.txt",
  "e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855"
 ],
 "C5813": [
  "cl131_post_seed2_tools/phase_b/ssh_log/12775_10.4.42.241/meta.json",
  "f35b67116e7854560f117bdb63182af027e19a8fe9628b4de0d7cee911c1a8fb"
 ],
 "C5814": [
  "cl1332_mtr_nuplan_118/primary_29a/env_29h/29i/outer_29i/records/return_outer.txt",
  "de81639fe7f0e92187606866d70a711ed83792ccef6219bfd6cf6e499425e1ca"
 ],
 "C5806": [
  "cl1332_mtr_nuplan_118/primary_29a/env_29h/29i/outer_29i/preflight_outer.py",
  "ba11d6697c95b953729b5a2ac6def52cbe2c807b63b566918b5c0f96cb189117"
 ],
 "C5807": [
  "cl1332_mtr_nuplan_118/primary_29a/env_29h/29i/outer_29i/records/preflight_outer.txt",
  "01f2f92b0df353c280a0e04a1146ef10d5e23bb719ce72f359494ae4d27c6200"
 ]
}
def sha(b):return hashlib.sha256(b).hexdigest()
with (W/'records/check_outer.txt').open('x',encoding='utf-8') as out:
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
    import types
    pair('C5708','C5709')
    eq('first local run',lines('C5710')[-1],'RESULT: PASS')
    raw('C4523')
    raw('C3895')
    raw('C5806')
    before=lines('C5807')
    eq('preflight',before[-1],'RESULT: PASS')
    console=lines('C5814')
    e=json.loads(console[2])
    eq('command',[l for l in before if l.startswith('command ')],['command '+console[1]])
    eq('wrapper return',(type(e['exit_code']) is int,e['exit_code']),(True,0))
    eq('SSH footer',e['output'],'[ssh_log] #12775 host=10.4.42.241 rc=0')
    module=types.ModuleType('receive_outer')
    exec(compile(raw('C4517'),'receive_outer.py','exec',dont_inherit=True),module.__dict__)
    req=raw('C4516')
    audit,so,se,meta=[raw('C'+str(i)) for i in range(5810,5814)]
    item=module.receive(req,audit,so,se,meta,number=12775,meta_sha=pins['C5813'][1],
                        start='2026-12-29T10:37:35+08:00',until='2026-12-29T11:15:00+08:00')
    m=json.loads(meta)
    eq('SSH original number host real exit',(m['n'],m['host'],m['rc']),(12775,'10.4.42.241',0))
    eq('request wire',sha(req),m['request_sha256'])
    eq('PC CRLF only',audit==req.replace(b'\n',b'\r\n'),True)
    eq('stdout wire',sha(so),m['stdout_sha256'])
    eq('stderr wire',sha(se),m['stderr_sha256'])
    eq('stderr bytes',len(se),0)
    log('observed Taipei',m['start'],m['end'],'expected within 10:37:35 to before 11:15:00')
    eq('terminal',json.loads(so)['state'],'SOURCE_BYTES')
    eq('local status',(item['state'],item['reason']),('STATIC_SOURCES_ONLY',None))
    eq('roles',tuple(item['sources']),module.NAMES)
    for name,source in item['sources'].items():
        eq('authorized '+name,'READ | 241 | '+source['path'] in order,True)
        log('static',name,source['path'],source['size'],source['sha256'],'expected observation only, no independent pin')
    raw('C4516')
    raw('C4517')
    me()
    log('RESULT: PASS')
print('P06 12775 static source receipt only')

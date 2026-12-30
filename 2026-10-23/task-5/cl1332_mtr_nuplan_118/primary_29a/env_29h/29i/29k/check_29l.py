"""P06 29L. Assigned sources only, no operational invocation."""
from pathlib import Path
import sys, hashlib, json, re
W=Path(__file__).resolve().parent
T=W.parents[4]
pins={
 "C6600": [
  "cl_mainline_coord_resume_20261226/takeover/P06_BASE_ONLY_29L.md",
  "2a41a2f2b1f427f337f31f89a967f1f150db1231f8becac0f655c2f244b78a3b"
 ],
 "C6601": [
  "cl_mainline_coord_resume_20261226/takeover/CLAIMS_P06_BASE_ONLY_29L.txt",
  "96cc36ed70d265c0f0ccbad58cfcafd45fb4be3f0bf58e345e22a544223396b5"
 ],
 "C3895": [
  "cl131_post_seed2_tools/phase_b/ssh_log.py",
  "a921bbcccfaa8e6647291d72f8651666ff7786c9a075389d73f832d0a3abe3a2"
 ],
 "C4038": [
  "cl_mainline_coord_resume_20261226/takeover/records/owner_primary29h.json",
  "e3fe5bdd6b7acfcc5bb8a567a8ebd15bbb4f2e249324daa20b4403d64375e4d2"
 ],
 "C5180": [
  "cl1332_mtr_nuplan_118/primary_29a/env_29h/29i/29k/HANDOFF_P06_29K.md",
  "a6ba224f5f0dd807575491ef3ccd460403685819484554732d3ad5e3c6cefe36"
 ],
 "C5181": [
  "cl1332_mtr_nuplan_118/primary_29a/env_29h/29i/29k/CLAIMS_HANDOFF_P06_29K.txt",
  "6c04330c17abdaee76163fff447708c8bf21e1b917027b4d78fdc9af492a5df4"
 ],
 "C5182": [
  "cl1332_mtr_nuplan_118/primary_29a/env_29h/29i/29k/P06_BASE_29K.sh",
  "e39495d184dab9764d5fab7cf427ca0f93f65e50f0bb2b23f9293abfdea5bde7"
 ],
 "C5186": [
  "cl1332_mtr_nuplan_118/primary_29a/env_29h/29i/29k/records/accept29k.txt",
  "c547cf1e8d25c29c45f9d74f543a0f1a2e87207f6f757b5b121da147adef3509"
 ],
 "C5188": [
  "cl_mainline_coord_resume_20261226/takeover/verify_29l_base.py",
  "e234125f7112a7cea80c56a3dd38fdc89f4afce6fa010aca1aff746efdb73251"
 ],
 "C5189": [
  "cl_mainline_coord_resume_20261226/takeover/records/verify_29l_base.txt",
  "b04a1ea7d745fa1b5a17b8fad988711bdd0d78557ba5ef5a49fb0494feed104e"
 ],
 "C6602": [
  "cl1332_mtr_nuplan_118/primary_29a/env_29h/29i/29k/step0_29l.py",
  "29033721454d6b3976d1555c794960128981d58d0fac6b75c11e8b050b1e971a"
 ],
 "C6603": [
  "cl1332_mtr_nuplan_118/primary_29a/env_29h/29i/29k/records/step0_29l.txt",
  "a7d1927e93795ecc6b3c825e0edbe3fc5febd8c4505a0c678d25e15609a2445f"
 ],
 "C6604": [
  "cl1332_mtr_nuplan_118/primary_29a/env_29h/29i/29k/preflight_29l.py",
  "b33a4bcd9c1689947bf92b52dbc67036cf678f33414b91d57b9580c8dbda6740"
 ],
 "C6605": [
  "cl1332_mtr_nuplan_118/primary_29a/env_29h/29i/29k/records/preflight_origin_29l.txt",
  "ba6c53ff2485b9db318d52235ce409f2b81ee70c44c3d3b5867e40a2af5301b3"
 ],
 "C6606": [
  "cl1332_mtr_nuplan_118/primary_29a/env_29h/29i/29k/preflight_29l_b.py",
  "90cbbfafd9155f8ffc0f6540a5e317dec9753ef759b8bb1c508cb09d8ee6ed5e"
 ],
 "C6607": [
  "cl1332_mtr_nuplan_118/primary_29a/env_29h/29i/29k/records/preflight_29l.txt",
  "123dda6983f8f08991403fa4903d093b94c99890b48c8de4014b26e72747ca28"
 ],
 "C6608": [
  "cl1332_mtr_nuplan_118/primary_29a/env_29h/29i/29k/records/return_29l.txt",
  "734960dcf6682fe90bd681fbe9d133cb5ab2f74a6a9a9e60f8d8542083aa6d51"
 ],
 "C6610": [
  "cl131_post_seed2_tools/phase_b/ssh_log/12803_10.4.42.241/request.txt",
  "89f15aca57804139a6f114eee91e7082db0f41f934c5db5268680bf5a7622d3c"
 ],
 "C6611": [
  "cl131_post_seed2_tools/phase_b/ssh_log/12803_10.4.42.241/stdout.txt",
  "2c2d8c1ab6b0e74c34ee4438e68b94c0cddaed38b940a637250a6473cdc22374"
 ],
 "C6612": [
  "cl131_post_seed2_tools/phase_b/ssh_log/12803_10.4.42.241/stderr.txt",
  "e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855"
 ],
 "C6613": [
  "cl131_post_seed2_tools/phase_b/ssh_log/12803_10.4.42.241/meta.json",
  "f45b55e65d32594e44f7287496abf4f28766d11cd21f0666c0e7ee6c7421c9c3"
 ]
}
def sha(b):return hashlib.sha256(b).hexdigest()
with (W/'records/check_29l.txt').open('x',encoding='utf-8') as out:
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
    import ast, datetime as dt
    me()
    order=pair('C6600','C6601')
    pair('C5180','C5181')
    for k in ('C3895','C4038','C5188','C6602','C6604','C6605','C6606'):raw(k)
    eq('step0',lines('C6603')[-1],'RESULT: PASS')
    eq('previous acceptance only',lines('C5186')[-1],'RESULT: PASS')
    eq('prior review',lines('C5189')[-1],'ACCEPTED_CHECK 21')
    pre=lines('C6607')
    eq('preflight',pre[-1],'RESULT: PASS')
    command=order[3].split('T5 下 ')[1].split('，')[0]
    eq('handoff command',[x for x in pre if x.startswith('command ')],['command '+command])
    c=lines('C6608')
    eq('tool invocation',c[1],command)
    ret=json.loads(c[2])
    eq('wrapper exit',(type(ret['exit_code']) is int,ret['exit_code']),(True,0))
    eq('wrapper footer',ret['output'],'[ssh_log] #12803 host=10.4.42.241 rc=0')
    req=raw('C5182')
    audit,so,se,meta=[raw('C'+str(i)) for i in range(6610,6614)]
    m=json.loads(meta)
    eq('meta keys',sorted(m),sorted('n host start end rc request_sha256 stdout_sha256 stderr_sha256'.split()))
    eq('number host real exit',(m['n'],m['host'],type(m['rc']) is int,m['rc']),(12803,'10.4.42.241',True,0))
    a,z=map(dt.datetime.fromisoformat,[m['start'],m['end']])
    lo,hi=map(dt.datetime.fromisoformat,['2026-12-29T11:58:00+08:00','2026-12-29T12:12:00+08:00'])
    log('window observed',m['start'],m['end'],'expected acceptance in',lo.isoformat(),hi.isoformat(),'exclusive end')
    eq('on time',lo<=a<hi and a<=z,True)
    eq('request wire',sha(req),m['request_sha256'])
    eq('file CRLF rendering only',audit==req.replace(b'\n',b'\r\n'),True)
    eq('stdout bytes digest',sha(so),m['stdout_sha256'])
    eq('stderr bytes digest',sha(se),m['stderr_sha256'])
    eq('stderr length',len(se),0)
    for name,data in [('request',audit),('stdout',so),('stderr',se),('meta',meta)]:
        log('evidence',name,'bytes',len(data),'lines',len(data.splitlines()))
    # Parse constants only, never run either station entry or any loader.
    code=req.split(b"<<'P06_BASE_PY'\n")[1].rsplit(b'\nP06_BASE_PY\n',1)[0]
    const={n.targets[0].id:ast.literal_eval(n.value) for n in ast.parse(code).body
           if isinstance(n,ast.Assign) and isinstance(n.targets[0],ast.Name) and
           n.targets[0].id in ('LOCK','DIST','EXT')}
    lock=const['LOCK']
    candidate=json.loads(so)
    eq('single canonical frame',(json.dumps(candidate,sort_keys=True,separators=(',',':'),
       ensure_ascii=False,allow_nan=False)+'\n').encode('utf8')==so,True)
    eq('fields',sorted(candidate),sorted('host installation kind modules python scope versions'.split()))
    eq('kind',candidate['kind'],'INSTALL_CANDIDATE_ONLY')
    eq('scope',candidate['scope'],dict(step='01_s06_f3',purpose='minimum_usability_gate',seed=20261006))
    eq('seed type',type(candidate['scope']['seed']) is int,True)
    eq('host',candidate['host'],lock['host'])
    versions=candidate['versions']
    eq('version keys',sorted(versions),['h5py','numpy','python'])
    log('python installation header observed',versions['python'],'expected pattern 3.10.<patch> only')
    eq('python pattern',bool(re.fullmatch(r'3\.10\.[0-9]+',versions['python'])),True)
    eq('numpy lock',versions['numpy'],'2.2.6')
    for module,directory in const['DIST'].items():
        eq('literal locator '+module,module+'-'+versions[module]+'.dist-info/',directory)
    prefix=lock['python'].rsplit('/bin/',1)[0]
    sp=prefix+'/lib/python3.10/site-packages/'
    libs={n:sp+n+'/__init__.py' for n in ('numpy','h5py')}
    libs.update({n:v[0] for n,v in lock['external'].items()})
    install={'header':prefix+'/include/python3.10/patchlevel.h','native':sp+const['EXT']}
    for module,directory in const['DIST'].items():
        for part in ('METADATA','RECORD'):install[module+'.'+part]=sp+directory+part
    eq('six modules',sorted(candidate['modules']),sorted(libs))
    eq('six installation records',sorted(candidate['installation']),sorted(install))
    paths=dict(python=lock['python'],**libs,**install)
    actual=dict(python=candidate['python'],**candidate['modules'],**candidate['installation'])
    known={'python':lock['exe'],'numpy':lock['numpy'],'native':lock['native'],
           **{n:v[2] for n,v in lock['external'].items()}}
    eq('distinct objects',(len(actual),len(set(paths.values()))),(13,13))
    for name,p in paths.items():
        v=actual[name]
        eq(name+' shape',sorted(v),['path','real','sha256'])
        eq(name+' name and real',(v['path'],v['real']),(p,p))
        if name in known:
            eq(name+' prior bytes',v['sha256'],known[name])
        else:
            log(name,'observed',v['sha256'],'expected format only, installation origin remains for independent review')
            eq(name+' digest format',bool(re.fullmatch('[0-9a-f]{64}',v['sha256'])),True)
    log('candidate only',versions,'expected no approval or deployment conclusion')
    raw('C5182')
    me()
    log('RESULT: PASS')
print('29L PC first candidate only.')

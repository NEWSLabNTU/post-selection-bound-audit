"""P06 29I. Assigned sources only, no operational invocation."""
from pathlib import Path
import sys, hashlib, json, re
W=Path(__file__).resolve().parent
T=W.parents[3]
pins={
 "C3895": [
  "cl131_post_seed2_tools/phase_b/ssh_log.py",
  "a921bbcccfaa8e6647291d72f8651666ff7786c9a075389d73f832d0a3abe3a2"
 ],
 "C5020": [
  "cl_mainline_coord_resume_20261226/takeover/P06_DISKS_ORDER_29I_r6.md",
  "ec92bbcb446291b408dd11f1dd1151cb5b95ba450e2f511f4f44ad0341679887"
 ],
 "C5021": [
  "cl_mainline_coord_resume_20261226/takeover/CLAIMS_P06_DISKS_ORDER_29I_r6.txt",
  "a65c301a08e8df7706253ba90bb879826d5902dca980497942cc45e0ca0e33b1"
 ],
 "C5023": [
  "cl1332_mtr_nuplan_118/primary_29a/env_29h/29i/records/step0_d.txt",
  "2091a755fe2640e0c1576084196a4d9621472f8a4e096402631e06a58ed1fb04"
 ],
 "C5025": [
  "cl1332_mtr_nuplan_118/primary_29a/env_29h/29i/records/before_disk.txt",
  "a85fbe26475727754c0826a084f2153cc268205f714aa454300006c222aefa5e"
 ],
 "C5026": [
  "cl1332_mtr_nuplan_118/primary_29a/env_29h/29i/records/return_disks_i.txt",
  "24c9cdfad9c15495f7ec414207e711ac973504973f3d844bdda35027bd35df6f"
 ],
 "C5030": [
  "cl_mainline_coord_resume_20261226/takeover/P06_SOFTWARE_ORDER_29I_r2.md",
  "d5900fb74b21034a5b0372bd162e8bdfbe2d15f7e6f9bd29fee7cf6b9706783a"
 ],
 "C5031": [
  "cl_mainline_coord_resume_20261226/takeover/CLAIMS_P06_SOFTWARE_ORDER_29I_r2.txt",
  "ef60cb614b821faeb7726971ff6c64e39a39726df0e8f00d2ee1343d72e1df6e"
 ],
 "C5034": [
  "cl1332_mtr_nuplan_118/primary_29a/env_29h/29i/records/step0_s.txt",
  "cf1f141e4e28be2b2a4079c50a7553da45f0346c473a93ec43d30730d5f156ac"
 ],
 "C5035": [
  "cl1332_mtr_nuplan_118/primary_29a/env_29h/29i/records/return_software_i.txt",
  "eca37dd5113b43132f68ff0270b4f51fb51edf4a4d6392f54bacededbaaad017"
 ],
 "C4807": [
  "cl1332_mtr_nuplan_118/primary_29a/env_29h/P06_ENV_29H.in.json",
  "0f3327aceb50aac03938b5b317dfecabb396f563c34b39c0a0e66a1fbbacc0fd"
 ],
 "C4810": [
  "cl1332_mtr_nuplan_118/primary_29a/env_29h/request_h_r2.py",
  "453800cfe5c692501a4ffe39ab4919d5d8cade1f6ba37f4d87bcc12cb6d019f1"
 ],
 "C4811": [
  "cl1332_mtr_nuplan_118/primary_29a/env_29h/parse_h.py",
  "a59483fb93a49cd89baad4aea0825158c3101b0cd84cb755a8030d0f6af59343"
 ],
 "C4406": [
  "cl1332_mtr_nuplan_118/primary_29a/admin_29d/ADMIN06_29D.in.json",
  "0c41ca60f6986ca5ac20a2c48c64eb17913abc895096ce0a41030d09849f47a6"
 ],
 "C4407": [
  "cl1332_mtr_nuplan_118/primary_29a/admin_29d/receive06.py",
  "6b09e6be582cb176598139bc7987f7c81b8da7bb55369f8170d3c54256a56f33"
 ],
 "C5046": [
  "cl1332_mtr_nuplan_118/exec/dev0607_gate26_pc01/prestart_admin_1228/admin_link.py",
  "0732e2979b63a59401441b77d971ed1c6f2417dd5493e6fb6579787f5f6ef649"
 ],
 "C5012": [
  "cl1332_mtr_nuplan_118/primary_29a/env_29h/29i/P06_DISKS_29I.sh",
  "0c02438c2894dbba19d0899b9324e3fef245dbbfffff92f134457a01669d7d55"
 ],
 "C5013": [
  "cl1332_mtr_nuplan_118/primary_29a/env_29h/29i/P06_SOFTWARE_29I.sh",
  "752c8fe4a3c70596f22cee3f1f38491d500488dac16a9e3c7af9e52e46cc0cfb"
 ],
 "C5050": [
  "cl131_post_seed2_tools/phase_b/ssh_log/12766_10.4.42.241/request.txt",
  "9e62ded4cd1c5ff6a35c6a90518d64d1d351ef4c1eac8a4f88783e802348a441"
 ],
 "C5051": [
  "cl131_post_seed2_tools/phase_b/ssh_log/12766_10.4.42.241/stdout.txt",
  "98bbc1478c522e03b91edd15e5e398ec42903303a87efe05f16bc9e260e9fdb8"
 ],
 "C5052": [
  "cl131_post_seed2_tools/phase_b/ssh_log/12766_10.4.42.241/stderr.txt",
  "e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855"
 ],
 "C5053": [
  "cl131_post_seed2_tools/phase_b/ssh_log/12766_10.4.42.241/meta.json",
  "51fcc74dcf6ac1f21b33146c97f69ab297c0916080342a49fb32b71a5411ee45"
 ],
 "C5054": [
  "cl131_post_seed2_tools/phase_b/ssh_log/12768_10.4.42.241/request.txt",
  "4baccb1e3b4033fec21d2632613cb356bd03f474c1a5e7e1ee6296ae2148caad"
 ],
 "C5055": [
  "cl131_post_seed2_tools/phase_b/ssh_log/12768_10.4.42.241/stdout.txt",
  "04f1afbe37824d327c2bddcc060d1829d7a1b9dcfc3f8d69ced55afa3e2bfd70"
 ],
 "C5056": [
  "cl131_post_seed2_tools/phase_b/ssh_log/12768_10.4.42.241/stderr.txt",
  "e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855"
 ],
 "C5057": [
  "cl131_post_seed2_tools/phase_b/ssh_log/12768_10.4.42.241/meta.json",
  "4e806fc214fe3180b9893e0e4f27e8f2a792de64d99fb2eb242c9a3858ad24cf"
 ]
}
def sha(b):return hashlib.sha256(b).hexdigest()
with (W/'records/receive_i.txt').open('x',encoding='utf-8') as out:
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
    from datetime import datetime
    from types import ModuleType
    me()
    pair('C5020','C5021')
    pair('C5030','C5031')
    for k in ['C5023','C5025','C5034']:eq(k+' pass',lines(k)[-1],'RESULT: PASS')
    raw('C3895')
    def load(k):
        obj=ModuleType(Path(pins[k][0]).stem)
        exec(compile(raw(k),pins[k][0],'exec',dont_inherit=True),obj.__dict__)
        return obj
    def evidence(n,script,cmd,evi,base,start,until):
        def test(k,a,b):eq(str(n)+' '+k,a,b)
        req=raw(script)
        audit,so,se,meta=[raw('C'+str(i)) for i in range(base,base+4)]
        m=json.loads(meta)
        test('metadata fields',sorted(m),sorted('n host start end rc request_sha256 stdout_sha256 stderr_sha256'.split()))
        test('PC text log CRLF representation only',audit==req.replace(b'\n',b'\r\n'),True)
        test('wire request',sha(req),m['request_sha256'])
        test('stdout',sha(so),m['stdout_sha256'])
        test('stderr',sha(se),m['stderr_sha256'])
        test('stderr empty',len(se),0)
        test('target and number',(m['host'],m['n']),('10.4.42.241',n))
        test('SSH real exit',(type(m['rc']) is int,m['rc']),(True,0))
        records=lines(evi)
        actual=json.loads(records[2])
        test('wrapper exit',(type(actual['exit_code']) is int,actual['exit_code']),(True,0))
        test('wrapper footer',actual['output'].splitlines()[-1],f'[ssh_log] #{n} host=10.4.42.241 rc=0')
        tests=lines(cmd)
        test('pre-registered command',[t for t in tests if t.startswith('command ')],['command '+records[1]])
        start_at,end_at=map(datetime.fromisoformat,[m['start'],m['end']])
        test('timing',datetime.fromisoformat('2026-12-29T'+start+':00+08:00')<=start_at<=end_at<datetime.fromisoformat('2026-12-29T'+until+':00+08:00'),True)
        log(n,'observed clock',m['start'],m['end'],'precision seconds')
        frame=json.loads(so)
        test('canonical UTF8',so==(json.dumps(frame,ensure_ascii=False,sort_keys=True,separators=(',',':'),allow_nan=False)+'\n').encode('utf-8'),True)
        return end_at,so,frame
    time_d,resp,dd=evidence(12766,'C5012','C5025','C5026',5050,'09:51','10:20')
    time_s,sresp,sw=evidence(12768,'C5013','C5034','C5035',5054,'09:54','10:40')
    template=raw('C4807')
    config=json.loads(template)
    eq('admin_link pin from 29D',pins['C5046'][1],json.loads(raw('C4406'))['bindings']['admin_link.py'])
    admin=load('C5046')
    parser=load('C4811')
    # Receipt reference is the authentic wrapper meta file. Group by the original
    # order digest. No projection, no synthetic credential or site observation.
    proof=dict(target='241',kind='disks',template=sha(template),source=pins['C4810'][1],
               frame_sha256=pins['C5051'][1],exit_code=json.loads(raw('C5053'))['rc'],
               observed_ns=int(time_d.timestamp())*10**9,synthetic=False,
               reference=dict(receipt=pins['C5053'][1],origin='P06_29I_241_DISKS_118',
                              group=pins['C5020'][1],projection=None))
    eq('disk packet absent',dd['packet'] is None,True)
    status=parser.parse_one('disks',resp,proof,template=template,request_source=raw('C4810'),
               receiver_source=raw('C4407'),route=config['branches']['disks'],admin=admin,
               desk=None,synthetic=False)
    eq('disk status matches raw',status,{k:dd[k] for k in ('kind','state','code')})
    eq('no disk success claim',status['state'] in ('HOLD','MISSING'),True)
    eq('software fields',sorted(sw),sorted('kind origin position python numpy h5py'.split()))
    eq('software identity',(sw['kind'],sw['origin']),('software_status','P06_29I_241_SOFTWARE_118'))
    eq('software position only',sw['position'] in {'POSITIONS_ONLY','HOLD','PACKAGE_INCOMPLETE','BUNDLE_MISSING'},True)
    log('software position observation',sw['position'])
    py=config['branches']['runtime_observed']['interpreter']
    for name in ('python','numpy','h5py'):
        rec=sw[name]
        eq(name+' software record',sorted(rec),sorted('path real sha256 version'.split()))
        prefix=py.split('/bin/')[0]
        expected=py if name=='python' else prefix+'/lib/python3.10/site-packages/'+name+'/__init__.py'
        eq(name+' position',(rec['path'],rec['real']),(expected,expected))
        eq(name+' identity structure',admin.text(rec['version']) and admin.digest(rec['sha256']),True)
        log('observed only',name,rec['version'],rec['sha256'])
    me()
    log('RESULT: PASS')
print('original two local receipts; no capacity or runtime approval')

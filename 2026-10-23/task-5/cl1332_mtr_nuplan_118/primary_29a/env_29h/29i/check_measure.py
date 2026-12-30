"""P06 29I. Assigned sources only, no operational invocation."""
from pathlib import Path
import sys, hashlib, json, re
W=Path(__file__).resolve().parent
T=W.parents[3]
pins={
 "C5500": [
  "cl_mainline_coord_resume_20261226/takeover/P06_CREATE_AND_MEASURE_29I_r3.md",
  "542f65046bda4f0668b97e1977f55b5846b4a249c82714934cc01346f1c7735a"
 ],
 "C5501": [
  "cl_mainline_coord_resume_20261226/takeover/CLAIMS_P06_CREATE_AND_MEASURE_29I_r3.txt",
  "9195ab7c464caa1c6f839e25f29552df5f908f5699813d4f82aa97e1a070ea7f"
 ],
 "C3895": [
  "cl131_post_seed2_tools/phase_b/ssh_log.py",
  "a921bbcccfaa8e6647291d72f8651666ff7786c9a075389d73f832d0a3abe3a2"
 ],
 "C4360": [
  "cl131_post_seed2_tools/phase_b/ssh_log/12771_10.4.42.241/meta.json",
  "206e781d753c1dd6d5d5fb1b60650e487cce88e1fd84bf8581e4e291b56badf5"
 ],
 "C4362": [
  "cl131_post_seed2_tools/phase_b/ssh_log/12771_10.4.42.241/stdout.txt",
  "c8ad8bb3d3693ca796242f871c3e5095a48b0e8f6ef4e6dd1ef75c2e94ce7dae"
 ],
 "C4038": [
  "cl_mainline_coord_resume_20261226/takeover/records/owner_primary29h.json",
  "e3fe5bdd6b7acfcc5bb8a567a8ebd15bbb4f2e249324daa20b4403d64375e4d2"
 ],
 "C4200": [
  "cl_mainline_coord_resume_20261226/takeover/records/owner_resume_29i.json",
  "1c4b42cccadab2712de105a5409ee88cdf4b39cef7305fd37670d5a1b1574e02"
 ],
 "C4430": [
  "cl1332_mtr_nuplan_118/primary_29a/env_29h/29i/P06_DIRS_29I.sh",
  "fe96a568145f42de62d375cc8821bb076d4662aaf401d63110372b98457e71f7"
 ],
 "C4230": [
  "cl1332_mtr_nuplan_118/primary_29a/env_29h/29i/P06_DISKS_29I.sh",
  "0c02438c2894dbba19d0899b9324e3fef245dbbfffff92f134457a01669d7d55"
 ],
 "C4245": [
  "cl_mainline_coord_resume_20261226/takeover/P06_DISKS_ORDER_29I_r6.md",
  "ec92bbcb446291b408dd11f1dd1151cb5b95ba450e2f511f4f44ad0341679887"
 ],
 "C4246": [
  "cl_mainline_coord_resume_20261226/takeover/CLAIMS_P06_DISKS_ORDER_29I_r6.txt",
  "a65c301a08e8df7706253ba90bb879826d5902dca980497942cc45e0ca0e33b1"
 ],
 "C4444": [
  "cl1332_mtr_nuplan_118/primary_29a/env_29h/29i/records/accept_dirs.txt",
  "29e718d1fefb22871d39a3a5dfbb09da311603bfc40690cc4741c8d30173fdc3"
 ],
 "C4807": [
  "cl1332_mtr_nuplan_118/primary_29a/env_29h/P06_ENV_29H.in.json",
  "0f3327aceb50aac03938b5b317dfecabb396f563c34b39c0a0e66a1fbbacc0fd"
 ],
 "C4810": [
  "cl1332_mtr_nuplan_118/primary_29a/env_29h/request_h_r2.py",
  "453800cfe5c692501a4ffe39ab4919d5d8cade1f6ba37f4d87bcc12cb6d019f1"
 ],
 "C4606": [
  "cl1332_mtr_nuplan_118/primary_29a/collect_29f/disks06.py",
  "69dc4635ea075d9783c481b89058aa325aa08be87ef5c50d00ea33d4a4bd09b6"
 ],
 "C4231": [
  "cl1332_mtr_nuplan_118/primary_29a/admin_29d/receive06.py",
  "6b09e6be582cb176598139bc7987f7c81b8da7bb55369f8170d3c54256a56f33"
 ],
 "C4431": [
  "cl1332_mtr_nuplan_118/primary_29a/env_29h/29i/HANDOFF_P06_29I.md",
  "9ed1b802e8908984c839be4fedad75623c53d69356e0fede90880f1659bae080"
 ],
 "C4432": [
  "cl1332_mtr_nuplan_118/primary_29a/env_29h/29i/CLAIMS_HANDOFF_P06_29I.txt",
  "b3b065f00691050331bc0266c03cea59f003c678e22b2194fe5bd18d1059e7a1"
 ],
 "C5502": [
  "cl1332_mtr_nuplan_118/primary_29a/env_29h/29i/step0_make.py",
  "8f27f32d8d310e70078496bb32bdccef1cedc63d99f8cd40c995ec89f6a9d0a8"
 ],
 "C5503": [
  "cl1332_mtr_nuplan_118/primary_29a/env_29h/29i/records/step0_make.txt",
  "b79d34010a4ea0be77f367945a1d9a14fb14b3f84c94ea942b155c1564bd9ae9"
 ],
 "C5504": [
  "cl131_post_seed2_tools/phase_b/ssh_log/12773_10.4.42.241/request.txt",
  "d6e0fe6b31ce97ec6914441d21b919531f4230cfc857709178db729912405b6b"
 ],
 "C5505": [
  "cl131_post_seed2_tools/phase_b/ssh_log/12773_10.4.42.241/stdout.txt",
  "f6b01f34de73cad9e8a8b2da30578779eab1a6675a738b147c0b9c3b8a576049"
 ],
 "C5506": [
  "cl131_post_seed2_tools/phase_b/ssh_log/12773_10.4.42.241/stderr.txt",
  "e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855"
 ],
 "C5507": [
  "cl131_post_seed2_tools/phase_b/ssh_log/12773_10.4.42.241/meta.json",
  "895773b0dc3f9ba2da0fce71f83ce6fbf433b7ab1b8790a24587037129b531da"
 ],
 "C5508": [
  "cl1332_mtr_nuplan_118/primary_29a/env_29h/29i/records/return_make.txt",
  "0f39beaf44ccf1c8087c2660016b84ae803daff36e611fe0b59cf06f9d03a3bd"
 ],
 "C5509": [
  "cl1332_mtr_nuplan_118/primary_29a/env_29h/29i/check_make.py",
  "df461f20bea01881848d458dd31865d5acf83fcf13ff8110e31a0c3a91d3567a"
 ],
 "C5510": [
  "cl1332_mtr_nuplan_118/primary_29a/env_29h/29i/records/check_make.txt",
  "207d3a86c16f9ec96f96a9c9c5662bb26c5c17662d1d03c4ba0033333f7f85fd"
 ],
 "C5511": [
  "cl131_post_seed2_tools/phase_b/ssh_log/12774_10.4.42.241/request.txt",
  "9e62ded4cd1c5ff6a35c6a90518d64d1d351ef4c1eac8a4f88783e802348a441"
 ],
 "C5512": [
  "cl131_post_seed2_tools/phase_b/ssh_log/12774_10.4.42.241/stdout.txt",
  "3103ec2c80254754bd377cfcb3edb41c848de36061537d92736a14254b064c5b"
 ],
 "C5513": [
  "cl131_post_seed2_tools/phase_b/ssh_log/12774_10.4.42.241/stderr.txt",
  "e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855"
 ],
 "C5514": [
  "cl131_post_seed2_tools/phase_b/ssh_log/12774_10.4.42.241/meta.json",
  "c508fd2bf2439bdad2067c07dcb8b168d60f341b2b6c3cfe143b8948a5754a3c"
 ],
 "C5515": [
  "cl1332_mtr_nuplan_118/primary_29a/env_29h/29i/records/return_measure.txt",
  "fef84286adc5877372c2912597e35a5caddaa989789428dec0b5c2770a12660d"
 ],
 "C4406": [
  "cl1332_mtr_nuplan_118/primary_29a/admin_29d/ADMIN06_29D.in.json",
  "0c41ca60f6986ca5ac20a2c48c64eb17913abc895096ce0a41030d09849f47a6"
 ],
 "C5046": [
  "cl1332_mtr_nuplan_118/exec/dev0607_gate26_pc01/prestart_admin_1228/admin_link.py",
  "0732e2979b63a59401441b77d971ed1c6f2417dd5493e6fb6579787f5f6ef649"
 ],
 "C4811": [
  "cl1332_mtr_nuplan_118/primary_29a/env_29h/parse_h.py",
  "a59483fb93a49cd89baad4aea0825158c3101b0cd84cb755a8030d0f6af59343"
 ],
 "C4816": [
  "cl1332_mtr_nuplan_118/primary_29a/env_29h/DELTA_AND_PORTS_P06_29H.txt",
  "0d47ca900911457a5d428d132737af6b94510e7996793d6a05ec145f45d9dbf9"
 ]
}
def sha(b):return hashlib.sha256(b).hexdigest()
with (W/'records/check_measure.txt').open('x',encoding='utf-8') as out:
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
    order=pair('C5500','C5501')
    me()
    pair('C4245','C4246')
    for k in ('C5503','C5510'):eq('prior '+k,lines(k)[-1],'RESULT: PASS')
    raw('C3895')
    def load(k):
        m=ModuleType(Path(pins[k][0]).stem)
        exec(compile(raw(k),pins[k][0],'exec',dont_inherit=True),m.__dict__)
        return m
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
    end,so,frame=evidence(12774,'C4230','C5510','C5515',5511,'10:21','11:00')
    first=json.loads(raw('C5507'))
    second=json.loads(raw('C5514'))
    eq('distinct sequential calls',first['n']==12773 and first['rc']==0 and first['end']<=second['start'],True)
    eq('first response reference',first['stdout_sha256'],pins['C5505'][1])
    made=json.loads(raw('C5505'))['verified']
    template=raw('C4807')
    req=load('C4810')
    cfg=req.review(template)
    route=cfg['branches']['disks']
    eq('pinned original receiver',cfg['bindings']['receive06.py'],pins['C4231'][1])
    receive=req.original(template,{'receive06.py':raw('C4231')},'receive06.py')
    eq('pinned admin template',cfg['bindings']['ADMIN06_29D.in.json'],pins['C4406'][1])
    eq('pinned admin',json.loads(raw('C4406'))['bindings']['admin_link.py'],pins['C5046'][1])
    admin=load('C5046')
    eq('canonical request frame',req.canonical(frame)==so,True)
    eq('fields',sorted(frame),sorted('template kind origin synthetic state code packet'.split()))
    eq('observed binding',(frame['kind'],frame['origin'],frame['template'],frame['synthetic'] is False,frame['state'],frame['code']),('disks','P06_29I_241_DISKS_118',sha(template),True,'OBSERVED',None))
    packet=frame['packet']
    eq('packet fields',sorted(packet),sorted('scope recipient kind origin body'.split()))
    eq('collector and scope',packet['recipient']==cfg['collector']==receive.RECEIVER and packet['scope']==cfg['scope']==receive.SCOPE and type(packet['scope']['seed']) is int,True)
    eq('kind origin match',all(packet[k]==frame[k] for k in ('kind','origin')),True)
    # Original structural verifier only. Do not issue a reference on behalf of the holder.
    checked=receive._disks(admin,route,packet['body'])
    eq('checked round count',len(checked['rounds']),2)
    eq('control volume from first response',checked['control_dev']==made['control2'][0],True)
    rows=checked['rounds']
    for i,row in enumerate(rows):
        eq('round '+str(i+1)+' verified roles',sorted(row['parents']),['evo','home'])
        for role,k in [('home','home1'),('evo','evo2')]:
            cell=row['parents'][role]
            eq(str(i+1)+' '+role+' volume from first response',cell['dev']==made[k][0],True)
            eq(str(i+1)+' '+role+' physical token syntax',admin.digest(cell['device_id']),True)
            eq(str(i+1)+' '+role+' capacity and sectors',cell['frsize']>0 and cell['bavail']>=0 and cell['sectors']>=0,True)
    eq('programmed interval',raw('C4230').count(b'interval_s=1, io=None'),1)
    eq('time advances',rows[1]['at_ns']>rows[0]['at_ns'],True)
    log('interval ns observed',rows[1]['at_ns']-rows[0]['at_ns'],'expected positive after original one second pause')
    eq('counter monotonic both',all(rows[0]['parents'][k]['sectors']<=rows[1]['parents'][k]['sectors'] for k in ('home','evo')),True)
    log('source collection and original disk fields checked; independent reference remains with coordinator; no layout, capacity reservation, or launch')
    me()
    log('RESULT: PASS')
print('P06 second raw receipt and original collector fields, independent reference separate')

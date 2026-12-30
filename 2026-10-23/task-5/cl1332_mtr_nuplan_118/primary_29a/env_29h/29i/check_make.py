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
 ]
}
def sha(b):return hashlib.sha256(b).hexdigest()
with (W/'records/check_make.txt').open('x',encoding='utf-8') as out:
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
    import os,ast
    from datetime import datetime,timezone,timedelta
    order=pair('C5500','C5501')
    me()
    pair('C4245','C4246')
    pair('C4431','C4432')
    eq('first authorization step',lines('C5503')[-1],'RESULT: PASS')
    eq('PC prior acceptance',lines('C4444')[-1],'RESULT: PASS')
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
    end,so,frame=evidence(12773,'C4430','C5503','C5508',5504,'10:21','11:00')
    eq('first frame keys',sorted(frame),sorted('origin state phase role level made verified'.split()))
    eq('first outcome',(frame['origin'],frame['state'],frame['phase'],frame['role'],frame['level'],frame['made']),('P06_29I_241_DIRS_118','CREATED','final','control',2,5))
    eq('integer counts',all(type(frame[x]) is int for x in ('level','made')),True)
    old=json.loads(raw('C4362'))['results']
    meta=json.loads(raw('C4360'))
    eq('anchors source',(meta['n'],meta['stdout_sha256']),(12771,pins['C4362'][1]))
    v=frame['verified']
    eq('identities by role',sorted(v),['control1','control2','evo1','evo2','home1'])
    known=[tuple(old[k]['anchor']) for k in ('home','evo','control')]
    for role,ident in v.items():
        eq(role+' new identity',type(ident) is list and len(ident)==2 and all(type(x) is int and x>0 for x in ident) and tuple(ident) not in known,True)
        eq(role+' device',ident[0]==old[role[:-1]]['anchor'][0],True)
    eq('unique',len({tuple(ident) for ident in v.values()}),5)
    eq('topology',v['home1'][0]==v['control2'][0]!=v['evo2'][0],True)
    log('first confirmed; second requires own original order and no change')
    for k in ('C4038','C4200','C3895','C4807','C4810','C4606','C4231','C4230'):raw(k)
    program=raw('C4230').decode('ascii')
    tree=ast.parse(program.split(" -c '\n",1)[1][:-2])
    obj=next(a.value for a in tree.body if isinstance(a,ast.Assign) and getattr(a.targets[0],'id',None)=='files')
    sources={ast.literal_eval(k):ast.literal_eval(n.func.value).encode('utf-8') for k,n in zip(obj.keys,obj.values)}
    eq('original measurement buffer',sorted(sources),sorted(['P06_ENV_29H.in.json','request_h_r2.py','disks06.py','receive06.py']))
    for k in ('C4807','C4810','C4606','C4231'):
        eq('buffer '+k,sha(sources[Path(pins[k][0]).name]),pins[k][1])
    eq('call and interval',program.count('request.collect_disks(')==1 and 'interval_s=1, io=None' in program and program.count("P06_29I_241_DISKS_118")==1,True)
    eq('T5',Path.cwd(),T)
    home=(T/pins['C3895'][0]).parent/'ssh_log'
    eq('channel open',home.is_dir() and os.access(home,os.R_OK|os.W_OK),True)
    names=[p.name for p in home.iterdir() if p.is_dir()]
    eq('first metadata name','12773_10.4.42.241' in names,True)
    eq('later 241 entries',[p for p in names if p.endswith('_10.4.42.241') and p.split('_')[0].isdigit() and int(p.split('_')[0])>12773],[])
    next_no=len(names)+1
    eq('next name unused',('%04d_10.4.42.241'%next_no) not in names,True)
    log('number from names only, next',next_no)
    eq('second occupied',any((W/'records'/f).exists() for f in ('return_measure.txt','check_measure.txt')),False)
    raw('C3895')
    raw('C4230')
    now=datetime.now(timezone(timedelta(hours=8)))
    log('PC Taipei',now.isoformat())
    eq('within r3',end<=now<datetime.fromisoformat('2026-12-29T11:00:00+08:00'),True)
    log('command',r'python -B cl131_post_seed2_tools\phase_b\ssh_log.py 10.4.42.241 --script cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\P06_DISKS_29I.sh --timeout 90')
    me()
    log('RESULT: PASS')
print('P06 first return and independent measurement prerequisite, PC only')

"""Offline PC check. No imports from either image, no code execution from the request."""
import ast
import base64
from datetime import datetime,timedelta
from hashlib import sha256
import json
from pathlib import Path
import sys
import zlib

REC=Path(__file__).resolve().parent/'records'
T5=Path.cwd()
PINS=[[8000,"cl_mainline_coord_resume_20261226/takeover/CLAIMS_P09_CG_OVERSIGHT_SW_29Q5_r2.txt","d05d9d6fcdf4f546b4cf439ff04ef0b6868516836b4e28377a321df457c457bd"],[8001,"cl_mainline_coord_resume_20261226/takeover/P09_CG_OVERSIGHT_SW_29Q5_r2.md","16072871468598a64eea6550c3b9bb99dcd0ea71d07630ab06401c10aaa0076b"],[7014,"cl_mainline_coord_resume_20261226/takeover/OWNER_1308_20261226.txt","e34f0cf9e8b47067a833482453165a66d11e18ac4a7a7d80835c97f396405a0c"],[7012,"cl635_skills_release_active/DISPATCH_CHECK_DISCIPLINE_v4.md","32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd"],[7013,"cl_mainline_operations_20261222/REVIEW_RELEASE_07.tsv","36fc431684cd438b7fb9f5c3fb77fdb5952229055c80b4f627df288c56577c6b"],[7234,"cl_mainline_coord_resume_20261226/takeover/ASK_P09_CG_DEV_ONLY_29O_r3.md","b6b497b739a36c5590b3367bf5b02e11d7f61c362e175054b46e03121ef3d370"],[7235,"cl_mainline_coord_resume_20261226/takeover/CLAIMS_ASK_P09_CG_DEV_ONLY_29O_r3.txt","ba334d55518e17a73c747e7acfc270852c80a5f33fb8d5ba9688a1f71af96d92"],[7693,"cl1331_wf_nuplan_142/primary_29a/host_29h/edge_29h/29i/29n/ready_n/next_n/cg_ready_o/joint_o/origin2/step_p/step_q/step_q2/step_q3/step_q4/sw01/HANDOFF_SW01.md","ba6aea5b50ad4e725fd14f463e5fbb363ccc0c19f06f5f700e5aab43a9a49d1b"],[7694,"cl1331_wf_nuplan_142/primary_29a/host_29h/edge_29h/29i/29n/ready_n/next_n/cg_ready_o/joint_o/origin2/step_p/step_q/step_q2/step_q3/step_q4/sw01/CLAIMS_HANDOFF_SW01.txt","dcd75fbffbbab0ef17054be4aeff8cfb455f7e0511e9afc40674e644d13a2da7"],[7757,"cl_mainline_coord_resume_20261226/p09_reader_29h/edge_29h/29i/29n/next_n/cg_ready_o/joint_o/origin2/landing_o/junction_o/step_p/group_source_p/step_q/step_q2/step_q3/step_q4/step_q5/HANDOFF_CL812_SW_Q5.md","8a0cd7152325337dd9a57cecdd0dadba181ba25cc06647ae4b7bbe209e558e37"],[7758,"cl_mainline_coord_resume_20261226/p09_reader_29h/edge_29h/29i/29n/next_n/cg_ready_o/joint_o/origin2/landing_o/junction_o/step_p/group_source_p/step_q/step_q2/step_q3/step_q4/step_q5/CLAIMS_HANDOFF_CL812_SW_Q5.txt","98ec4c2ef66515c4cfe6855bf063071c7af9ee4a553d0c4dff76e8f3e4b793a4"],[7755,"cl_mainline_coord_resume_20261226/p09_reader_29h/edge_29h/29i/29n/next_n/cg_ready_o/joint_o/origin2/landing_o/junction_o/step_p/group_source_p/step_q/step_q2/step_q3/step_q4/HANDOFF_INSTALL_CL812_Q4_r2.md","fd9d51deca61f7d84fa96861e2b7bc792d9ee73dde37d761c3e8d19f7fd46fbe"],[7756,"cl_mainline_coord_resume_20261226/p09_reader_29h/edge_29h/29i/29n/next_n/cg_ready_o/joint_o/origin2/landing_o/junction_o/step_p/group_source_p/step_q/step_q2/step_q3/step_q4/CLAIMS_HANDOFF_INSTALL_CL812_Q4_r2.txt","b31d98884f4862b4e6c2adac0efdfa1fa81c3263000ba235743a1d5c837e0c41"],[7677,"cl131_post_seed2_tools/phase_b/ssh_log/12863_10.4.42.241/meta.json","48ed97e81f6f5aacc22dd668ec5fcb5c44b0d8313de4144c6c8d2a0acd8a839e"],[7676,"cl131_post_seed2_tools/phase_b/ssh_log/12863_10.4.42.241/stdout.txt","077ce03045789ee410caed0ce90b1de54cb0240061635dc0822acdb314573a38"],[7678,"cl131_post_seed2_tools/phase_b/ssh_log/12863_10.4.42.241/stderr.txt","e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855"],[7759,"cl_mainline_coord_resume_20261226/p09_reader_29h/edge_29h/29i/29n/next_n/cg_ready_o/joint_o/origin2/landing_o/junction_o/step_p/group_source_p/step_q/step_q2/step_q3/step_q4/step_q5/install_oversight_once.sh","2e5e440cc215ab6c20de45c0e7efc36743a4fd6c9629d00ba093b567d0908f1e"],[7760,"cl_mainline_coord_resume_20261226/p09_reader_29h/edge_29h/29i/29n/next_n/cg_ready_o/joint_o/origin2/landing_o/junction_o/step_p/group_source_p/step_q/step_q2/step_q3/step_q4/step_q5/records/build5.txt","b96f79603f2953735e65761a522039bf425fd3cdbaac0175c9167ffe3cee0e41"],[7631,"cl1331_wf_nuplan_142/primary_29a/host_29h/edge_29h/29i/29n/ready_n/next_n/cg_ready_o/joint_o/origin2/step_p/step_q/step_q2/step_q3/host_q2.py","490ce7e6ba9679542de7213f4dc95694b3f414c7a2ff0d5c5a2e5ad8a14801e7"],[7189,"cl131_post_seed2_tools/phase_b/ssh_log.py","a921bbcccfaa8e6647291d72f8651666ff7786c9a075389d73f832d0a3abe3a2"],[8002,"cl131_post_seed2_tools/phase_b/ssh_log/12868_10.4.42.241/meta.json","798c0999d07937c58dcc15037a1af75177e8f279db3abb8b8be92559a35180e3"],[8003,"cl131_post_seed2_tools/phase_b/ssh_log/12868_10.4.42.241/stdout.txt","193075c968d7e5adfbdfbfadd7d0078296e4d743494d2f5a9c9d54a3d4033d88"],[8004,"cl131_post_seed2_tools/phase_b/ssh_log/12868_10.4.42.241/stderr.txt","e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855"],[8005,"cl131_post_seed2_tools/phase_b/ssh_log/12868_10.4.42.241/request.txt","3078d66b6313e74fe2cef1e1bbe96f03cc09379f23cc07cad4167e4cb6504acc"]]
def h(b):
    return sha256(b).hexdigest()
def test(name,observed,expected):
    print(name, 'observed', observed, 'expected', expected, flush=True)
    if type(observed) is not type(expected) or observed!=expected:
        raise ValueError(name)
def parse(b):
    def unique(rows):
        m=dict(rows)
        if len(rows)!=len(m):
            raise ValueError('duplicate key')
        return m
    return json.loads(b,object_pairs_hook=unique)
def require(name,value):
    test(name,value,True)

test('hash parameters',len(sys.argv)-1,3)
test('checker before',h(Path(__file__).read_bytes()),sys.argv[1])
for p,d in zip(['foreground.json','preflight.txt'],sys.argv[2:]):
    test(p,h((REC/p).read_bytes()),d)
pre=(REC/'preflight.txt').read_text(encoding='utf8')
fg=parse((REC/'foreground.json').read_bytes())
files={}
for k,p,d in PINS:
    files[k]=(T5/p).read_bytes()
    test('C%d '%k+Path(p).name,h(files[k]),d)
    if k<8002:
        require('presend C%d'%k,d+' T5\\'+str(Path(p)) in pre)
for doc,claims in [(8001,8000),(7234,7235),(7693,7694),(7755,7756),(7757,7758)]:
    rows=files[claims].decode('utf-8-sig').splitlines()
    require('filled C%d'%doc,'draft sha256 after fill: '+h(files[doc]) in rows)
    test('last C%d'%claims,rows[-1],'RESULT: PASS')
order=files[8001].decode('utf-8-sig').splitlines()
test('dispatch entries',[sum((' | '+mode+' | ') in l for l in order) for mode in ('sha','exec','plan')],[18,2,1])
print('C7700 C7701 are coordinator evidence. Not opened or counted as independent checks.')
command,=[s for s in files[7757].decode('utf-8-sig').splitlines() if s.startswith('python -B ')]
p=next(n for k,n,d in PINS if k==7759)
test('absolute command',command,'python -B cl131_post_seed2_tools/phase_b/ssh_log.py 10.4.42.241 --script "'+(T5/p).as_posix()+'" --timeout 600')
test('issued',fg['invocation'],command)
test('wrapper status',fg['result']['exit_code'],0)
script,local=files[7759],files[8005]
test('script length',len(script),40605)
require('local copy LF or CRLF only',local in (script,b'\r\n'.join(script.split(b'\n'))))
print('local request.txt lines',len(local.splitlines()),'CRLF pairs',local.count(b'\r\n'))
meta=parse(files[8002])
test('meta keys',sorted(meta),sorted('n host start end rc request_sha256 stdout_sha256 stderr_sha256'.split()))
for key,value in dict(n=12868,host='10.4.42.241',rc=0,request_sha256=h(script),
                      stdout_sha256=h(files[8003]),stderr_sha256=h(files[8004])).items():
    test('meta '+key,meta[key],value)
test('stderr bytes',len(files[8004]),0)
test('stdout lines',len(files[8003].splitlines()),1)
test('console',fg['result']['output'].splitlines(),[files[8003].decode('ascii').rstrip('\n'),'','[ssh_log] #12868 host=10.4.42.241 rc=0'])
test('last preceding number',max(int(x.split('_')[0]) for x in pre.splitlines() if x.endswith('_10.4.42.241') and x.split('_')[0].isdigit()),meta['n']-1)
start,end=[datetime.fromisoformat(meta[q]) for q in ('start','end')]
print('times from wrapper',start,end)
text=pre.splitlines()[0]
whole,frac_offset=text.split('.')
frac,offset=frac_offset.split('+')
require('PC clock has seven decimal places',len(frac)==7 and frac.isdigit())
base=datetime.fromisoformat(whole+'+'+offset)
gap=start-base
ticks=((gap.days*86400+gap.seconds)*1000000+gap.microseconds)*10-int(frac)
require('after step 0 and in issue hour',0<=ticks and start<=end and ticks<3600*10000000)
require('within script timeout',end-start<=timedelta(seconds=600))
prior=parse(files[7677])
host=parse(files[7676])
test('SW01', (prior['n'],prior['host'],prior['rc'],prior['stdout_sha256'],prior['stderr_sha256'],len(files[7678])),
     (12863,meta['host'],0,h(files[7676]),h(b''),0))
test('first installation', [host[k] for k in ('status','root','code','host','uid','packages','count','logical_bytes')],
     ['SOFTWARE_ONLY',[2065,36447877],[2065,36447878],'newslab-server-241',1000090,166,21,170393])
lines=script.decode('utf8').splitlines()
test('first command',lines[2],'nvidia-smi --query-gpu=index --format=csv,noheader,nounits >/dev/null')
values={s.split('=',1)[0]:ast.literal_eval(s.split('=',1)[1]) for s in lines[4:9]}
images={name:base64.b64decode(v,validate=True) for name,v in parse(zlib.decompress(base64.b64decode(values['PACK'],validate=True))).items()}
test('pack names',sorted(images),sorted(['host_q2.py','routes_q3.py','install_independent_q4.py','MANIFEST_Q2.json',
     'MODULES_Q2.sha256','local29p.py','linux_q.py','bounded_q.py','live_q2.py']))
for name,b in images.items():
    test('packed '+name,h(b),values['PINS'][name])
test('host_q2',h(images['host_q2.py']),h(files[7631]))
test('prior receipt',values['RECEIPT'],files[7676])
test('prior receipt pin',values['EXPECTED'],h(files[7676]))
test('host index',h(images['MANIFEST_Q2.json']),host['manifest'])
host_files={n:d for n,size,d in parse(images['MANIFEST_Q2.json'])['modules']}
test('host size',len(host_files),20)
peer_image=images['MODULES_Q2.sha256']
peer={n:d for d,n in [x.split() for x in peer_image.decode('ascii').splitlines()]}
test('oversight size',len(peer),20)
four=['local29p.py','bounded_q.py','linux_q.py','live_q2.py']
five=['MODULES_Q2.sha256']+four
test('new software bytes',[len(images[n]) for n in five],[1599,9665,3123,8383,8445])
test('logical bytes',sum(len(images[n]) for n in five),31215)
for n in four:
    test('oversight '+n,h(images[n]),peer[n])
require('same name different roles',peer['live_q2.py']!=host_files['live_q2.py'])
shared=sorted(set(peer)-set(four))
test('common modules',len(shared),16)
for n in shared:
    test('shared '+n,peer[n],host_files[n])
receipt=parse(files[8003])
dev,ino,uid=receipt['identity']
test('root device',dev,host['root'][0])
test('software owner',uid,host['uid'])
require('new inode',type(ino) is int and ino>0 and ino not in (host['code'][1],host['root'][1]))
print('observed identity',receipt['identity'],'expected host device, distinct inode, installer UID')
expected=dict(addition={n:h(images[n]) for n in five},alias='cl812_live_q2',host=host['manifest'],
    host_receipt=h(files[7676]),identity=[dev,ino,uid],kind='CL812_SOFTWARE_ONLY',
    manifest=h(peer_image),roots=list(values['APPROVED']),shared=shared)
for k,v in expected.items():
    test('frame '+k,receipt[k],v)
test('canonical receipt', h(files[8003]), h((json.dumps(expected,sort_keys=True,separators=(',',':'))+'\n').encode('ascii')))
test('checker after',h(Path(__file__).read_bytes()),sys.argv[1])
print('PASS SW02 #12868. Administrative bytes only. No independent host verify or experiment.')

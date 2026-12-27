"""PC only, original grants, matching administrative calls only. Do not open any research input."""
from pathlib import Path
import re,hashlib,json
from datetime import datetime
def verify(key,actual,expected):
    print(key,'observed',actual,'expected',expected,flush=True)
    if actual!=expected: raise ValueError(key)
def sha(b): return hashlib.sha256(b).hexdigest()
def read(pair):
    path,h=pair
    b=Path(path).read_bytes()
    verify(path,sha(b),h)
    return b
paths={"C01":["cl_mainline_coord_resume_20261226\\takeover\\DISPATCH_WOMD_241_PRELABEL_20261226.md","8fedaf1fc4ecc02953b558450d08be82ff0f79f88db98b19ca9563a1cf4eb53c"],"C02":["cl_mainline_coord_resume_20261226\\takeover\\CLAIMS_DISPATCH_WOMD_241_PRELABEL_20261226.txt","97af05c1cfe5394d121a771fce7886862f2f34cff996764dbefc02ea7ac5905c"],"C03":["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\run1_1226_pc\\records\\pre_admin.txt","2b43227d5892cc0bed24a25d9d404accb69b550035af4b12c27084f3903ded2d"],"C04":["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\run1_1226_pc\\records\\base12691.txt","32b4847e8fa8c685b707db17d50e34019ada2580c0aef0cc4f761ad1f7f1895a"],"C10":["cl131_post_seed2_tools\\phase_b\\ssh_log\\12690_10.4.42.241\\meta.json","25baf8be30de12c923f5ab65d968872e2ee0507c7ac08ff850a625c34e8a4798"],"C11":["cl131_post_seed2_tools\\phase_b\\ssh_log\\12690_10.4.42.241\\stdout.txt","cdaac7c92639a37448edcd76455051df25efc6afb7c1f94ef177ef1861015dc4"],"C12":["cl131_post_seed2_tools\\phase_b\\ssh_log\\12691_10.4.42.241\\meta.json","5177fee675f195e6b4bec13b4f07bcc95a0dbdffd23a3e6655d369bca7977c43"],"C13":["cl131_post_seed2_tools\\phase_b\\ssh_log\\12691_10.4.42.241\\stdout.txt","f5ea4c0c0a99e6b4870f48433c43ec9a78afb503fee48b16927f9b2343d924df"],"C14":["cl131_post_seed2_tools\\phase_b\\ssh_log\\12692_10.4.42.241\\meta.json","335a5651c45f9628b9eaf05b04df4fae47418efcfa54b3c7e4996d753b746d48"],"C15":["cl131_post_seed2_tools\\phase_b\\ssh_log\\12692_10.4.42.241\\stdout.txt","2d644fd0d7c59c02362619838885bdda4c9874b7957929957eeda5ace5580d32"],"C16":["cl131_post_seed2_tools\\phase_b\\ssh_log\\12693_10.4.42.241\\meta.json","44b278094c76ed0cae3e57b5ed97912584ecd26a90a3ac0ff4f675dbe9d69777"],"C17":["cl131_post_seed2_tools\\phase_b\\ssh_log\\12693_10.4.42.241\\stdout.txt","d3579f241c49d062205f6771127901628434629fb7eb40564155c6fd177c197d"],"C18":["cl131_post_seed2_tools\\phase_b\\ssh_log\\12694_10.4.42.241\\meta.json","c1748c93a8a43d91a17f1e864f464bb93083f862a6914d42c795fd98b40026cf"],"C19":["cl131_post_seed2_tools\\phase_b\\ssh_log\\12694_10.4.42.241\\stdout.txt","7e17ef6eb72de532d92d06c7a947b5f86a9137d55dc1fe57625e76562ff651b4"],"C20":["cl131_post_seed2_tools\\phase_b\\ssh_log\\12695_10.4.42.241\\meta.json","1a3aed9de0f429dbcba9bb5078cd0a139342ab97930bfb42769b5bbd43bee612"],"C21":["cl131_post_seed2_tools\\phase_b\\ssh_log\\12695_10.4.42.241\\stdout.txt","d56f9d6421ad85b0a72e39f67943c3d5107fe7d5267a5f179678a1f62c5524e0"]}
cmds=[["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\pc_prep_1226_b\\admin241.sh","b95a92b251e1dd83cb2602b0281c77a6b6cf0602819f41184e83c39a0b66bc99"],["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\run1_1226_pc\\shards.sh","fbbf78e4df21334efeb6adfe65211a2f5aa4e584b2258ba46b16b7edc9f9c74c"],["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\run1_1226_pc\\check.sh","d4156eb7ced0e730e43e4a3be00efc32658b6150d75872986e6ea17f97c0784c"],["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\run1_1226_pc\\receipt_check.sh","7c14c0d554f76f470a0d8dce0be74f452313442199a21eee72034341f67463b4"],["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\run1_1226_pc\\prelabel.sh","073c7add0d7f42ab794fdb96438d614458c53e2eb39034a5674e92f3bfc2496b"],["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\run1_1226_pc\\started.sh","ff8f20cdf105aac36e83923c373735842c9d4fa7b4260f1f6c07d26ffa344930"]]
rel='c03926121d22c94164fa4a17975b1982fde2dbefec9bd0f6593d9dd0c54f30c9'
def get(i): return read(paths['C%02d'%i])
ap=get(1)
rec=get(2).decode('utf8')
verify('release dispatch in receipt',sha(ap) in rec and rec.rstrip().endswith('RESULT: PASS'),True)
for (file,h) in cmds:
    verify(file+' in grant',h in ap.decode('utf8'),True)
verify('release hash',sha(read(["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\run1_1226_pc\\RELEASE.json","c03926121d22c94164fa4a17975b1982fde2dbefec9bd0f6593d9dd0c54f30c9"])),rel)
out=[]
previous=None
for k,command in enumerate(cmds):
    n=12690+k
    path=Path(paths['C'+str(10+2*k)][0]).parent
    m=json.loads(get(10+2*k))
    o=get(11+2*k)
    er=(path/'stderr.txt').read_bytes()
    req=(path/'request.txt').read_bytes().replace(b'\r\n',b'\n')
    verify('call,host,rc,errlen',[m['n'],m['host'],m['rc'],len(er)],[n,'10.4.42.241',0,0])
    verify('request '+str(n),(sha(req),m['request_sha256'],sha(read(command))),(command[1],)*3)
    verify('streams '+str(n),(sha(o),sha(er)),(m['stdout_sha256'],m['stderr_sha256']))
    a,b=[datetime.fromisoformat(m[f]) for f in ('start','end')]
    print('times',a,b)
    verify('sequence',a<=b and (previous is None or previous<=a),True)
    previous=b
    out.append(o.decode('utf8').splitlines())
a='\n'.join(out[0])
for v in ('root absent','parent.txt absent','RELEASE.json exists -rw------- 1000090','same_uid_run_count 0 expected 0','same_uid_run_pgrep_absent observed 1 expected 1','swap_delta_pages {\'pswpin\': 0, \'pswpout\': 0}'):
    verify(v, a.splitlines().count(v) if not v.startswith('swap') else a.count(v),1)
cores=[9,10,12,13,14,19,20,23]
verify('idle CPUs',[int(x) for x in re.findall(r'^cpu(\d+) idle% iowait% 100\.0 0\.0$',a,re.M)],cores)
for k,vs,low in (('disk',re.findall(r'available_bytes (\d+)',a),20000000000),('memory',re.findall(r"'MemAvailable:': (\d+)",a),24000000000)):
    print(k,vs,'min',low)
    verify(k+' samples',len(vs)==2 and min(map(int,vs))>=low,True)
for x in out[0]:
    if 'read_Bps' in x:print(x)
get(3)
t=json.loads(out[1][-1])
verify('shard kind',[t['release'],t['kind']],[rel,'stat_only_v1'])
seeds=[20261006,20261007,20261008]
verify('all keys',sorted(t['by_arm']),sorted(str(x)+'_'+arm for x in seeds for arm in ('F','C','O','O_CERT')))
base=get(4).decode('utf8').splitlines()
for key,v in t['by_arm'].items():
    verify(key+' '+str(v),v[0]==5858 and v[1]>0 and sum(('%s %s observed %s expected '%(t['at_ns'],key,v)) in line for line in base)==1,True)
for j,x in enumerate(('tmux submitted only; require parent.txt evidence check ','check accepted rc 0 ','tmux submitted only; require parent.txt evidence prelabel '),2):
    verify('submit/check',out[j][1:],[x+rel])
lines=out[5][1:]
verify('lines',len(lines),6)
parents=set()
children=set()
for i,s in enumerate(seeds):
    stamps=[]
    for offset,role in enumerate(('parent','child')):
        seed,stamp,tag,pid,cpus=lines[i*2+offset].split(' ',4)
        verify('process '+pid,[seed,tag,int(pid)>1,json.loads(cpus)],['prelabel_'+str(s),role,True,cores])
        stamps.append(datetime.strptime(stamp,'%Y-%m-%dT%H:%M:%S%z'))
        (parents if offset==0 else children).add(pid)
    print('start time',s,stamps[0])
    verify('consistent start times at inspection',stamps[0]==stamps[1] and stamps[0]<=previous,True)
print('parent',sorted(parents),'children',sorted(children))
verify('one parent three distinct children',[len(parents),len(children),len(parents&children)],[1,3,0])
print('PRELABEL START VERIFIED ONLY. No event after #12695 inferred.')

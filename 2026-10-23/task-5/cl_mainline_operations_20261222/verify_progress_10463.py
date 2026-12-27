"""Only named administrative files already acquired. Never access result data."""
from pathlib import Path
import hashlib,json,datetime,re
base=Path(__file__).resolve().parents[1]
sources=[["cl131_post_seed2_tools/phase_b/ssh_log/10448_10.4.42.241/meta.json","8580eee5f21dfec1c1c14f374abc4398f6a8ab96e3b4f73042528e872c7fc9f4"],["cl131_post_seed2_tools/phase_b/ssh_log/10448_10.4.42.241/stdout.txt","55abf5c9cb1c2813cd92fb9b71f13c6ec9b9461de310d4bbe0907f88347d2ad0"],["cl131_post_seed2_tools/phase_b/ssh_log/10454_10.4.42.241/meta.json","b7255bcfed2518ac82b9a18d520045704606687f5373f99f4ac64302ab294787"],["cl131_post_seed2_tools/phase_b/ssh_log/10454_10.4.42.241/stdout.txt","d0c789f68aa4ca6de9f44cd4db106ec6a418e810e2730ed2cbcd7ab00dcad83b"],["cl131_post_seed2_tools/phase_b/ssh_log/10459_10.4.42.241/meta.json","ee359127b17d08bc88fac9fd084cb7e8d54916b7c8859b481f067a8582f39fa8"],["cl131_post_seed2_tools/phase_b/ssh_log/10459_10.4.42.241/stdout.txt","fd2afaf1e5244ad342c9b1c95c18651784a0d9f98281a906759aeff075277b12"],["cl131_post_seed2_tools/phase_b/ssh_log/10460_10.4.42.241/meta.json","09e1335e10f9477bee0a6ff82fdccccf21de07db2f3462fd9bc94c5e857b06b6"],["cl131_post_seed2_tools/phase_b/ssh_log/10460_10.4.42.241/stdout.txt","012c40587bab1546d1a4a3a47d09931e42a32fcf9600857114a77a159b4de9f0"],["cl131_post_seed2_tools/phase_b/ssh_log/10461_10.4.42.241/meta.json","0555d832362d19b432ee0a59264991de2b8858d315b816679b387836e0a3dc5e"],["cl131_post_seed2_tools/phase_b/ssh_log/10461_10.4.42.241/stdout.txt","19addc4d0dfce7d088f55aa5ecdc054f479a78b52f4e7f8367a7adb0f2f4bde5"],["cl131_post_seed2_tools/phase_b/ssh_log/10462_10.4.42.241/meta.json","9597fede96f1e946f2517a3a54a8e1d3cf23eb168ab76fcb91f79cfe07bfa1e3"],["cl131_post_seed2_tools/phase_b/ssh_log/10462_10.4.42.241/stdout.txt","8b87760904c6306675795fec2d13cf7cbbd46b5c45030fed2867289eaa12a573"],["cl131_post_seed2_tools/phase_b/ssh_log/10463_10.4.42.241/meta.json","888e83a66f7cd080bcfb4bd25c1908915014c7eb6fbb337405ec2c6ced728d5d"],["cl131_post_seed2_tools/phase_b/ssh_log/10463_10.4.42.241/stdout.txt","8dc32d354cd345769a9414b47205cf39005a5ab5a2442cf5bca54d51601d23eb"],["cl1330_keyan10/ndp/s5_staged/E9-S5-125705-a01-r3/release_T1.json","18c262c3ec43f5e5b1dff3910ebd9ef8fc36619ae49bf322a92b108f506d27ed"],["cl1330_keyan10/ndp/s5_staged/E9-S5-125705-a01-r3/release_T1_evidence.json","9c45790c468eaa94413a5cf2a9a186b56fb6c0b2563b901a7806c7466219ca0d"],["cl1330_keyan10/ndp/s5_staged/code/s5_buckets_pc.py","3a01e7adbecc5a8c753ace14512959ac2c7e3961b17031257979bc794f69befe"],["cl1330_keyan10/ndp/s5_staged/code/first_bucket.py","883d81647a31617902ec5223dfb04b499f16968ce76dbde25602484b795b7ec9"],["cl1330_keyan10/ndp/s5_staged/code/lane.py","8233c5f12419e99cc61910d28a7bc43e42f3d812c88a194f12ec6661b4dc60c3"],["cl829_mtr_formal_training_entry/exec/cl1330_mt/link08prod/phaseC08_1400.out","37cc062975bc89ca8795783a485287acc361d5e06cc860361658657aea338754"],["cl829_mtr_formal_training_entry/exec/cl1330_mt/link08prod/phaseC08_1400.status","9351f9143cdd86856c6c3f8b62bc65626772b71dedc5fbb2bf226253c0172285"]]
def sha(b):return hashlib.sha256(b).hexdigest()
def require(observed,expected,what):
    if observed!=expected:raise RuntimeError(what)
    print(what,'expect',expected,'observed',observed)
buf=[]
for i,(path,h) in enumerate(sources):
    b=(base/path).read_bytes()
    require(sha(b),h,path)
    buf.append(b)
read={}
for i,n in enumerate([10448,10454,10459,10460,10461,10462,10463]):
    m=json.loads(buf[2*i]);o=buf[2*i+1]
    require([m['host'],m['n'],m['rc'],m['stdout_sha256']==sha(o),m['stderr_sha256']==sha(b'')],['10.4.42.241',n,2 if n==10462 else 0,True,True],str(n))
    read[n]=[json.loads(x) for x in o.splitlines() if x.strip()]
a,b=read[10454],read[10459]
p,r=read[10460][0],read[10463][0]
require((a[0]['context'],b[0]['context'],p['context']),(r['context'],)*3,'context')
require([p['sha256'],p['file'],p['grant']],[sha(buf[14]),'release_T1.json',r['grant_sha']],'release')
c=r['last_capacity']
require([p['placed_ns']<c['at_ns'],c['returns']['release_T1.json'],c['file']],[True,p['sha256'],'capacity_001453.json'],'adoption')
require((r['state'],r['exits']),('no_outer_exit_yet',{}),'outer state')
done=[]
for k in ('1','2','3'):
    prev,now=(z[-1]['processes'][k] for z in (a,b))
    require([now[t]==prev[t] for t in ('pid','tick','ppid')]+[now['confirmed'],now['cpu_ticks']>prev['cpu_ticks'],now['pid']==r['latest'][k]['pid']],[True]*6,'pid/tick and increment '+k)
    print('delta CPU seconds',k,(now['cpu_ticks']-prev['cpu_ticks'])/b[-1]['hz'])
    seq=[tuple(m['group']) for m in b[0]['marks'][k]]+[tuple(r['latest'][k]['group'])]
    groups=list(dict.fromkeys(seq))
    require(groups[-1],seq[-1],'order '+k)
    j=int(k)
    expected=[(j,'P0',0,0)]+[(j,'P1',v,0) for v in range(1,5)]+[(j,'P2',v,0) for v in range(1,(4 if j==1 else 2))]
    require(groups,expected,'observed groups '+k)
    done.append(len(groups)-1)
print('ordered in-memory minimum',done,sum(done),'no packet certified')
w=read[10461][0]; u=read[10462][0]
require((w['status'],all(w[k]==read[10448][0][k] for k in ('access','issue','order','placement','spent','began'))),('STARTED',True),'status only')
require((u['status'],u['same_chain'],len(u['observed_ns'])),('UNKNOWN',False,1),'activity unresolved')
require(json.loads(buf[20])[-1],0,'139 exit')
require(re.findall(rb'COUNT certificate (\d+) (\d+)',buf[19]),[(b'3637',b'2030434')],'08 C cumulative')
print('PASS observations limited to named files')

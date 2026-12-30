from pathlib import Path
from hashlib import sha256
import sys,json,re,ast
def sha(b): return sha256(b).hexdigest()
def check(key,actual,expected):
    print(key, 'observed',actual,'expected',expected,flush=True)
    if type(actual)!=type(expected) or actual!=expected:raise SystemExit(1)
script=Path(__file__)
check("self",sha(script.read_bytes()),sys.argv[1])
pins={"12":["cl_mainline_coord_resume_20261226\\takeover\\records\\owner_28am_wf.json","9a91403f4eb2e29273e17b21f800f2e1b7eae632bdf272d47a2ea527ff77fcb1"],"22":["cl_mainline_coord_resume_20261226\\takeover\\WF241_RECOVERY_PREREQUISITE_AM28.md","0d72bfb3a83f1b5e41aa2ae27930c138a8cea5e500e948e0d8d158ebf4fc9db4"],"23":["cl_mainline_coord_resume_20261226\\takeover\\CLAIMS_WF241_RECOVERY_PREREQUISITE_AM28.txt","ee11cff4f8ec1b7f2392d18515e8582fac2a341189b913700c31d3884d09bc75"],"40":["cl131_post_seed2_tools\\phase_b\\ssh_log\\12756_10.4.42.241\\meta.json","9c1e885346112869e4c241b70ad242c04e41df4a77f0be2a34af01fd1f337289"],"41":["cl131_post_seed2_tools\\phase_b\\ssh_log\\12756_10.4.42.241\\request.txt","50c6dc104d474a14ab597bd3274c5e0ad127c456a20f84b10e898780fca5da57"],"42":["cl131_post_seed2_tools\\phase_b\\ssh_log\\12756_10.4.42.241\\stdout.txt","e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855"],"43":["cl131_post_seed2_tools\\phase_b\\ssh_log\\12756_10.4.42.241\\stderr.txt","e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855"],"50":["cl_mainline_coord_resume_20261226\\takeover\\WF241_IDENTITY_AFTER_RESTORE_AM28_r2.md","1b07ed8c3a9e50dc5e415c3cde3d195b6ce686ebc343ac7fd2c8963f46eb2438"],"51":["cl_mainline_coord_resume_20261226\\takeover\\CLAIMS_WF241_IDENTITY_AFTER_RESTORE_AM28_r2.txt","acd4fd80d80a277950a132c3698aea44599f1ac59d4937a057e890a70c1883df"],"56":["cl1328_wf_origin\\evidence_link_pc_1228\\once28\\HANDOFF_WF241_IDENTITY_AM28_r2.md","c10d19e711a6991cc620424ad839c605bf6c5f36f2f4e8b26258a418286c19f8"],"57":["cl1328_wf_origin\\evidence_link_pc_1228\\once28\\CLAIMS_HANDOFF_WF241_IDENTITY_AM28_r2.txt","b57f757b6d06c9221469f038ab37064c7d1d71bfcbc0afa38f3ed3b9045c63f7"],"58":["cl1328_wf_origin\\evidence_link_pc_1228\\once28\\records\\identity_live_am28_r2.txt","340d9d479966d5b13c5c598d0ee6b09b84b9d78b705a0385f17670790ad64ffe"],"1925":["cl131_post_seed2_tools\\phase_b\\ssh_log.py","a921bbcccfaa8e6647291d72f8651666ff7786c9a075389d73f832d0a3abe3a2"],"3187":["cl1328_wf_origin\\evidence_link_pc_1228\\once28\\admin_once.sh","600d584fde48b2378b70ff16a5f892e81bebf3a963129b0ad21a7376866f3622"],"3210":["cl1328_wf_origin\\evidence_link_pc_1228\\once28\\pc_receipt.py","0cf4a85196fafa0435d27a66555fb334903d9c78400192fc679fab6b017c8728"]}
def read(k):
    p,h=pins[str(k)]
    b=Path(p).read_bytes()
    check("C"+str(k),sha(b),h)
    return b.decode("utf-8-sig").replace("\r\n","\n")
v={int(k):read(k) for k in pins}
for k in (22,50,56):
    rc=v[k+1].splitlines()
    check('gate '+str(k),[rc[1],rc[-2],rc[-1]],['draft sha256 after fill: '+pins[str(k)][1],'flags: 0','RESULT: PASS'])
    check('matches',len([s for s in rc if s.endswith('| MATCH')]),{22:18,50:32,56:37}[k])
m=json.loads(v[40])
check('connection',[m['n'],m['host'],m['rc'],v[41],v[42],v[43]],[12756,'10.4.42.241',0,'nvidia-smi --help >/dev/null','',''])
for k,j in enumerate(['request_sha256','stdout_sha256','stderr_sha256'],41):check(j,m[j],pins[str(k)][1])
for cid,k in [(10,3187),(11,3210),(24,50),(30,58)]:
    [r]=[s for s in v[56].splitlines() if s.startswith('C'+str(cid)+' | ')]
    check('operator linkage '+str(cid),r.split(' | ')[-1],pins[str(k)][1])
l=v[58].splitlines()
check('once',len([s for s in l if s.startswith('single launch ')]),1)
check('end',l[-1].split()[:2],['IDENTITY_STATUS_ONLY','12757'])
check('wrapper','wrapper exit expected 0 observed 0' in l,True)
check('ssh',[x.split()[-1] for x in l if x.startswith('slot 12757 ')],['0'])
for k in ['06','07','08']:
    [line]=[s for s in l if s.startswith(k+' ')]
    row=ast.literal_eval(line[3:])
    check(k+' registration', [row[j] for j in ['install','scope','operator','handler_relation','parent_wait','plan_registration','five_steps','seed_commit']]+row['recorded_members'], ['LINKED']*11)
    check(k+' limits',[row[j] for j in ['receiver_pin','loaded_receiver','independent_history','overall','present_files']],['RECORDED','UNPROVEN','UNPROVEN','UNPROVEN','NOT_CHECKED'])
check('post',sha(script.read_bytes()),sys.argv[1])

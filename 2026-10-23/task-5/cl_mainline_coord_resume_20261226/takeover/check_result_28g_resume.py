from pathlib import Path
from hashlib import sha256
import sys,json,re,ast
def sha(b): return sha256(b).hexdigest()
def check(key,actual,expected):
    print(key, 'observed',actual,'expected',expected,flush=True)
    if type(actual)!=type(expected) or actual!=expected:raise SystemExit(1)
script=Path(__file__)
check("self",sha(script.read_bytes()),sys.argv[1])
pins={
  "863": [
    "cl131_post_seed2_tools\\phase_b\\ssh_log.py",
    "a921bbcccfaa8e6647291d72f8651666ff7786c9a075389d73f832d0a3abe3a2"
  ],
  "889": [
    "cl1329_keyan11/four_tables_28g/request28g_wf.sh",
    "ed624d5a3ee9d2f41eeb8ca81381bb455e0c2779811f2c5d72648e955a71f13f"
  ],
  "925": [
    "cl1329_keyan11/four_tables_28g/records/claimed_g.json",
    "f8091c79c9f79dd052dbd21103e660b062b08124744cf15d06f80535c8a2268e"
  ],
  "927": [
    "cl131_post_seed2_tools/phase_b/ssh_log/12758_10.4.42.241/meta.json",
    "370a907cf84e21b12ac8c57f5225f08daa6ca2a29c5ba6b439c660c35b9dea27"
  ],
  "951": [
    "cl1329_keyan11/four_tables_28g/receive_g_resume.py",
    "4b87472ca75ec011312514c447cc05a7270909b10f9f9574d8b8d590a6443d01"
  ],
  "986": [
    "cl_mainline_coord_resume_20261226\\takeover\\RESUME_WOMD_THREE_ORIGINAL_28G_r2.md",
    "fec0de2f079b415c2fc307a1f44f5ff7cf5676330499eaa21a62ca2504c890c0"
  ],
  "987": [
    "cl_mainline_coord_resume_20261226\\takeover\\CLAIMS_RESUME_WOMD_THREE_ORIGINAL_28G_r2.txt",
    "d14a004b466cdcbe9a7e1cb59a093113720730a408457ade4addb910ae68766c"
  ],
  "991": [
    "cl1329_keyan11/four_tables_28g/records/resume01_before.txt",
    "84a6a3462c89a7b1bf1694558bf6fb28f4c49c2e87798cd3580076ed99ff6626"
  ],
  "992": [
    "cl1329_keyan11/four_tables_28g/records/claimed_g_resume.json",
    "f8091c79c9f79dd052dbd21103e660b062b08124744cf15d06f80535c8a2268e"
  ],
  "993": [
    "cl131_post_seed2_tools/phase_b/ssh_log/12762_10.4.42.241/request.txt",
    "6f62a00953064ffa9feb3e610a2752019f66b2640620b4182f60009265073922"
  ],
  "995": [
    "cl_mainline_coord_resume_20261226\\takeover\\records\\check_intake_28g_resume.txt",
    "a93f0c4365e1e45202d1e7ebc90359730c111ece1baeee2d277f6666aee234e5"
  ]
}
v={}
for k,(file,h) in pins.items():
    data=Path(file).read_bytes()
    check("C"+k,sha(data),h)
    v[int(k)]=data.decode('utf-8-sig').replace('\r\n','\n')
def pair(i):
    lines=v[i+1].strip().splitlines()
    check('filled C'+str(i),lines[1],'draft sha256 after fill: '+pins[str(i)][1])
    check('pass C'+str(i),lines[-1],'RESULT: PASS')


from datetime import datetime,timedelta
pair(986)
def strict(keys):
    d=dict(keys)
    check('unique',len(d),len(keys))
    return d
def raw(where):
    s=where.lstat()
    check(str(where.name)+' ordinary',where.is_file() and not where.is_symlink() and s.st_nlink==1,True)
    b=where.read_bytes()
    check(str(where.name)+' stable',[(x.st_size,x.st_mtime_ns,x.st_ino) for x in [where.lstat()]],[(s.st_size,s.st_mtime_ns,s.st_ino)])
    print(where.name,'sha256',sha(b),'bytes',len(b))
    return b
loc=Path(pins['992'][0]).parent
base=Path(pins["993"][0]).parent
check('dir',base.name,'12762_10.4.42.241')
check('claim',json.loads(v[992]),dict(order='W28G-01',sha=pins["889"][1]))
check('previous',json.loads(v[927])['rc'],255)
check('same request',v[889]==v[993],True)
m=json.loads(raw(base/'meta.json'),object_pairs_hook=strict)
check('meta fields',sorted(m),sorted('n host start request_sha256 end rc stdout_sha256 stderr_sha256'.split()))
check('ordinal',m['n'],12762)
check('host',m['host'],'10.4.42.241')
check('request',m['request_sha256'],pins['889'][1])
start,end=map(datetime.fromisoformat,[m['start'],m['end']])
mark=datetime.strptime(re.search(r'台北 (\d{4}-\d\d-\d\d \d\d:\d\d)',v[986])[1]+' +0800','%Y-%m-%d %H:%M %z')
print('time',start.isoformat(),end.isoformat(),(end-start).total_seconds())
check('intake',mark<=start<mark+timedelta(hours=1) and start<=end,True)
so=raw(base/'stdout.txt')
se=raw(base/'stderr.txt')
check('stdout sha',sha(so),m["stdout_sha256"])
check('stderr sha',sha(se),m["stderr_sha256"])
check('original receipt absent',(loc/'admin_g.json').exists(),False)
receipt=loc/'admin_g_resume.json'
tags={b'W28G-01 OVERALL OK EXTRA STORED\n':'STORED',b'W28G-01 OVERALL OK EXTRA MISSING\n':'MISSING'}
print('SSH EXIT observed',m['rc'],'expected for release 0')
print('stream interpreted',tags.get(so,'HOLD' if so==b'W28G-01 HOLD\n' else 'other'), 'expected for release STORED or MISSING')
if type(m['rc'])==int and m['rc']==0 and not se and so in tags:
    adm=json.loads(raw(receipt),object_pairs_hook=strict)
    expected=dict(order='W28G-01',n=12762,host=m['host'],request=pins['889'][1],rc=0,start=m['start'],end=m['end'],overall='IN_DOMAIN_READBACK',additional=tags[so])
    check('admin',json.dumps(adm,sort_keys=True),json.dumps(expected,sort_keys=True))
    print('CATEGORY OVERALL_READ_BACK',tags[so])
else:
    check('no erroneous acceptance',receipt.exists(),False)
    print('CATEGORY NOT ACCEPTED')
check('post',sha(script.read_bytes()),sys.argv[1])

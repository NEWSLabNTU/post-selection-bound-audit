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
  "892": [
    "cl1329_keyan11/four_tables_28g/receive_g_wf.py",
    "7751cfdddcf987722d6fc65337698d58c2abdeba03036823f3cf27c3b65cd695"
  ],
  "917": [
    "cl_mainline_coord_resume_20261226\\takeover\\RUN_WOMD_THREE_ORIGINAL_28G_r3.md",
    "9356a023383a3d2b392ca0d15c7e33335fb79ef1be700d4b80e016d02f24a94c"
  ],
  "918": [
    "cl_mainline_coord_resume_20261226\\takeover\\CLAIMS_RUN_WOMD_THREE_ORIGINAL_28G_r3.txt",
    "8ec235829a69233cd5dcb844dec01ee3397200b55b3b017622fa096e3cefc8e4"
  ],
  "922": [
    "cl_mainline_coord_resume_20261226\\takeover\\DEFAULT_PERMISSION_W28G_01.md",
    "024996ca118b17039dec51bc6855ffb7982081a48c795ba84985557a7cee00db"
  ],
  "923": [
    "cl_mainline_coord_resume_20261226\\takeover\\CLAIMS_DEFAULT_PERMISSION_W28G_01.txt",
    "79df2a0dac8de16b1a5e505a249b2399dcf480a3b03d14157b021bc376616fc7"
  ],
  "925": [
    "cl1329_keyan11/four_tables_28g/records/claimed_g.json",
    "f8091c79c9f79dd052dbd21103e660b062b08124744cf15d06f80535c8a2268e"
  ],
  "938": [
    "cl_mainline_coord_resume_20261226\\takeover\\records\\check_w28g01_transport.txt",
    "5295366c62413ae9873630cc11f47a80cdffd270be9b0bfe903f08a8b3ad5881"
  ],
  "939": [
    "cl_mainline_coord_resume_20261226\\takeover\\W28G_NET01_AND_LOCAL_RECOVERY.md",
    "a8d5eaf2718857820e1c990ec2f4551cba847ea2e930c85b1fa7d24101352492"
  ],
  "940": [
    "cl_mainline_coord_resume_20261226\\takeover\\CLAIMS_W28G_NET01_AND_LOCAL_RECOVERY.txt",
    "f26bb7174b3ced81d9bde9a8e155823be97d4d1b3f458b560421dd14faabefc8"
  ],
  "947": [
    "cl_mainline_coord_resume_20261226\\takeover\\records\\verify_w28g_net.txt",
    "e3fff45166b96c4602aa8428bd27e6c22ae05a28f9f661bf0c9cfd760a1e20cc"
  ],
  "951": [
    "cl1329_keyan11/four_tables_28g/receive_g_resume.py",
    "4b87472ca75ec011312514c447cc05a7270909b10f9f9574d8b8d590a6443d01"
  ],
  "952": [
    "cl1329_keyan11/four_tables_28g/records/PLAN_RESUME_G.md",
    "898e0f0e49cb4a292d5fad9e2f9b3847d8dd7af8ae1309c5e1195597ef309502"
  ],
  "953": [
    "cl1329_keyan11/four_tables_28g/records/CLAIMS_PLAN_RESUME_G.txt",
    "0a3381a6247e604fa078200a99fd1a47dac5d8b7bf7b45509fda7510bc6a757f"
  ],
  "954": [
    "cl1329_keyan11/four_tables_28g/records/test_resume_g.py",
    "169001c042bdf52c1221bd52cca84c9525b9e0577df439703b597c8fc4d15d94"
  ],
  "955": [
    "cl1329_keyan11/four_tables_28g/records/test_resume_g.txt",
    "49e8ab03107ff04a2bd6319845263b24a686d1be6451d8aa0ef9a05ce5107226"
  ],
  "956": [
    "cl1329_keyan11/four_tables_28g/records/net_end_g.py",
    "1b5a1616897b932341bfd26974ea6dacca494b84c27ce283eb228369cb987038"
  ],
  "957": [
    "cl1329_keyan11/four_tables_28g/records/net_end_g.txt",
    "4ec97fe2b5d74e8a5054c393b933f20bbc3a02825f496f9b2436772c4a7b32e6"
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


def ordinary(i):
    pair(i)
    claims=v[i].split(chr(96)*3+'claims')[-1].split(chr(96)*3)[0].strip().splitlines()
    check('all claims accounted '+str(i),len(claims),int(re.search(r'^claims: (\d+)',v[i+1],re.M)[1]))
    for row in claims:
        ix,kind,file,h=row.split(' | ')
        check(ix+' type',kind,'sha')
        if file.startswith(('T5\\','T5/')):file=file[3:]
        check(ix+' local SHA',sha(Path(file).read_bytes()),h)

for i in [917,922,939]:pair(i)
ordinary(952)
a=Path(pins['892'][0]).read_bytes()
z=Path(pins['951'][0]).read_bytes()
check("names initially unique",[a.count(t) for t in (b"records/claimed_g.json",b"records/admin_g.json")],[1,1])
check("receiver only two leaves",z==a.replace(b"records/claimed_g.json",b"records/claimed_g_resume.json").replace(b"records/admin_g.json",b"records/admin_g_resume.json"),True)
check('station & audit package',pins["889"][1] in v[951] and pins["863"][1] in v[951],True)
check('prior claim',json.loads(v[925]),{'order':'W28G-01','sha':pins['889'][1]})
r=Path(pins["925"][0]).parent
for f in ["admin_g.json","admin_g_resume.json","claimed_g_resume.json"]:check('not taken '+f,(r/f).exists(),False)
for i in (954,956):
    h=pins[str(i)][1]
    x=v[i+1].strip().splitlines()
    check('pre,post,exit '+str(i),[x[0]]+x[-3:],['pre observed '+h+' expected '+h,'RESULT: PASS','post observed '+h+' expected '+h,'exit observed 0 expected 0'])
check("transport still not confirmed",v[957].count("TRANSPORT: TIMEOUT / returned"),1)
check("synthetic only",re.findall(r'^same synthetic (\w+) observed',v[955],re.M),['STORED','MISSING'])
check("refused",re.findall(r'^same refusal (\w+) observed',v[955],re.M),'req stored rc tail err logerr n station host stdout_sha256 end'.split())
check("repeats refused",v[955].count("observed ('duplicate', True) expected ('duplicate', True)"),2)
check('post',sha(script.read_bytes()),sys.argv[1])

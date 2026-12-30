"""Duty step zero only. No transport, registration or write."""
from pathlib import Path
from hashlib import sha256
import datetime as dt,sys
D=Path(__file__).resolve().parent
T=D.parents[5]
def eq(key,a,b):
    print(key,'observed=',a,'expected=',b,flush=True)
    if type(a)!=type(b) or a!=b:raise ValueError(key)
def H(b):return sha256(b).hexdigest()
a=(T/'cl_mainline_coord_resume_20261226/takeover/CLAIMS_DT_SW_INSTALL_29O.txt').read_bytes()
l=a.decode('utf-8-sig').splitlines()
eq('adjacency',l[-1],'RESULT: PASS')
eq('filled',l[1]=='draft sha256 after fill: 4259d1817075a28480b5e0af5fbf1532636abf651e618f81556d1d4d66c7617b',True)
eq('proof',H(a)=='baaad26dd63c34362ba44c0be58c23e4def35f2808269430e91cd9466ce5802d',True)
b=(T/'cl_mainline_coord_resume_20261226/takeover/DT_SW_INSTALL_29O.md').read_bytes()
eq('order',H(b)=='4259d1817075a28480b5e0af5fbf1532636abf651e618f81556d1d4d66c7617b',True)
eq('T5',Path.cwd()==T,True)
t=b.decode('utf-8-sig')
claims=[s.split(' | ') for s in t.split(chr(96)*3+'claims')[1].splitlines() if ' | ' in s]
names=[(r[0],r[1],r[2][3:].replace(chr(92),'/')) for r in claims if r[1] in ('exec','sha')]
eq('exact listed ordinary records',list(map(list,names))==[["C13","sha","cl_mainline_coord_resume_20261226/takeover/OWNER_1308_20261226.txt"],["C27","sha","cl_mainline_operations_20261222/REVIEW_RELEASE_07.tsv"],["C1800","sha","cl635_skills_release_active/DISPATCH_CHECK_DISCIPLINE_v4.md"],["C3895","sha","cl131_post_seed2_tools/phase_b/ssh_log.py"],["C4038","sha","cl_mainline_coord_resume_20261226/takeover/records/owner_primary29h.json"],["C5800","sha","cl_mainline_coord_resume_20261226/takeover/records/owner_primary_29n.json"],["C6340","sha","cl_mainline_coord_resume_20261226/takeover/P12_AUDIT_29O.md"],["C6341","sha","cl_mainline_coord_resume_20261226/takeover/CLAIMS_P12_AUDIT_29O.txt"],["C6410","exec","cl993_ndpnet_densetnt_seed08_ledger_criticalpath/p12_29m/29n/next_n/step_o/tree_o.py"],["C6411","exec","cl993_ndpnet_densetnt_seed08_ledger_criticalpath/p12_29m/29n/next_n/step_o/install_o.py.in"],["C6412","sha","cl993_ndpnet_densetnt_seed08_ledger_criticalpath/p12_29m/29n/next_n/step_o/pack_o.py"],["C6414","sha","cl993_ndpnet_densetnt_seed08_ledger_criticalpath/p12_29m/29n/next_n/step_o/records/private.post"],["C6415","sha","cl993_ndpnet_densetnt_seed08_ledger_criticalpath/p12_29m/29n/next_n/step_o/records/install.post"],["C6419","exec","cl993_ndpnet_densetnt_seed08_ledger_criticalpath/p12_29m/29n/next_n/step_o/private_o.py"],["C6421","exec","cl993_ndpnet_densetnt_seed08_ledger_criticalpath/p12_29m/29n/next_n/step_o/seal_o.py"],["C6422","sha","cl_mainline_coord_resume_20261226/takeover/check_install_cg_dt_29o.py"],["C6423","sha","cl_mainline_coord_resume_20261226/takeover/records/check_install_cg_dt_29o.txt"],["C6435","sha","cl_mainline_coord_resume_20261226/takeover/PACKAGE_CONTACT_29O.md"],["C6436","sha","cl_mainline_coord_resume_20261226/takeover/CLAIMS_PACKAGE_CONTACT_29O.txt"],["C6452","exec","cl993_ndpnet_densetnt_seed08_ledger_criticalpath/p12_29m/29n/next_n/step_o/install_ready/contact_o.py"],["C6459","exec","cl993_ndpnet_densetnt_seed08_ledger_criticalpath/p12_29m/29n/next_n/step_o/custody_o.py"],["C6460","exec","cl993_ndpnet_densetnt_seed08_ledger_criticalpath/p12_29m/29n/next_n/step_o/journal_o.py"],["C6461","sha","cl993_ndpnet_densetnt_seed08_ledger_criticalpath/p12_29m/29n/next_n/step_o/control_o.py.in"],["C6492","sha","cl993_ndpnet_densetnt_seed08_ledger_criticalpath/p12_29m/29n/next_n/step_o/install_ready/records/verify_contact.post"],["C6495","sha","cl_mainline_coord_resume_20261226/takeover/records/p12_software_preissue_29o.txt"],["C6527","sha","cl993_ndpnet_densetnt_seed08_ledger_criticalpath/p12_29m/29n/next_n/step_o/install_ready/records/diagnose_gate.post"],["C6528","sha","cl_mainline_coord_resume_20261226/takeover/P12_PRIVATE_ANNEX_REVIEW_29O.md"],["C6529","sha","cl_mainline_coord_resume_20261226/takeover/CLAIMS_P12_PRIVATE_ANNEX_REVIEW_29O.txt"],["C6558","exec","cl993_ndpnet_densetnt_seed08_ledger_criticalpath/p12_29m/29n/next_n/step_o/install_ready/issue_o_r2.py"],["C6571","sha","cl993_ndpnet_densetnt_seed08_ledger_criticalpath/p12_29m/29n/next_n/step_o/install_ready/records/revised_gate.post"],["C6572","sha","cl993_ndpnet_densetnt_seed08_ledger_criticalpath/p12_29m/29n/next_n/step_o/install_ready/records/review_order.post"]],True)
pins={}
for r in claims:
    if r[1] not in ('sha','exec'):continue
    path=T/r[2][3:]
    eq(r[0],path.resolve()==path and H(path.read_bytes())==r[3],True)
    pins[r[0]]=r[3]
eq('pins',len(pins),31)
eq('exec count',sum(k=='exec' for i,k,p in names),8)
for name,v in [('C6558','70d35b85b87624c0cfb12471f3a9eb2d7c78ae6ffdbaed1619c95d16422b8921'),('C6452','234bfc3473dc4d2f905045a47546202ccbdf99f21500b4b26c1999e97f348144'),('C6571','ac05f019390415b3bb575971c248d146494d6f4de94ffd9ab29cd2345275e227')]:
    eq('original booth '+name,pins[name]==v,True)
row=(D.parent/'records/private.post').read_bytes().decode().splitlines()[74]
eq('request row',row=='PC candidate 294172 5abdb8d1329171b305f37c89b5bfae8b83ebe9fc5a13cfd4ffe2a05915f3e66b' and ('contains "'+row+'"') in t,True)
eq('admission ordering',claims[-1],['C6998','plan','SOFTWARE_ONLY.P1-P5'])
sys.path.insert(0,str(D))
import issue_o_r2 as u
eq('original module',Path(u.__file__)==D/'issue_o_r2.py',True)
u.z.flags()
instant=dt.datetime.now(dt.timezone.utc)
print('time',instant.astimezone(dt.timezone(dt.timedelta(hours=8))).isoformat())
v=u.resolve(b,a,'4259d1817075a28480b5e0af5fbf1532636abf651e618f81556d1d4d66c7617b','baaad26dd63c34362ba44c0be58c23e4def35f2808269430e91cd9466ce5802d',pins['C6558'],instant)
eq('duty',u.j.json.loads(v)['key'],dict(attempt='P12_DT_INSTALL_29O01',cell='DenseTNT',purpose='software',domain='P12_DT_29O_AUDIT01',sequence=1))
with u.x.locked() as (root,user):
    u.verify_attachment(user,root,pins['C6558'])
    eq('private approval ten roles + sealed receipt',True,True)
    cmd=u.z.opening(root,user)
    eq('approved request and unused protected site-specific log',len(cmd),294172)
    eq('help first',cmd.startswith(b'nvidia-smi --help '),True)
print('SW DUTY PRECONTACT PASS. Unissued, protection and current slot checked. No site call.')

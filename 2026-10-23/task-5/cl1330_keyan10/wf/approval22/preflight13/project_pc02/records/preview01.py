from pathlib import Path
import os, re, datetime as dt, hashlib, json, subprocess, sys
T=Path('D:/Codex/2026-10-23/task-5').resolve(strict=True)
assert T==Path.cwd() and sys.flags.isolated and sys.flags.no_site and sys.dont_write_bytecode and __debug__
H=lambda b:hashlib.sha256(b).hexdigest()
def take(p,pin):
 assert p.resolve(strict=True).is_relative_to(T) and not p.is_symlink()
 data=p.read_bytes()
 assert H(data)==pin,p
 return data
O=T/'cl_mainline_operations_20261222'
docs=[["WF7B241_COMPARE_RECEIPT_20261222_r3","6d079d6b3c7816af6494404ae03cfd50742bee3a9c3ec605b38d906e0634c4ac","54f87596fe889d3e81ff08b15281dc41b117c384d75ff1640db517c9c5668d14"],["WF7B241_PROJECT_A01","0f73c8c101f64202653595bd721045e7c83ba97f76a6369f56650919a2db3479","4749ba5f342bac7c3074a8152489ed77dc6ce0ccc74678804516d7d56b57a4a8"]]
refs=[]
for fn,pin,side in docs:
 lines=take(O/(fn+'.md'),pin).decode('utf8').splitlines()
 report=take(O/('CLAIMS_'+fn+'.txt'),side).decode('utf8').splitlines()
 assert 'draft sha256 after fill: '+pin in report and report[-1]=='RESULT: PASS'
 claims=[l.split(' | ') for l in lines if re.match(r'^C[0-9]{2,3} \| ',l)]
 refs.append(claims)
args='96e4d917dfbf870517b06b219cbb14afde6d3878db44fa94966ec974bfab96c1 cl_mainline_operations_20261222/WF7B241_COMPARE_RECEIPT_20261222_r3.md 6d079d6b3c7816af6494404ae03cfd50742bee3a9c3ec605b38d906e0634c4ac cl_mainline_operations_20261222/WF7B241_PROJECT_A01.md 0f73c8c101f64202653595bd721045e7c83ba97f76a6369f56650919a2db3479 2026-12-22T14:53:03+08:00 Mainline-01a278fd-delegated-WF7B241 cl_mainline_operations_20261222/WF7B_PROJECTION_ESTIMATE_01.json 61e308a39754b019818a7837de347ccb2b3fe1c3350d3a8d8097850223efc8dd'.split()
at=dt.datetime.fromisoformat(args[5])
assert at.utcoffset()==dt.timedelta(hours=8)
ac=T/'cl1330_keyan10/wf/approval22/preflight13/compare01/issue_WF7B241_COMPARE_A01/accepted.json'
x=json.loads(take(ac,args[0]))
assert x['receipt']['checked']=={'bits_checked': 144510, 'comparison_sha256': 'c99b16cf901f57f763a41c4ba82d71d888a9843109b2ced27bb0a64f285f9e50', 'coverage_sha256': 'cd3bea271b24ef9fc17f60470086b4f7a42d3c35c7296307d77ae6f8abd58a9c', 'pass': True, 'windows': 4817}
assert type(x['receipt']['wait_rc']) is int and x['receipt']['wait_rc']==0
assert x['receipt']['status']=='COMPLETE' and not x['project_permit'] and not x['truth_join']
assert x['order']=='959697f1bd04e1649253dad370de71a2a2042953fac4e313d4c70ab0109f38b3' and [x[k]['n'] for k in ('begin','ready','terminal')]==[10466,10473,10474]
assert ac.stat().st_mtime<at.timestamp()
for claims,length,exe,lns in zip(refs,[37,131],[[],[13,17,18,19,23,43,46,67,87,88,89,90]],[[33,35],[115]]):
 assert len(claims)==length
 f={}
 for i,r in enumerate(claims,1):
  k,c,s=r[:3]
  assert k=='C%02d'%i and c==('exec' if i in exe else 'line' if i in lns else 'sha')
  assert s.startswith('T5\\') and '..' not in Path(s).parts and not Path(s[3:]).is_absolute()
  p=T/s[3:]
  if c=='line':
   assert p==ac and r[3]=='1' and r[4].startswith('contains "') and r[4].endswith('"')
   field=r[4][10:-1]
   assert field in take(ac,args[0]).decode().splitlines()[0]
   assert field==('wait_rc":0' if i==35 else 'comparison_sha256":"'+x['receipt']['checked']['comparison_sha256'])
   print(k,c,'field matched')
  else:
   assert len(r)==4
   f[k]=(p,r[3])
   data=take(*f[k]);print(k,c,H(data))
 print('ALL',length,'EXE',len(exe),'LINE',len(lns))
assert f['C112']==(ac,args[0]) and f['C113']==(T/args[1],args[2]) and f['C101']==(T/args[7],args[8])
assert args[3:5]==['cl_mainline_operations_20261222/WF7B241_PROJECT_A01.md',docs[1][1]]
desk,dig=f['C87']
assert dig=='38b525fa8f7877ee4dad8bbd52272311899850fe7ddc4d5beeec609b7200cd00' and desk==T/'cl1330_keyan10/wf/approval22/preflight13/project_pc02/project_desk.py'
assert [f['C%d'%i][1] for i in (88,89,90)]==['20be8fee82ad2414ec430f876d6e4aaf0d3b57954a18eb0259cbaddc0ca3a83c','18c717010ed2d21dc20129fddd6644879100d1a8a76784b779cd55ff646bd726','b01b6ede4c1d2bee688dbdd99134999a75bd3e7885552ef0d4bf13d94fae25ca']
issue=desk.parent/'issue_WF7B241_PROJECT_A01'
prior_issue=desk.parent.parent/'project_pc01'/issue.name
def state():
 now=dt.datetime.now(at.tzinfo)
 assert at<=now<at+dt.timedelta(hours=2)
 assert not os.path.lexists(prior_issue) and not os.path.lexists(issue) and H(desk.read_bytes())==dig
 print(now.isoformat(),'PC_UNUSED',flush=True)
state()
for argv in (['verify'],['review',*args]):
 print(argv[0],flush=True)
 p=subprocess.run([sys.executable,'-IBS','-X','utf8',str(desk),*argv],shell=False)
 print('rc',p.returncode,flush=True)
 assert p.returncode==0
 state()

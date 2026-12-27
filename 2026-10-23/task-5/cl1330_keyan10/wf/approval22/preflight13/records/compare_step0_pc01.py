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
docs=[["WF7B241_BUILD_RECEIPT_20261222","7217d511e7859c4bf1a2123eed93f58bca63e47ae3633a81a3e5defc909416b4","8def1c510b978d1f703db93bfc1aa6b43503e35d949002aa99f16018e39c8c23"],["WF7B241_COMPARE_A01","e8d3dd6d516029a51ec78ed57b932fc12d30c6732b61311fcedb13cf9eb542b0","81e8023a62f36832bc356fd51619741ac346531beb8203a53f3e6944ec10a37f"]]
for fn,pin,side in docs:
 lines=take(O/(fn+'.md'),pin).decode('utf8').splitlines()
 report=take(O/('CLAIMS_'+fn+'.txt'),side).decode('utf8').splitlines()
 assert 'draft sha256 after fill: '+pin in report and report[-1]=='RESULT: PASS'
 print(fn,len(lines),report[-1])

r=[l.split(' | ') for l in lines if re.match(r'^C[0-9][0-9] \| ',l)]
assert len(r)==86 and [z[0] for z in r]==['C%02d'%i for i in range(1,87)]
e=[9,10,11,12,13,14,17,18,19,23,43,44,45,46,67,68,69]
f={}
for k,kind,s,d in r:
 assert kind==('exec' if int(k[1:]) in e else 'sha')
 assert s.startswith('T5\\') and '..' not in Path(s).parts and not Path(s[3:]).is_absolute()
 f[k]=(T/s[3:],d)
 b=take(*f[k]); print(k,kind,H(b))
print('PASS 86/86 69 sha 17 exec')
args='e48846467da04b2989b7c3cba5794ed85ffb37f2814fd5b58e31eb3f794b502f cl_mainline_operations_20261222/WF7B241_BUILD_RECEIPT_20261222.md 7217d511e7859c4bf1a2123eed93f58bca63e47ae3633a81a3e5defc909416b4 cl_mainline_operations_20261222/WF7B241_COMPARE_A01.md e8d3dd6d516029a51ec78ed57b932fc12d30c6732b61311fcedb13cf9eb542b0 2026-12-22T14:24:43+08:00 Mainline-01a278fd-delegated-WF7B241'.split()
at=dt.datetime.fromisoformat(args[5])
assert args[:5]==[f['C81'][1],f['C82'][0].relative_to(T).as_posix(),f['C82'][1],docs[1][0].join(['cl_mainline_operations_20261222/','.md']),docs[1][1]]
x=json.loads(take(*f['C81']))
assert x['receipt']['status']=='COMPLETE' and x['receipt']['wait_rc']==0 and not x['compare_permit'] and not x['truth_join']
assert (x['begin']['n'],x['ready']['n'],x['terminal']['n'])==(10448,10464,10465)
assert x['order']=='26ffa7bcb4ad0206b18ed043b24a0584a491353e0baa33f6cc928c65cc2bddd8' and x['receipt']['receipt_sha256']=='ae62733c67bff0bd85f8ab713a2366f2e9dbdb342bbdaf0ca2c5aecf8ca36f1f'
assert f['C81'][0].stat().st_mtime<at.timestamp()
desk,dig=f['C67']
assert dig=='d13ecd3472099ce087bd070b3796280f6a0efd1ddf8715e678901bd87b697c33'
issue=desk.parent/'issue_WF7B241_COMPARE_A01'
def state():
 now=dt.datetime.now(at.tzinfo)
 assert at<=now<at+dt.timedelta(hours=2)
 assert not os.path.lexists(issue) and H(desk.read_bytes())==dig
 print(now.isoformat(),'PC_UNUSED',flush=True)
state()
for argv in (['verify'],['review',*args]):
 print(argv[0],flush=True)
 p=subprocess.run([sys.executable,'-IBS','-X','utf8',str(desk),*argv],shell=False)
 print('rc',p.returncode,flush=True)
 assert p.returncode==0
 state()

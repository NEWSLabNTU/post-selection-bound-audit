from pathlib import Path
import hashlib,re
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
for f,expected,csha in [["cl_mainline_coord_resume_20261226/takeover/DISPATCH_MTR_WOMD_AFTER06_20261226.md","106d0ae25416dd3a3ce7a769106cc55a855f3882c206e983d05ace30594112ff","687bd470af65b1a5e9dd049fde1ac444151ca2f6daa6e341c87fb4828fa517a9"],["cl_mainline_threeway_20261226/DECISION_LOCAL_ACL_20261226.md","3a3ff4b13b4ef384fbb3c44b427b5d7d28234ec9f521f1b7256c1652a3e9b7d7",""],["cl_mainline_threeway_20261226/PRESPEC_MTR_WOMD_STATIONARY_SPLIT_20261226_SUPP02_DONOR_ROW.md","eecf4388",""],["cl_mainline_private_20261226/LOCAL_ACL_PHASE1_20261226.md","",""]]:
 p=Path(f)
 q=p.with_name('CLAIMS_'+p.stem+'.txt')
 ls=q.read_text(encoding='utf-8-sig').splitlines()
 sh=next(l.partition(': ')[2] for l in ls if 'draft sha256 after fill:' in l)
 print('RECEIPT',q,sha(q),'expected',csha or 'adjacent',ls[-1],'expected RESULT: PASS')
 print(sh,'expected',expected or 'original adjacent receipt')
 if not (ls[-1]=='RESULT: PASS' and sh.startswith(expected) and (not csha or sha(q)==csha)):raise SystemExit(2)
 h=sha(p)
 print(f,h,'expected',sh)
 if h!=sh:raise SystemExit(3)

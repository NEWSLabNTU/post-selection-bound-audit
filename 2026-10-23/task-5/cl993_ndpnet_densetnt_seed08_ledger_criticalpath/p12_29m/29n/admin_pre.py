"""29N administrative admission. Never opens an earlier wrapper record."""
from pathlib import Path
from datetime import datetime, timezone, timedelta
from hashlib import sha256
import json, stat, os
D=Path(__file__).resolve().parent
T=D.parents[2]
E=json.loads((D/'admin_pins.json').read_bytes())
def chk(n,g,w):
    print(n,'observed=',g,'expected=',w,flush=True)
    if g!=w:raise ValueError(n)
def read(k):
    return (T/E[k][0]).read_bytes()
for x,y in [('NR','ND'),('C5807','C5806')]:
    r=read(x).decode('utf-8-sig').splitlines()
    chk(x+' receipt',(r[-1],r[1]),('RESULT: PASS','draft sha256 after fill: '+E[y][1]))
for k,(p,h) in E.items():
    chk(k,sha256(read(k)).hexdigest()==h,True)
chk('review',read('C5859').decode('utf-8-sig').splitlines()[-1],'ACCEPTED_CHECK 16')
chk('original static',b'29N READ ONLY REQUEST STATIC PASS' in read('C5851'),True)
chk('original command','python -B cl131_post_seed2_tools/phase_b/ssh_log.py 10.4.42.241 --script cl993_ndpnet_densetnt_seed08_ledger_criticalpath/p12_29m/29n/REQUEST_DENSE_29N_01.sh --timeout 90' in read('ND').decode('utf-8-sig'),True)
chk('receipt-only',b'opened_members=0' in read('C5842') and b'provenance_verified=False' in read('C5842'),True)
chk('local command root',Path.cwd()==T,True)
log=(T/E['C3895'][0]).parent/'ssh_log'
chk('original wrapper log',log.is_dir() and log.resolve(strict=True)==log,True)
# Wrapper's numbering rule only. No directory or file inside a numbered entry is read here.
n=1+sum(x.is_dir() for x in log.iterdir())
chk('next unused',not os.path.lexists(log/('%04d_10.4.42.241'%n)),True)
chk('unused local receipt',not any((D/'records'/name).exists() for name in ('admin_result.post','admin_sent.pre','admin_sent.post')),True)
now=datetime.now(timezone(timedelta(hours=8)))
chk('time window', '2026-12-29T13:05'<=now.isoformat()<'2026-12-29T14:00',True)
print('ADMISSION',now.isoformat(timespec='seconds'),'expected-number',n)

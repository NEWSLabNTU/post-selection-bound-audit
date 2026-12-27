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
pin='6cc2a209b4565b0553a168d3696bbd80a8bcff5398cfb17cfa0e218570430d5e'
lines=take(O/'WF241_IMPORT_ONLY.md',pin).decode('utf8').splitlines()
z=take(O/'CLAIMS_WF241_IMPORT_ONLY.txt','ff4bddbcff2b5a8212c5457241ae1136c2a3644911b3014ddb6a548488ba83dc').decode().splitlines()
assert 'draft sha256 after fill: '+pin in z and z[-1]=='RESULT: PASS'
rr=[l.split(' | ') for l in lines if re.match(r'^C[0-9][0-9] \| ',l)]
assert len(rr)==26 and [k[0] for k in rr]==['C%02d'%i for i in range(1,27)]
for k,typ,path,digest in rr:
 assert typ==('exec' if k in ('C12','C13') else 'sha')
 assert path.startswith('T5\\')
 b=take(T/path[3:],digest)
 print(k,typ,H(b))
 if k=='C12':assert digest=='a921bbcccfaa8e6647291d72f8651666ff7786c9a075389d73f832d0a3abe3a2'
 if k=='C13':assert digest=='e64a68a69e00119fca0cfe46620e0842865d651006976410e08e574fcb9678b5' and len(b)==5726
 if k in ('C16','C18'):assert b.decode().splitlines()[-1]=='EXIT 0'
at=dt.datetime.fromisoformat('2026-12-22T14:28:18+08:00')
now=dt.datetime.now(at.tzinfo)
assert at<=now<at+dt.timedelta(hours=2)
print(now.isoformat(), 'WF241_IMPORT_ONLY static 26/26, 24 sha + 2 exec, time in window; no send.')

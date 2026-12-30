"""Emit only the PC location plan. Do not read the original 49 payloads."""
from pathlib import Path, PurePosixPath
from hashlib import sha256
import json
import re
import contextlib
import traceback

D = Path(__file__).resolve().parent
T5 = D.parents[5]
BASE = 'cl1331_wf_nuplan_142/primary_29a/host_29h/edge_29h/29i/'
ADMIN = 'DEPLOY29I.json'
ADD = {
  "DEPLOY29I.json": [
    "next/DEPLOY29I.json",
    "34d4aad6b6757ea15d1e44764febdcdd1092ad0c0e9c00bbf91454aef9df59d7"
  ],
  "writer29i.py": [
    "next/writer29i.py",
    "a18b0efb3ffcf22493dca0eed2c0d2dbb961a19d583d269d28a90c63ec09fd7e"
  ],
  "producer29i.py": [
    "runtime/producer29i.py",
    "ae6ea17f37f6341559a1850064d3c526bec769790de6d64ed71351eab9c77bd4"
  ],
  "live29j.py": [
    "29j/live29j.py",
    "3a7a76306ecbb4e457ffbc5cec4da46541dfbf47bf479d7b47279a90186859b8"
  ],
  "cursor29k.py": [
    "29k/cursor29k.py",
    "d9440c4dcf77c086121fa5bcbff373bc5e1397ac1194e90c962ff4883136ce29"
  ],
  "reservation29l.py": [
    "29l/reservation29l.py",
    "2eb884796c862338652709a0c494e17f95b9f157fcca3f93d0077edccfddc797"
  ],
  "entry29n.py": [
    "29n/entry29n.py",
    "7b698185726c2079735efd14bb32459387bdffda5ba605a0e6b20949c1473ae3"
  ]
}


def eq(name, actual, expected):
    print(name,'observed',actual,'expected',expected,flush=True)
    if actual!=expected:
        raise ValueError(name)


def safe(x):
    return (isinstance(x,str) and re.fullmatch(r'[a-zA-Z0-9_.+/-]+',x) is not None and
            not x.startswith('/') and '..' not in PurePosixPath(x).parts
            and PurePosixPath(x).as_posix()==x)


def main():
    raw = (T5/BASE/ADD[ADMIN][0]).read_bytes()
    eq('cold plan',sha256(raw).hexdigest(),ADD[ADMIN][1])
    old = json.loads(raw)
    rows = [old['versions']]+old['modules']
    eq('declared original entries',len(rows),49)
    rows = [(r['member'],r['source'],r['sha256']) for r in rows]+[
        (name,BASE+loc,h) for name,(loc,h) in ADD.items()]
    eq('distinct entries',len({k for k,_,_ in rows}),56)
    eq('ordinary relative keys and pins',all(safe(k) and safe(loc) and
         re.fullmatch('[0-9a-f]{64}',h) for k,loc,h in rows),True)
    table = dict(format='P09_SOFTWARE_56_CANDIDATE',host='10.4.42.241',
                 directory='p09_host_29n_a01',
                 entries=[dict(key=k,source=loc,sha256=h,relative='software/'+k)
                          for k,loc,h in rows])
    out = (json.dumps(table,sort_keys=True,indent=2)+'\n').encode('ascii')
    with (D/'SOFTWARE56.json').open('xb') as f:
        eq('manifest bytes',f.write(out),len(out))
    eq('readback',sha256((D/'SOFTWARE56.json').read_bytes()).hexdigest(),sha256(out).hexdigest())
    print('PC_PLAN_ONLY no software payloads collected')


if __name__=='__main__':
    with (D/'records/make56.txt').open('x',encoding='utf-8') as log:
        with contextlib.redirect_stdout(log), contextlib.redirect_stderr(log):
            try:
                main()
            except BaseException:
                traceback.print_exc()
                raise

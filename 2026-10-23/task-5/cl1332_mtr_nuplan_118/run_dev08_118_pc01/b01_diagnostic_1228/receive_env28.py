"""Close the existing admin record only; no connection, no model or research input."""
from pathlib import Path
from datetime import datetime,timezone,timedelta
import hashlib,json
W=Path(__file__).resolve().parent
R=Path('cl829_mtr_formal_training_entry/exec/eval_4090_118_20261212/records/dev08_diag_118_env28.txt')
request=W/'ENV_118_08.sh'
with (W/'records/receive_env28.txt').open('x',encoding='utf-8') as out:
    def check(k,v,expected):
        print(k,'observed',v,'expected',expected,file=out,flush=True)
        if v!=expected:raise SystemExit('stop '+k)
    def sha(b):return hashlib.sha256(b).hexdigest()
    b=R.read_bytes()
    check('raw',sha(b),'a5bdf115bce50f35556d882a0d84f83011690467e108b66b8b4df6ab9f0eca52')
    d=sha(request.read_bytes())
    check('script',d,'2b8a2cb23404d790854f6ff97db11a4a2627758dfd3db36438c730d6238fd827')
    s=b.decode('utf-8').splitlines()
    check('record shape',len(s),10)
    check('input',s[1:5],['SCRIPT '+str(request),'SCRIPT_SHA256 '+d,'--- remote output ---','1'])
    check('footer',s[6:9],['','--- end ---','SSH_EXIT 0'])
    check('clocks',[s[0].split()[0],s[9].split()[0]],['PC_START','PC_END'])
    a,z=[datetime.fromisoformat(s[i].split()[1]) for i in (0,9)]
    check('order',a<=z,True)
    check('message',s[5].split(' ',1)[0],'RESOURCES')
    r=json.loads(s[5].split(' ',1)[1])
    check('keys',sorted(r),sorted('devices free_B gpu1_mib host host_B packages python when'.split()))
    check('host',r['host'],'newslab-118-server')
    check('packages',sorted(r['packages']),['numpy','torch'])
    check('nonempty versions',all(type(v) is str and v for v in [r['python'],*r['packages'].values()]),True)
    check('devices and volumes',[len(r[k]) for k in ('devices','free_B')],[2,2])
    check('administrative integer amounts',all(type(i) is int and i>=0 for i in [*r['devices'],*r['free_B'],r['gpu1_mib'],r['host_B']]),True)
    print('Administrative sample',a.isoformat(),datetime.fromtimestamp(r['when'],timezone(timedelta(hours=8))).isoformat(),z.isoformat(),r,file=out)
    print('Estimate only, before uncovered commitments. No launch authorization or claim of a current measurement.',file=out)
    for name,g,m in [('D',10752,48),('G',4608,12),('D+G',15360,60),('F',10752,20),('J',0,2)]:
        have=[r['gpu1_mib'],r['host_B'],*r['free_B']]
        want=[g,m*2**30,40000000000,500000000000]
        print(name,'observed',have,'estimated need including single volume floors',want,'difference',[x-y for x,y in zip(have,want)],file=out)

"""Test only. Compiles every program that would run on 139 with the older Python 3.9 of this PC (139 runs 3.10; both predate the freer
f-string rules of 3.12). Nothing is executed or written."""
import sys
from pathlib import Path
T=Path(__file__).resolve().parents[1];print(sys.version.split()[0]);bad=0
sets={'08B':[T/'b08_r3'/n for n in ('classify08.py','recover08.py','entry08.py','receive08b.py','wire08b.py')],
 'ocert08_r4':sorted((T/'ocert08_r4').glob('*.py')),'ocert07_r4':sorted((T/'ocert07_r4').glob('*.py')),
 'harness':[T/'walk'/n for n in ('common.py','fixture.py','ledgers.py','worker08c.py','fakeb.py','pack08b.py','run08b.py','cases08b.py','compare_clean.py','on139.py')]}
for k,ps in sets.items():
    n=0
    for p in ps:
        try:compile(p.read_bytes(),str(p),'exec');n+=1
        except SyntaxError as e:bad+=1;print('FAIL',k,p.name,e.lineno,e.msg)
    print(k,'compiled',n,'of',len(ps))
print('failures',bad);sys.exit(bool(bad))

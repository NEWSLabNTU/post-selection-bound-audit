from pathlib import Path
from hashlib import sha256
import sys
src=Path(__file__).resolve()
home=src.parent
records=home/'records'
records.mkdir(exist_ok=True)
root=home.parents[3]
f=root/'cl_mainline_coord_resume_20261226/takeover/DISPATCH_PREP_AND_GATE_20261226.md'
c=f.with_name("CLAIMS_"+f.stem+".txt")
with (records/'zero.txt').open('x',encoding='utf8') as out:
 def ck(label,a,b):
    print(label,'observed',a,'expected',b,file=out,flush=True)
    if a!=b:raise SystemExit(2)
 ck('script',sha256(src.read_bytes()).hexdigest(),sys.argv[1])
 ck(c,c.is_file(),True)
 b=c.read_bytes()
 ck('claims',sha256(b).hexdigest(),'bf53ddc34c5ecf4242adc157b5cad26ccfd36e47606e04957397586f795da6d5')
 lines=b.decode('utf-8-sig').splitlines()
 ck('last',lines[-1],'RESULT: PASS')
 pin='c59594390dea5f1ad469189b7c208c3962187fcf9f6963acf5376fe68a45939f'
 ck('filled',[s for s in lines if s.startswith('draft sha256 after fill: ')],['draft sha256 after fill: '+pin])
 d=f.read_bytes()
 ck(f,sha256(d).hexdigest(),pin)
 for n,s in enumerate(d.decode('utf-8-sig').splitlines(),1):
    if s.startswith(chr(96)*3+'claims'):break
    print(n,s,file=out)
 ck('after',sha256(src.read_bytes()).hexdigest(),sys.argv[1])

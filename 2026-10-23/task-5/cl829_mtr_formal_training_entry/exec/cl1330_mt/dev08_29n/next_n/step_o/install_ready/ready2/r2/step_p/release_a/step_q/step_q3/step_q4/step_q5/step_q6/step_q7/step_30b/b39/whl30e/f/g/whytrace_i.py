"""30H / 3, PC-only validation of the dispatch and the named software handover."""
from pathlib import Path
from hashlib import sha256
import sys
PINS = {
  "1284": [
    "cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/step_q5/step_q6/step_q7/step_30b/b39/whl30e/f/g/records/gate_plan30i.txt",
    "1a829cac4e4650b32226d3787fa75224e357cad26f13d03bbe77ad9ccbc0f828"
  ],
  "1313": [
    "cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/step_q5/step_q6/step_q7/step_30b/b39/whl30e/f/g/records/events_peer_i.json",
    "cda18e8bb0fdf6cab9ea200696e219714636568e004bd1033d4a469a417cc37c"
  ],
  "1314": [
    "cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/step_q5/step_q6/step_q7/step_30b/b39/whl30e/f/g/trace_peer_i.py",
    "282f025d901607a85176a01fd6e793558a9946d69a9370d0712162ec87a49743"
  ],
  "1315": [
    "cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/step_q5/step_q6/step_q7/step_30b/b39/whl30e/f/g/records/trace_peer_i.txt",
    "e1fe77992ea723fc9df4ff7a072d305ffe4dd64f5fe716195ed3befbcf3a1372"
  ]
}
def ck(what,got,want):
    print(what,'observed=',got,'expected=',want,flush=True)
    if got!=want:
        raise SystemExit(1)
def h(b):return sha256(b).hexdigest()
def read(i):
    name,pin=PINS[str(i)]
    p=Path(name)
    ck(str(i)+' '+name,p.is_file(),True)
    b=p.read_bytes()
    ck(str(i)+' sha256',h(b),pin)
    return b
def doc(i,j):
    b=read(j).decode('utf-8-sig').splitlines()
    ck(str(j)+' last',b[-1],'RESULT: PASS')
    line='draft sha256 after fill: '
    ck(str(j)+' binding',[x for x in b if x.startswith(line)],[line+PINS[str(i)][1]])
    read(i)

import ast,json,re
if __name__=='__main__':
    ck('script',h(Path(__file__).read_bytes()),sys.argv[1])
    B={int(i):read(int(i)) for i in PINS}
    b=B[1315]
    print('RAW FIRST',*b.decode('utf-16' if b.startswith(b'\xff\xfe') else 'utf-8-sig').splitlines()[-10:],sep='\n')
    code=B[1314].decode('utf-8-sig')
    t=ast.parse(code)
    d=next(ast.literal_eval(n.value) for n in t.body if isinstance(n,ast.Assign)
           and getattr(n.targets[0],'id','')=='R')
    print('RAW KEYS',sorted(map(int,d.keys())))
    for line in code.splitlines():
        if line.startswith('use('):print('RAW USE',line)
    for c in json.loads(B[1313]):
        if c['seq']==250:print('RAW EVENT',c)
    print('RAW ORIGINAL',PINS['1284'])
    print('RAW PRIOR SCANNER INPUT READS')
    for n,line in enumerate(Path(PINS['1314'][0]).read_text('utf-8').splitlines(),1):
        if 'use(' in line or 'PREC' in line:print(n,line[:250])
    print('RAW TSV',Path(__file__).with_name('records').joinpath('premises_peer_i.tsv').exists())
    ck('script',h(Path(__file__).read_bytes()),sys.argv[1])

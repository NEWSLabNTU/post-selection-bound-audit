"""30H / 3, PC-only validation of the dispatch and the named software handover."""
from pathlib import Path
from hashlib import sha256
import sys
PINS = {
  "1314": [
    "cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/step_q5/step_q6/step_q7/step_30b/b39/whl30e/f/g/trace_peer_i.py",
    "282f025d901607a85176a01fd6e793558a9946d69a9370d0712162ec87a49743"
  ],
  "1320": [
    "cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/step_q5/step_q6/step_q7/step_30b/b39/whl30e/f/g/trace_peer_fix_i.py",
    "fcb6447d0d389e306d65cba7c90b99cfa0737f6369176f2b4588b0fc9e78e52b"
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

import difflib
if __name__=='__main__':
    ck('script',h(Path(__file__).read_bytes()),sys.argv[1])
    first=read(1314)
    nextone=read(1320)
    lines=difflib.diff_bytes(difflib.unified_diff,first.splitlines(True),nextone.splitlines(True),b'trace_peer_i.py',b'trace_peer_fix_i.py')
    raw=b''.join(lines)
    print(raw.decode('utf-8'))
    out=Path(__file__).with_name('records')/'peer2'/'trace_i.diff'
    with out.open('xb') as f:f.write(raw)
    ck('diff',h(out.read_bytes()),h(raw))
    ck('script',h(Path(__file__).read_bytes()),sys.argv[1])

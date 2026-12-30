"""Ordinary handoff gate and bounded report reader. No private material or network."""
import hashlib,sys,subprocess
from pathlib import Path
D=Path(__file__).resolve().parent
T=D.parents[2]
name='W10_BOUNDARY_Q7.md'
path=D/name
ack=D/('CLAIMS_'+path.stem+'.txt')
pin='7795c72cb9ce2110d0d16a30287728a7956a7d9e98c2792ae41dde245a810cfa'
def sha(b):return hashlib.sha256(b).hexdigest()
def test(k,a,b):
    print(k,'observed',a,'expected',b,flush=True)
    if a!=b:raise ValueError(k)
test('tool',sha(Path(__file__).read_bytes())==sys.argv[1],True)
test('bound document',sha(path.read_bytes())==pin and path==path.resolve(),True)
test('new receipt',not ack.exists(),True)
cmd=(sys.executable,'-B','-X','utf8',str(T/'cl958_reviewer_tools_v6/r3/gate_all.py'),str(path),'--t5',str(T),'--expect-sha',pin)
run=subprocess.run(cmd,capture_output=True,stdin=subprocess.DEVNULL)
for name,data in [('out',run.stdout),('err',run.stderr),('exit',str(run.returncode).encode())]:
    with (D/'records'/('gate_q7.'+name)).open('xb') as s:s.write(data)
test('gate rc',run.returncode,0)
raw=ack.read_bytes()
lines=raw.decode('utf-8-sig').splitlines()
test('final pair',lines[-1]=='RESULT: PASS' and lines[1]=='draft sha256 after fill: '+pin,True)
test('readback',sha(path.read_bytes())==pin,True)
print('CLAIMS',sha(raw))

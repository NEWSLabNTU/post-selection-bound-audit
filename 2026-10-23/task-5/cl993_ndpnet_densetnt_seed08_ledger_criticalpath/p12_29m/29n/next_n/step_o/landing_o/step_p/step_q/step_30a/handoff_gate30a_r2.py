"""Ordinary handoff gate and bounded report reader. No private material or network."""
import hashlib,sys,subprocess
from pathlib import Path
D=Path(__file__).resolve().parent
T=D.parents[8]
name='HANDOFF_DENSE_30A1_r2.md'
path=D/name
ack=D/('CLAIMS_'+path.stem+'.txt')
pin='6b174d9a59e9e5dbf6bf3f01ce45bede36167955446d6c481a4493c1c7e33ed1'
def sha(b):return hashlib.sha256(b).hexdigest()
def test(k,a,b):
    print(k,'observed',a,'expected',b,flush=True)
    if a!=b:raise ValueError(k)
test('tool',sha(Path(__file__).read_bytes())==sys.argv[1],True)
test('bound document',sha(path.read_bytes())==pin and path==path.resolve(),True)
test('new receipt',not ack.exists(),True)
orig=(D/'HANDOFF_DENSE_30A1.md').read_bytes()
test('original',sha(orig)=='c549be5816ac5be0ef1d118808e2d68fe83dba4b50cb429f462f640b6be83be4',True)
ref=(D/'CLAIMS_HANDOFF_DENSE_30A1.txt').read_bytes()
test('first refusal',ref.splitlines()[-1]==b'RESULT: REFUSE' and b"C99 UNKNOWN KIND 'plan'" in ref,True)
row=next(s for s in orig.splitlines() if s.startswith(b'C61 | sha | '))
test('original source',row.endswith(b'a69d760d630416e230055f0699da80316cc7971faa175254565421b57af137c0'),True)
test('one line change',orig.replace(b'C99 | plan | DT30A.P1-P5',b'C99'+row[3:])==path.read_bytes(),True)
test('revision note',sha((D/'REVISION_RECEIPT_30A1.txt').read_bytes())=='4962cad60d14229781c992d5c3cfac1915ad1d4600462d8953d37e18533b1b07',True)
cmd=(sys.executable,'-B','-X','utf8',str(T/'cl958_reviewer_tools_v6/r3/gate_all.py'),str(path),'--t5',str(T),'--expect-sha',pin)
run=subprocess.run(cmd,capture_output=True,stdin=subprocess.DEVNULL)
for name,data in [('out',run.stdout),('err',run.stderr),('exit',str(run.returncode).encode())]:
    with (D/'records'/('handoff_gate30a_r2.'+name)).open('xb') as s:s.write(data)
test('gate rc',run.returncode,0)
raw=ack.read_bytes()
lines=raw.decode('utf-8-sig').splitlines()
test('final pair',lines[-1]=='RESULT: PASS' and lines[1]=='draft sha256 after fill: '+pin,True)
test('readback',sha(path.read_bytes())==pin,True)
print('CLAIMS',sha(raw))

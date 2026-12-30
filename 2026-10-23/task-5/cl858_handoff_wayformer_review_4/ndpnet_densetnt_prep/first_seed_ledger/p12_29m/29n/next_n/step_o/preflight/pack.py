from pathlib import Path
import sys
D=Path(__file__).resolve().parent
sys.path.insert(0,str(D))
import software as s
bill=(D/'SOFTWARE.tsv').read_bytes()
blob=s.build(D.parents[7],bill)
pin=s.h(blob)
files=s.verify(blob,bill,pin)
print('software observed',len(files),'expected 55')
with (D/'software.zip').open('xb') as f:f.write(blob)
print('zip',pin,'bytes',len(blob))
print('RESULT: PASS')

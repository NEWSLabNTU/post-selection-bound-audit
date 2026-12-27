from pathlib import Path
from hashlib import sha256
import sys
code=Path(__file__).with_name('projection.py')
txt=code.read_text('utf8')
print('read only projection.py',sha256(code.read_bytes()).hexdigest())
print('reference','1090380ffa97573cec56d5da9d8b16478b77c803a1758703fe6783147b8e5a6a')
# Show coordinates for the unchanged formula using only previously saved aggregate reproduction, no other inputs.
m=['AutoBot','Wayformer','NDPNet']
def read(k):
 if k!='zso':raise ValueError(k)
 return (code.parents[2]/'cl_mainline_private_20261226/transfer_review_20261226/records/science.txt').read_text('utf8').splitlines()
common={'NDPNet':28.120786552470253,'AutoBot':61.68090096252472,'Wayformer':32.37212593023768}
from statistics import mean
from math import sqrt,dist,hypot
from itertools import permutations
setup=txt[txt.index('pairs=list('):txt.index('common={}')]
print('setup uses only cached aggregates')
exec(setup)
def fmt(a):return str(a)
def capture(frame,event,arg):
 if frame.f_code.co_name=='synth' and event=='line' and frame.f_lineno==line:
  d=frame.f_locals
  i,j,a,b,c,dd,A,natives=[d[k] for k in ('i','j','a','b','c','dd','A','natives')]
  print(d['name'],i,j,'retrieved',a,b,c,'dd',dd,'b target',minus(A[j][b],natives[j]),'true requested target',minus(A[j][3+i],natives[j]),'mean deviations before direction loop',d['diffs'][:10])
 return capture
piece=txt[txt.index('u=[(1.,0.)'):txt.index('for k in m:\n for mode')]
line=next(i for i,l in enumerate(piece.splitlines(),1) if 'gate=gate and' in l)
exec(piece)
sys.settrace(capture)
for k in m:synth(k,'observed')
sys.settrace(None)
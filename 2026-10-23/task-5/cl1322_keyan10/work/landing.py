from c22 import *
from audit_r2 import place,require,missing,full
import ast
from pathlib import Path
import re
nas=rec/'cl1322_nas01'
mwr=mt/'records/cl1322_nas_write/remote.txt'
sm=mt/'records/cl1322_nas_first/remote.txt'
require('READBACK_SHA_OK 1466' in t(nas) and 'RELEASED 1466' in t(nas))
for f in (mwr,sm):
 require('SSH_EXIT=0' in t(f) and 'Error:' not in t(f))
require('DONE ref' in t(sm) and 'DONE more' in t(sm))
require('DONE write' in t(mwr))
require('BOTH UNISSUED AND SOURCES VERIFIED' in t(mt/'records/cl1322_nas_admin/remote.txt'))
require('SSH_EXIT=1' in t(mt/'records/cl1322_nas_smoke/remote.txt'))
def avail(f):
 return [tuple(map(int,m)) for m in re.findall(r'available (\d+) (\d+)',t(f))]
def delta(f):
 readings=avail(f)
 return sum(readings[i+2][1]-readings[i+1][1] for i in range(0,len(readings),3))
free=avail(sm)[-1]
require(free==(88662810624,40639336448))
print('D1 release deltas from four exclusive release intervals, not net host changes')
print(delta(mwr),993697792,delta(sm),'sum',delta(mwr)+993697792+delta(sm))
print('sum of retired original source allocations (do not add to D1 releases)',1167413248+delta(sm))
print('remaining cache+other rehearsals excluded',432185344,455151616-215080960)
place(free,'23:47:28 MTR release')
d0,d1=free
d1_after=d1-sum(missing[2:])-512000000
print('07 projected D1 free after allowance',d1_after)
print('08 example 06 split margins including separate 512 MB per active volume for 08',d0-30000000000-full[2]-512000000,d1_after-15000000000-full[3]-512000000)
print('08 batch fallback D1 extra margin, separate 512MB for 08',d1_after-15000000000-512000000-6100000000)
print('08 raw bytes',5845*3299254)
print('2342:58 to 2344:12 D0 change',92435333120-26218360832,'cause unknown')
print('NAS maps from 118 original transfer readbacks, not a fresh NAS query')
for f in [nas,mwr,sm]:
 for l in t(f).splitlines():
    if l.startswith('/home/thsxw/labdrive_home/') and l.split()[0].endswith(('restore.json','nas_receipt.json','/receipt.json')):print(l)
print('metadata-only planner',h(P/'plan07.py'))
ast.parse(t(P/'plan07.py'),feature_version=(3,10))
require(h(P/'plan07.py') in t(B/'rv22.txt'))
for s in re.findall(r"'([0-9a-f]{64})'",t(P/'plan07.py')):require(s in t(rec/'cl1322_break01'))

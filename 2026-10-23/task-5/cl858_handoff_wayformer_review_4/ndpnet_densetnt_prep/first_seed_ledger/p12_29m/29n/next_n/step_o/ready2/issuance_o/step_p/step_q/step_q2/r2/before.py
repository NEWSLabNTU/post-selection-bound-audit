from pathlib import Path
from hashlib import sha256
import difflib,re
D=Path(__file__).resolve().parent
J=D.parent
def eq(k,x,y):
    print(k,'observed',x,'expected',y)
    if x!=y:raise AssertionError(k)
def read(p):return p.read_text(encoding='utf-8-sig').splitlines()
def pin(p,h):eq(p.name,sha256(p.read_bytes()).hexdigest(),h)
pin(D/'CAUSE_PLAN.txt','2b778925cfd36c6ba9ee1183e73bdbe678022938df36e5e4bbe1cb354d29e76f')
pin(D/'check_r2.py','5ee59dc6f5d94280a697103a11939c357e93479691e20d872faf42d5cec20ab5')
pin(J/'STOP_JOINT_29Q.md','1ee1bb624f0824ff915743e788d31b60e76a422200003c79783ea2c1b7699b16')
pin(J/'CLAIMS_STOP_JOINT_29Q.txt','2054756a4fd1dd3abeb848094d8b3383c11f93496c287e68fa22a2d447ed4905')
for line in read(J/'STOP_JOINT_29Q.md'):
    if re.match(r'^C\d+ \| sha \| ',line):
        k,_,name,h=line.split(' | ')
        if int(k[1:]) in [7400,7401,7402,7403,7404,7405,7406,7407,7408,7409,7410,7411,7450,7012,7013,7230,7231,7261,7262,7268,7269,7270,7271,7272,7307,7308,7310,1211,1214,1575,6714,4708,4847,1606,710,6756,4620]:
            pin(J.parents[11]/name[3:],h)
            print(line)
old=read(J/'check_joint.py')
guard=read(J/'issuer_joint.py')
trace=read(J/'records/check_joint.txt')
eq('fixture L47','admitted_ns=0,' in old[46],True)
eq('clock',guard[107].strip(),'now=time.time_ns()')
eq('guard',guard[112].strip(),"and now<self.g['admitted_ns']+86400*10**9,'observer')")
print(trace[16],trace[17],trace[28])
eq('first stop',trace[28],'ValueError: observer')
eq('expired before first response',1798554716821723600>86400*10**9,True)
new=read(D/'check_r2.py')
diff='\n'.join(difflib.unified_diff(old,new,'check_joint.py','check_r2.py',lineterm=''))+'\n'
with (D/'records/changes.diff').open('xb') as f:f.write(diff.encode())
print(diff)
print('RESULT: PASS')

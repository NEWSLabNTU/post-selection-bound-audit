"""Local generation, no import or execution of either launcher."""
import ast,base64,difflib,hashlib,json,re,textwrap
from pathlib import Path
D=Path(__file__).resolve().parent
S=D.parent
V=S/'path_delta30'
H=lambda x:hashlib.sha256(x).hexdigest()
def checked(p,h):
    b=p.read_bytes()
    assert H(b)==h
    return b
def save(n,b):
    with (D/n).open('xb') as f:f.write(b)
    print(n,H(b),len(b))
def diff(a,b,x,y):
    return ''.join(difflib.unified_diff(a.splitlines(True),b.splitlines(True),x,y)).encode()
i=checked(S/'delivery1/pins.json','e433193255384957efcea51ad05428a6e27fc107963561f094be51a85553e57c')
pins=json.loads(i)
base=checked(S/'dispatch30.py',pins['outer/dispatch30.py']).decode()
obs=checked(S/'observer30.py',pins['outer/observer30.py']).decode()
prior=checked(V/'dispatch_path30.py','264269ba57980719de9b4c6f4ff3c1c540b03f017e709eabdc637d81fe1f4daa')
tpl=checked(V/'install_path30.src','643bd82aea01b7e13ff742919e8d6adbf23331b22ddc07cabc8b153de89b4bc2')
def method(src):
    node,=[n for n in ast.walk(ast.parse(src,feature_version=(3,10))) if isinstance(n,ast.FunctionDef) and n.name=='authorize_single_launch']
    return textwrap.dedent(''.join(src.splitlines(True)[node.lineno-1:node.end_lineno]))
old=method(obs)
assert old.count('caller dispatch30.py ')==1 and old.count("'CALL.txt'")==1
revised=old.replace('caller dispatch30.py ','caller dispatch_path30.py ')
anchor='    proof=ReaderPathProof('
src=prior.decode()
assert src.count(anchor)==1
new=src.replace(anchor,textwrap.indent(revised,'        ')+anchor)
assert method(new)==revised and new.count("'CALL.txt'")==1
assert new.replace(textwrap.indent(revised,'        '),'')==src
assert all(re.search(r'(?m)^def '+k+r'\(',new) for k in ['put','stamp','need'])
assert "global A,X,q6,wire,station,C" in new and 'from pathlib import Path' in new
entry='outer/dispatch_path30.py'
b=new.encode()
save('dispatch_path30.py',b)
save('path30.diff',diff(base,new,'outer/dispatch30.py',entry))
save('caller_only.diff',diff(src,new,'prior/'+entry,entry))
review={'pins.json':H(i),entry:H(b)}
for n in ('outer/dispatch30.py','outer/mount30.json','outer/observer30.py','outer/station30.py'):
    review[n]=pins[n]
save('path30.json',json.dumps(review,sort_keys=True,separators=(',',':')).encode())
assert tpl.count(H(prior).encode())==tpl.count(b'13167')==tpl.count(b'__LAUNCHER__')==1
t=tpl.replace(H(prior).encode(),H(b).encode()).replace(b'13167',str(len(b)).encode())
sh=t.replace(b'__LAUNCHER__',base64.b64encode(b))
assert b'\r' not in sh
ast.parse(sh.split(b"<<'PY'\n")[1].split(b'\nPY\n')[0],feature_version=(3,10))
assert base64.b64decode(sh.split(b"b64decode('")[1].split(b"'")[0],validate=True)==b
pol=checked(S.parents[1]/'cl131_post_seed2_tools/phase_b/ssh_log.py','a921bbcccfaa8e6647291d72f8651666ff7786c9a075389d73f832d0a3abe3a2')
patterns=[ast.literal_eval(n.value.args[0]) for n in ast.parse(pol).body if isinstance(n,ast.Assign) and isinstance(n.targets[0],ast.Name) and n.targets[0].id in ('DENY','RM')]
assert len(patterns)==2 and all(not re.search(p,sh.decode()) for p in patterns)
save('install_path30.src',t)
save('install_path30.sh',sh)

"""Offline, additive one-file launcher delta only. Never import or execute site code."""
import ast,difflib,hashlib,json
from pathlib import Path
D=Path(__file__).resolve().parent
P=D.parent
H=lambda s:hashlib.sha256(s).hexdigest()
def save(n,b):
    with (D/n).open('xb') as f:f.write(b)
    print(n,H(b),len(b))
index=(P/'delivery1/pins.json').read_bytes()
assert H(index)=='e433193255384957efcea51ad05428a6e27fc107963561f094be51a85553e57c'
pins=json.loads(index)
old=(P/'dispatch30.py').read_bytes()
assert len(pins)==51 and H(old)==pins['outer/dispatch30.py']=='5fbc4f0847c827752c2738c31458fa4d1c3a132a7edd6c6f0c73debe0dbbb676'
assert H((P/'observer30.py').read_bytes())==pins['outer/observer30.py']
assert H((P.parent/'pc30_r2/station30.py').read_bytes())==pins['outer/station30.py']
src=old.decode()
original="    proof=Proof(t,state,keys,accepted,wire.Pipe(rx,tx),[ENV,SITE,CFG,*readonly(json.loads(raw))])"
replacement="""    class ReaderPathProof(Proof):
        def original_environment(self):
            env=super().original_environment()
            env['PATH']=str(SITE/'reader_env/bin')+':'+env['PATH']
            return env
    proof=ReaderPathProof(t,state,keys,accepted,wire.Pipe(rx,tx),[ENV,SITE,CFG,*readonly(json.loads(raw))])"""
assert src.count(original)==1 and src.count("OUT/'dispatch30.py'")==2
new=src.replace(original,replacement).replace("OUT/'dispatch30.py'","OUT/'dispatch_path30.py'")
assert new.replace("OUT/'dispatch_path30.py'","OUT/'dispatch30.py'").replace(replacement,original).encode()==old
ast.parse(new,feature_version=(3,10))
member='outer/dispatch_path30.py'
patch=''.join(difflib.unified_diff(src.splitlines(True),new.splitlines(True),'outer/dispatch30.py',member))
save('dispatch_path30.py',new.encode())
save('path30.diff',patch.encode())
review={'pins.json':H(index),'outer/mount30.json':pins['outer/mount30.json'],'outer/dispatch30.py':H(old),member:H(new.encode())}
save('path30.json',json.dumps(review,sort_keys=True,separators=(',',':')).encode())

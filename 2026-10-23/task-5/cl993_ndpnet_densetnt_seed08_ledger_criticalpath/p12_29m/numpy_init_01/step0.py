"""Administrative inputs and the old stop only. Does not import an adapter."""
import ast
import hashlib
import json
from pathlib import Path

HERE = Path(__file__).resolve().parent
T5 = HERE.parents[2]
rows = json.loads((HERE/'pins.json').read_bytes())
def compare(name, actual, expected):
    print(name,'observed=',actual,'expected=',expected,flush=True)
    if actual!=expected:
        raise ValueError(name)

def verified(key):
    rel, pin = rows[key]
    buf = (T5 / rel).read_bytes()
    compare(key,hashlib.sha256(buf).hexdigest(),pin)
    return buf

def source(key):
    return verified(key).decode('utf-8-sig').splitlines()

def pair(a,b):
    receipt=source(a)
    compare(a+' tail',receipt[-1],'RESULT: PASS')
    compare(a+' binding',receipt[1],'draft sha256 after fill: '+rows[b][1])
    verified(b)

pair('C0R','C0D')
pair('C5557','C5556')
pair('stop-receipt','STOP')
for key in ('C13','C27','C1800','C4038','C5712','C5713','C5721','C5726','C5727',
            'dense_m.py','fixture_m.py','scope_m.plan','interpreter','skill-1','skill-2'):
    verified(key)
for key, signal in [('C5723','TypeError: zip() takes no keyword arguments'),
                    ('C5724','psutil observed= False expected=True'),
                    ('C5722','RuntimeError: unexpected I/O: open')]:
    log=source(key)
    compare(key+' signal',signal in log,True)
    if key=='C5722':
        compare('delayed import',log[41].strip(),'import numpy.ma as ma')
        compare('preserved second stop',log[51],'exit observed=1 expected=0')
raw = verified('C5720')
tree = ast.parse(raw)
cases = next(ast.literal_eval(node.value) for node in tree.body if isinstance(node,ast.Assign)
             and isinstance(node.targets[0],ast.Name) and node.targets[0].id=='CASES')
compare('case-count',len(cases),49)
compare('case-names',len(set(k for k,v in cases)),49)
compare('fresh output',(HERE/'records/accept.pre').exists() or (HERE/'records/accept.post').exists(),False)
print('STEP ZERO AND ORIGINAL PINS PASS')

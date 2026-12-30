"""Local text identity and runtime availability only. No application imports."""
from pathlib import Path
from hashlib import sha256
import sys, json, importlib.util
D=Path(__file__).resolve().parent
T=D.parents[8]
def compare(key, obs, exp):
    print(key,'observed',obs,'expected',exp,flush=True)
    if obs!=exp:
        raise ValueError(key)

def h(p):
    return sha256(p.read_bytes()).hexdigest()
compare('script',h(Path(__file__)),sys.argv[1])
compare('index',h(D/'ordinary.json'),sys.argv[2])
rows=json.loads((D/'ordinary.json').read_bytes())
compare('ordinary files',len(rows),32)
references={}
for n,p,d in rows:
    compare(n,h(T/p),d)
    references[n]=(T/p,d)
def receipt(n,m):
    lines=references[m][0].read_text(encoding='utf-8-sig').splitlines()
    return lines[-1]=="RESULT: PASS" and lines[1]=="draft sha256 after fill: "+references[n][1] and "flags: 0" in lines
for n,m in ((2100,2101),(6132,6133),(6148,6149),(2023,2024)):
    compare('approved paper '+str(n),receipt(n,m),True)
compare('old disposition only',references[6245][0].read_text(encoding='utf-8-sig').splitlines()[-2:],['claim C2036 failed','RESULT: REFUSE'])
first=json.loads(references[6251][0].read_bytes())['directReplies'][0][1]
blob=first['content'][0]['text'].splitlines()[1]
answer=json.loads(blob)[0]
compare('question index',json.loads(answer['questionItemId'])[-1],0)
compare('engineering scope',answer['answer'],'同意代转准备，真实拟合另批')
print("Python",sys.version,sys.executable,h(Path(sys.executable)))
spec=importlib.util.find_spec("numpy")
print("NumPy availability",None if spec is None else spec.origin)
if spec is not None:
    import numpy as np
    print("NumPy",np.__version__,h(Path(np.__file__)),flush=True)
print("PASS receipt and source pins only. Previous refusal retained. No research module imported.")
compare('script.after',h(Path(__file__)),sys.argv[1])

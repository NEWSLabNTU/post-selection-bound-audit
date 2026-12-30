from pathlib import Path
import hashlib
D=Path(__file__).resolve().parent
T=D.parents[1]
A=T/'cl_mainline_coord_resume_20261226/takeover'
R=D/'records'
def ck(k,x,y):
    print(k,'observed',x,'expected',y,flush=True)
    if x!=y: raise SystemExit(1)
def read(p,h):
    ck('present '+str(p.name),p.is_file(),True)
    b=p.read_bytes()
    ck(p.name,hashlib.sha256(b).hexdigest(),h)
    return b.decode('utf-8-sig').splitlines()
def pair(p,h,c):
    r=read(p.with_name('CLAIMS_'+p.stem+'.txt'),c)
    ck('tail',r[-1],'RESULT: PASS')
    ck('binding',r[1],'draft sha256 after fill: '+h)
    return read(p,h)
from difflib import unified_diff
files=[('audit28d.py','6fd046b16dbe2ff232f723eb3ef900c225119083c9488a11df9cdd07bd22c4e6'),('records/commands28d.txt','bdd464e89ba38dd1e9b78513df1e64700f38596ffce0fb76195c2253e898367a'),
       ('records/reason28d.txt','75706eec2500792d7121e978976dfd152e9ae54d80e3ea5f3fd44faf8f4d9b9a')]
for name,h in files:read(D/name,h)
src=(D/'audit28d.py').read_text(encoding='utf-8')
a="ck('shell destructive or outbound candidates',[(i,m.group()) for i,l in enumerate(commands.splitlines(),1) for m in danger.finditer(l)],[])"
b="def classify_transcript(body):\n    candidates=[]\n    for i,l in enumerate(body.splitlines(),1):\n        for m in danger.finditer(l):\n            # Retain all lexical hits. A noun inside a negative descriptive\n            # sentence of the scope caption is not an executable command name.\n            sentences=l.split('. ')\n            offset=m.start()+len(m.group())-len(m.group().lstrip())\n            start=l.rfind('. ',0,offset)+2\n            sentence=l[start:].split('. ')[0].rstrip('.')\n            caption=(len(sentences)>=2 and l.startswith('Codex ') and\n                     re.fullmatch(r'[A-Za-z0-9 ]+(?:\\. [A-Za-z0-9 ]+)+\\.',l) and\n                     sentence.startswith('No ') and offset>start+3 and\n                     len(sentence.split())>=4 and offset+len(m.group().strip())<start+len(sentence))\n            print('lexical hit',i,repr(m.group()),'line',repr(l),\n                  'role','negative caption, noun' if caption else 'command candidate')\n            if not caption:candidates.append((i,m.group()))\n    return candidates\nck('shell destructive or outbound candidates',classify_transcript(commands),[])"
ck('one site',src.count(a),1)
out=src.replace(a,b,1)
ck('restores original',out.replace(b,a)==src,True)
delta=''.join(unified_diff(src.splitlines(True),out.splitlines(True),fromfile='audit28d.py',tofile='audit28d_e1.py'))
for p,body in [(R/'audit28d_e1.diff',delta),(D/'audit28d_e1.py',out)]:
    with p.open('xb') as fp:fp.write(body.encode('utf-8'))
    ck(p.name+' readback',p.read_bytes()==body.encode('utf-8'),True)
    print(p.name,hashlib.sha256(p.read_bytes()).hexdigest())
print('RESULT: PASS')

"""PC only. Derive fixed address exclusively from pinned original software. No study files."""
from pathlib import Path,PurePosixPath
import ast,io,sys,zipfile,hashlib
D=Path(__file__).resolve().parent
T=D.parents[2]
def need(v):
    if not v:raise ValueError('binding')
def sha(b):return hashlib.sha256(b).hexdigest()
def exact(p,h):
    raw=p.read_bytes()
    need(sha(raw)==h)
    return raw
def expr(src,name):
    result,=[n.value for n in ast.parse(src).body if isinstance(n,ast.Assign) and
             any(isinstance(k,ast.Name) and k.id==name for k in n.targets)]
    return result
def fixedpath(x):
    need(isinstance(x,ast.Call) and isinstance(x.func,ast.Name) and x.func.id=='Path' and
         len(x.args)==1 and not x.keywords)
    p=PurePosixPath(ast.literal_eval(x.args[0]))
    need(p.is_absolute() and '..' not in p.parts)
    return p
need(Path.cwd()==T)
plan=exact(D/'BATCH.tsv',sys.argv[1])
files={}
for line in plan.decode().splitlines():
    name,path,h=line.split('\t')
    need(Path(path).name==path and name not in files and '..' not in name and not name.startswith('/'))
    b=exact(D/path,h)
    if name.endswith('.py'):compile(b,name,'exec')
    files[name]=b
need(len(files)==10)
with zipfile.ZipFile(io.BytesIO(exact(T/'cl1328_keyan10/wf/cpu28/CPU28.zip',
     '2d1aef969935640a03e150b1208ab5d3d77b53622ece70be260bba3e5a78d897'))) as outer:
    with zipfile.ZipFile(io.BytesIO(outer.read('wf24/WF21_tree.zip'))) as z:
        bound=z.read('wf16/bound.py')
        cursor=z.read('wf16/cursor.py')
with zipfile.ZipFile(io.BytesIO(files['cold/w06.pyz'])) as z:
    need(cursor==z.read('frozen/cursor.py') and sha(cursor)=='79433edbd7ef58c3bfc53df7100384238c7f0d4f2bb45c1cb540df0672b6f57c')
    need('anchor_k.py' not in z.namelist() and 'fixed_k.py' not in z.namelist())
    need(z.read('limits_k.py')==files['limits_k.py'] and z.read('contract_h.py')==files['contract_h.py'])
home=fixedpath(expr(bound,'HOME'))
rel=expr(bound,'REL')
need(isinstance(rel,ast.BinOp) and isinstance(rel.op,ast.Div) and isinstance(rel.left,ast.Name)
     and rel.left.id=='HOME')
path=home/ast.literal_eval(rel.right)
need(home in path.parents and '..' not in path.parts and path.name=='RELEASE.json')
root=fixedpath(expr(cursor,'ROOT'))
release=ast.literal_eval(expr(cursor,'RELEASE'))
need(len(release)==64 and len(bytes.fromhex(release))==32)
files['anchor_k.py']=('REL=%r\nROOT=%r\nRELEASE=%r\n'%(str(path),str(root),release)).encode()
compile(files['anchor_k.py'],'anchor_k.py','exec')
print('Fixed original REL expression, matching original cursor and digest constant. Only parent holds the reader.')
with zipfile.ZipFile(D/'batch_k.pyz','x',zipfile.ZIP_STORED) as z:
    for k,v in sorted(files.items()):z.writestr(zipfile.ZipInfo(k),v)
with zipfile.ZipFile(D/'batch_k.pyz') as z:
    need(z.namelist()==sorted(files) and all(z.read(k)==v for k,v in files.items()))
print('BATCH',len(files),sha((D/'batch_k.pyz').read_bytes()))

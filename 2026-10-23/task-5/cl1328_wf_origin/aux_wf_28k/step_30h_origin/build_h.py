"""PC only. Reproducible, code-only ZIP for the authorized installer. No network."""
from pathlib import Path
import hashlib,sys,io,zipfile
D=Path(__file__).resolve().parent
T=D.parents[2]
def need(t):
    if not t:raise ValueError('build')
def sha(x):return hashlib.sha256(x).hexdigest()
name,h=sys.argv[1:]
need(name in ('SEED','POOL') and T==Path.cwd())
plan=(D/(name+'.tsv')).read_bytes()
need(sha(plan)==h)
files={'frozen/__init__.py':b''}
for row in plan.decode().splitlines():
    target,source,pin=row.split('\t')
    need(target.endswith('.py') and target not in files and not target.startswith('/') and '..' not in target)
    data=(T/source).read_bytes()
    need(sha(data)==pin)
    compile(data,target,'exec')
    files[target]=data
if name=='SEED':
    import ast,re
    def take(file,pin):
        raw=(T/'cl436_womd_reader_implementation/s12/records/cl436_formal_presign/'/file).read_bytes()
        need(sha(raw)==pin)
        return ast.parse(raw)
    def string(node):
        h=ast.literal_eval(node)
        need(type(h) is str and re.fullmatch('[a-f0-9]{64}',h))
        return h
    def const(tree,key):
        value,=[v.value for v in tree.body if isinstance(v,ast.Assign) and
            any(isinstance(x,ast.Name) and x.id==key for x in v.targets)]
        return string(value)
    def old(tree,file):
        value,=[v.args[1] for v in ast.walk(tree) if isinstance(v,ast.Call) and
            isinstance(v.func,ast.Name) and v.func.id=='pinned' and len(v.args)==2
            and isinstance(v.args[0],ast.Constant) and v.args[0].value==file]
        return string(value)
    builder=take('BUILD_SOURCE_S3_REQUEST.py','232825f70c3a154555f44df3fdf36d4db2c17af5f16e3650b4e7e7a6c782ec04')
    deployment=take('FORMAL_DEPLOY_AND_S4_241_R2.py','7c33c3e3b37e8acd6a66024f1cc8692a47e6db87f0bb0541360f2feabd0c3a03')
    presign=take('BUILD_CL436_SOURCE_BOUND_PRESIGN.py','6daf7331a347e1948611bf84617cbcf6f80a0b091d2908df1ec5665c868fb670')
    code='7a2ea553a686f67c41452ba3ff40c02a5765a2bcb3573d5558259792f574184d'
    take('SOURCE_S3_HASH_R2.py',code)
    s1,s2=const(builder,'S1_SHA'),const(builder,'S2_SHA')
    need(s1==old(presign,'SOURCE_S1_METADATA_241.json'))
    need(s2==old(presign,'SOURCE_S2_STAT_241.json')==const(deployment,'BASELINE_SHA'))
    need(const(builder,'SCRIPT_SHA')==code)
    readset=const(deployment,'SET_SHA')
    registry=old(presign,'SOURCE_S3_SHA256_REGISTRY_241.json')
    # Only commitments over provenance pairs. No registry, members or locators are packaged.
    anchor='PAIR=%r\nLINEAGE=%r\nSCRIPT=%r\n'%(sha((readset+registry).encode()),sha((s1+s2).encode()),code)
    need('anchor_h.py' not in files)
    compile(anchor,'anchor_h.py','exec')
    files['anchor_h.py']=anchor.encode()
    print('LOCKED read-set + registry from original writers, matching lineage, original hash procedure')
buf=io.BytesIO()
with zipfile.ZipFile(buf,'w',zipfile.ZIP_STORED) as z:
    for member,data in sorted(files.items()):
        z.writestr(zipfile.ZipInfo(member),data)
dest=D/('w06.pyz' if name=='SEED' else 'pool.pyz')
with dest.open('xb') as stream:stream.write(buf.getvalue())
with zipfile.ZipFile(dest) as z:
    need(z.namelist()==sorted(files) and all(z.read(k)==v for k,v in files.items()))
print('SOURCES',name,h,'MEMBERS',len(files),'SHA256',sha(dest.read_bytes()))

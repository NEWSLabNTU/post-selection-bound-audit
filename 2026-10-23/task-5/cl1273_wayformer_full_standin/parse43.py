"""PC syntax only. No imports of project modules, execution, bytecode or modifications."""
import ast, csv, hashlib, os, pathlib, subprocess, sys
P=pathlib.Path
base=P('wayformer_posttraining_ports/policy31/cl1206_7b')
listing=(base/'cl1229b_offline/production.manifest.sha256').read_bytes()
if hashlib.sha256(listing).hexdigest()!='1cd6216bf2c49869356bc9cf9d58959bb90515139afc64943c1aeb37445a2fe8':
    raise ValueError('manifest')
prefix='/home/thsxw/cl788/wf1206/code/'
with (base/'cl1258_place/PLACEMENT_49.tsv').open(encoding='utf-8-sig') as f:
    sources={r['target'][len(prefix):]:P(r['source']) for r in csv.DictReader(f,delimiter='\t') if r['target'].startswith(prefix)}
items=[s.split('  ',1) for s in listing.decode('ascii').splitlines()]
if len(items)!=43 or set(sources)!={x[1] for x in items}:
    raise ValueError('file membership')
print('index\tpath\tsha256\tparser\tstatus')
for i,(h,n) in enumerate(items,1):
    b=sources[n].read_bytes()
    if hashlib.sha256(b).hexdigest()!=h:
        raise ValueError(n)
    if n.endswith('.py'):
        ast.parse(b,filename=n,mode='exec')
        parser='Python '+sys.version.split()[0]+' ast.parse'
    elif n=='launch/blindfit_launch.sh':
        subprocess.run([r'C:\Program Files\Git\bin\bash.exe','--noprofile','--norc','-n'],input=b,check=True,env={k:v for k,v in os.environ.items() if k.upper() not in ('BASH_ENV','ENV')})
        parser='Git Bash -n'
    else:
        raise ValueError(n)
    print(i,n,h,parser,'PASS',sep='\t')

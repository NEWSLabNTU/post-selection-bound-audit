"""Standalone PC assembly and byte comparison. Does not import any candidate."""
import ast,csv,difflib,hashlib,io,json,zipfile
from pathlib import Path
here=Path(__file__).resolve().parent
root=here.parent
hp=root/'cl1307_keyan10/hp'
prior=root/'cl1307_hp_origin'
def sha(b):return hashlib.sha256(b).hexdigest()
def need(ok):
    if not ok:raise ValueError("PC mismatch")
def read(p,want):
    data=p.read_bytes();need(sha(data)==want);return data
def fresh(p,b):
    p.parent.mkdir(parents=True,exist_ok=True)
    if p.exists():need(p.read_bytes()==b)
    else:
        with p.open('xb') as dst: dst.write(b)
def delta(name,a,b):
    need(a!=b)
    diff=''.join(difflib.unified_diff(a.decode().splitlines(True),b.decode().splitlines(True),
                 'old/'+name if a else '/dev/null','new/'+name))
    fresh(here/'diff'/(name+'.diff'),diff.encode())
base=root/'cl1307_hp_fd'
def assemble():
    original=read(base/'code_only.zip','b825d9e46a7a0cb7f9ae5b9338a4d1d84e66fb7abf98d70dd939209a1ebd2f0f')
    raw=read(base/'files.json','1e0528a0cd59d22c7b54b8ceba8b97c0f9039bc81bd100a72ab26009e856c353')
    rows=read(base/'CODE.tsv','aed3c50a78fd470b55fb90a6b741e85a20b344a1bce34b56ae00bfb2defd5e50')
    paths={r['member']:root/r['local'].replace('\\','/') for r in csv.DictReader(io.StringIO(rows.decode('utf8')),delimiter='\t')}
    files=json.loads(raw)
    need(len(files)==51 and set(files)==set(paths))
    old={k:read(paths[k],v) for k,v in files.items()}
    with zipfile.ZipFile(io.BytesIO(original)) as z:
        need(len(z.namelist())==52 and z.read('files.json')==raw)
        need(all(z.read(k)==v for k,v in old.items()))
    link='hp07_fd.py'
    paths[link]=here/'patches'/link
    data={**old,link:paths[link].read_bytes()}
    for k,b in data.items():
        if k.endswith('.py'):ast.parse(b,filename=k,feature_version=(3,10))
    delta(link,old[link],data[link])
    files={k:sha(data[k]) for k in sorted(data)}
    new=(json.dumps(files,sort_keys=True,indent=1)+'\n').encode()
    fresh(here/'files.json',new)
    delta('files.json',raw,new)
    tsv='member\tsha256\tlocal\n'+''.join(k+'\t'+v+'\t'+str(paths[k].relative_to(root))+'\n' for k,v in files.items())
    fresh(here/'CODE.tsv',tsv.encode())
    delta('CODE.tsv',rows,tsv.encode())
    data['files.json']=new
    archive=io.BytesIO()
    with zipfile.ZipFile(archive,'w') as z:
        for name,b in sorted(data.items()):
            info=zipfile.ZipInfo(name)
            info.create_system=3;info.external_attr=0o100400<<16
            z.writestr(info,b)
    with zipfile.ZipFile(archive) as z:
        need(len(z.namelist())==52 and all(z.read(k)==v for k,v in data.items()))
    fresh(here/'code_only.zip',archive.getvalue())
    tree=sha((json.dumps(sorted(files.items()),separators=(',',':'))+'\n').encode())
    print('prior FD archive unchanged, 50 retained, 1 changed, 50 Python ASTs, 52 archive entries')
    for key,value in [('MANIFEST',sha(new)),('TREE',tree),('BUNDLE',sha(archive.getvalue())),('LINK',files['hp07_fd.py'])]:
        print(key,value)
    if (here/'origin_outer.py').exists():
        before=read(base/'origin_outer.py','671b325412b01201ddc0dfca1fd12989dff66a366416a0dffe10c92c47491487')
        after=(here/'origin_outer.py').read_bytes()
        want=before
        for key,value in [('MANIFEST',sha(new)),('TREE',tree),('BUNDLE',sha(archive.getvalue())),('LINK',files[link])]:
            oldvar=next(row for row in before.splitlines() if row.startswith((key+"=").encode()))
            want=want.replace(oldvar,(key+"='"+value+"'").encode())
        need(want==after)
        priorpc=read(base/'pc_reconcile.py','44c2e86692be2bcf163f352cfb5e80c19d9b291a35dc9ae2f84e5f8182f8756d')
        nowpc=(here/'pc_reconcile.py').read_bytes()
        ast.parse(nowpc,feature_version=(3,10))
        need(sha(new).encode() in nowpc and sha(raw).encode() not in nowpc)
        delta('origin_outer.py',before,after)
        delta('pc_reconcile.py',priorpc,nowpc)
        print('outer',sha(after),'PC',sha(nowpc))
if __name__=='__main__':assemble()

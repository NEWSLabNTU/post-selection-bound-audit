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
def assemble():
    original=read(prior/'code_only.zip','051e2e5c64aa47168fc34fd37707009ff116122b6e1841a55aa7f275d404d7d1')
    raw=read(hp/'files.json','c130be02853237af3d8cbe63fb4d5e42fa4338f5b6eedbec219e38fa6a5295da')
    rows=read(hp/'CODE.tsv','837b853853abfcd6888bfa20e9bf79caf13bed4382718d6e70374ddcb5e950d3')
    paths={r['member']:root/r['local'].replace('\\','/') for r in csv.DictReader(io.StringIO(rows.decode('utf8')),delimiter='\t')}
    files=json.loads(raw)
    need(len(files)==50 and set(files)==set(paths))
    old={k:read(paths[k],v) for k,v in files.items()}
    with zipfile.ZipFile(io.BytesIO(original)) as z:
        need(len(z.namelist())==51 and z.read('files.json')==raw)
        need(all(z.read(k)==v for k,v in old.items()))
    patches={p.relative_to(here/'patches').as_posix():p for p in (here/'patches').rglob('*.py')}
    need(set(patches)=={'hp07_fd.py','entry.py','cl1307_keyan10/hp/controller.py',
                        'cl1307_keyan10/hp/workers.py','cl1307_hp_heldout/sources.py'})
    paths.update(patches)
    data={**old,**{k:p.read_bytes() for k,p in patches.items()}}
    for k,b in data.items():
        if k.endswith('.py'):ast.parse(b,filename=k,feature_version=(3,10))
        if k in patches:delta(k,old.get(k,b''),b)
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
    print('original 50+manifest unchanged, 46 retained, 4 changed, 1 added, 50 Python ASTs, 52 archive entries')
    for key,value in [('MANIFEST',sha(new)),('TREE',tree),('BUNDLE',sha(archive.getvalue())),('LINK',files['hp07_fd.py'])]:
        print(key,value)
    outer=here/'origin_outer.py'
    if outer.exists():
        before=read(prior/'origin_outer.py','b0ce2af7fd8719d36a6dcfae3d094d513bd485910a29bb8a61e0426f92fea638')
        after=outer.read_bytes()
        ast.parse(after,feature_version=(3,10))
        delta('origin_outer.py',before,after)
        priorpc=read(hp/'pc_reconcile.py','2a39ca9b492af8f163cfc9b8870a7122bae0778702a0c7db4866161aa7eb9469')
        nowpc=(here/'pc_reconcile.py').read_bytes()
        need(nowpc==priorpc.replace(sha(raw).encode(),sha(new).encode()))
        delta('pc_reconcile.py',priorpc,nowpc)
        for key,value in [('MANIFEST',sha(new)),('TREE',tree),('BUNDLE',sha(archive.getvalue())),('LINK',files['hp07_fd.py'])]:
            need((key+"='"+value+"'").encode() in after)
        print('outer',sha(after))
if __name__=='__main__':assemble()

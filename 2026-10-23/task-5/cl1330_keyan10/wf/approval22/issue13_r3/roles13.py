"""Verify the role-specific 241 replacement against the original cross-check. PC files only."""
from pathlib import Path
import json, hashlib, runpy, sys, zipfile, csv, io
D=Path(__file__).resolve().parent
T=D.parents[3]
A=D.parent/'addenda'
C=T/'wayformer_posttraining_ports/policy31/cl1206_7b/cl1330/split/pc22/sources/site241'
new,old=C/'first22_r3',C/'first22_r2'
def need(v):
    if not v:raise ValueError('Role or artifact mismatch')
def sha(b):return hashlib.sha256(b).hexdigest()
def checked(p,h):
    b=p.read_bytes()
    need(sha(b)==h)
    return b
def rel(p):return p.relative_to(T).as_posix()
def encode(x):return (json.dumps(x,ensure_ascii=False,sort_keys=True,indent=2)+'\n').encode()
def compare(candidate,rolemap):need(candidate==rolemap['selected'])
pins={'COLD.tsv':'e1a8b04ed614d90db36fd7a383ac9d6b26063f495bbdff44ea31421bdf63ee4c',
      'SOURCES.tsv':'e4bd859385743781b59df190757388a039fbf054a8c6cc691d4a760bea1485b2',
      'COLD.zip':'14b81a33751d9ab158f248c998811f5e4b6fa9c89af2b08b265ab91c625e42aa',
      'RECIPE.json':'e96b75160abae3964b547f7fbfe809c8b57a672c3378c7f382827f24aa4517a0',
      'trust241.py':'42a41923761c37c087e8a79e63b2dc8aa7fa3c93360c62409540f0d79decc300'}
def cross():
    checked(A/'roles22.py','74c50580f3ddb97f5903b5e747330673659c8f2fbf30d8f25199c1647fe06daf')
    prev=runpy.run_path(str(A/'roles22.py'))['cross']()
    need(encode(prev)==checked(A/'ROLES22.json','2ee41dca0e27f79b2c4e5bd7069ada5de35de6d605f6d64c59fb55f3daacbaa3'))
    raw={n:checked(new/n,h) for n,h in pins.items()}
    rows=list(csv.DictReader(io.StringIO(raw['SOURCES.tsv'].decode()),delimiter='\t'))
    src={r['relative_to_code']:r['sha256'] for r in rows}
    need(len(rows)==len(src)==54)
    for r in rows:checked(Path(r['candidate_on_PC']),r['sha256'])
    table={n:h for h,n in (x.split('\t') for x in raw['COLD.tsv'].decode().splitlines())}
    with zipfile.ZipFile(io.BytesIO(raw['COLD.zip'])) as z:
        need(len(z.namelist())==len(table)==64 and {k:sha(z.read(k)) for k in z.namelist()}==table)
    need(src=={k[5:]:h for k,h in table.items() if k.startswith('code/')})
    pre={n:h for h,n in (x.split('\t') for x in (old/'COLD.tsv').read_text().splitlines())}
    name='code/apply_session.py'
    target='241/'+name
    need(table==dict(pre,**{name:'add107d48f49895f2cf86690686b52ad4e27435b3698f58aa25ae27d44309297'}))
    need(pre[name]!=table[name] and prev['selected'][target]==pre[name])
    before=json.loads((old/'RECIPE.json').read_bytes())
    before['sources']['apply_session.py']=table[name]
    need(before==json.loads(raw['RECIPE.json']) and before['state']=='UNBOUND' and before['sources']==src)
    outer=(old/'trust241.py').read_bytes()
    for n in ['COLD.tsv','RECIPE.json']:
        p=sha((old/n).read_bytes()).encode()
        need(outer.count(p)==1)
        outer=outer.replace(p,pins[n].encode())
    need(outer==raw['trust241.py'])
    for n,h in pins.items():
        if n.endswith('.tsv'):
            prev['manifests'][rel(new/n)]=dict(prev['manifests'].pop(rel(old/n)),sha256=h)
        else:
            prev['evidence'].pop(rel(old/n))
            prev['evidence'][rel(new/n)]=h
    prev['selected'][target]=table[name]
    prev['historical_only'].append(dict(source=rel(old/'SOURCES.tsv'),line=4,old=pre[name],target=target,selected=table[name]))
    need(len(prev['historical_only'])==13 and pre[name] not in prev['selected'].values())
    return prev
if __name__=='__main__':
    r=cross()
    for row in r['historical_only']:
        try:compare(dict(r['selected'],**{row['target']:row['old']}),r)
        except ValueError:continue
        raise RuntimeError('old role accepted')
    p=D/'ROLES13.json'
    if sys.argv[1:]==['--write']:
        with p.open('xb') as out:out.write(encode(r))
    need(p.read_bytes()==encode(r))
    print(len(r['selected']),len(r['historical_only']),sha(encode(r)))

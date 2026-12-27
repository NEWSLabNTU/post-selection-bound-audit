"""Offline code preparation. No imports from the reviewed program. No admission or prelog."""
import ast, csv, hashlib, io, json, zipfile
from pathlib import Path

here=Path(__file__).resolve().parent
root=here.parent
project=root/'cl1307_keyan10'
hp=project/'hp'
def require(ok):
    if not ok: raise ValueError("PC binding failed")
def sha(data):
    return hashlib.sha256(data).hexdigest()
def wire(o):
    return (json.dumps(o,separators=(',',':'))+'\n').encode()
def read(p,h):
    data=p.read_bytes()
    require(sha(data)==h)
    return data
def table(p,h):
    return list(csv.DictReader(io.StringIO(read(p,h).decode('utf-8-sig')),delimiter='\t'))
def build():
    raw=read(hp/'files.json','c130be02853237af3d8cbe63fb4d5e42fa4338f5b6eedbec219e38fa6a5295da')
    files=json.loads(raw)
    code=table(hp/'CODE.tsv','837b853853abfcd6888bfa20e9bf79caf13bed4382718d6e70374ddcb5e950d3')
    require(len(code)==len(files)==50 and {r['member']:r['sha256'] for r in code}==files)
    payload={}
    for row in code:
        name=row['member']
        path=(root/row['local'].replace('\\','/')).resolve(strict=True)
        require(root in path.parents and name.split('/')[-1]==path.name)
        data=read(path,files[name])
        if name.endswith('.py'): ast.parse(data,filename=name)
        payload[name]=data
    require(sum(n.endswith('.py') for n in files)==49)
    payload['files.json']=raw
    refs=[read(project/'work'/n,h) for n,h in [
        ('revhp.txt','e32966df65da021864d2828f156dfeb4e8f59b435861e186f20fb56cf2c62485'),
        ('revhp2.txt','c9e5cfeaf6bcc8a7168a962d78fbefa6e25d830e3e0a854cb11c8097eed92d96')]]
    require(all(b'PASS' in b for b in refs) and sha(raw).encode() in refs[1])
    read(project/'OWNER_HP_CL1307.txt','694e88974a714099b6ee21c33d5b35c02273dbaeb25a4b229f271fab0ef949f6')
    read(project/'REQUEST_HP_CL1307.md','12b2aa7368106f428f6deb1367eaeacb29d41784d2c0818cdc0e1a95d51f8672')
    plan=table(hp/'PLAN.tsv','4c32df9542b47a563eca283bf3056d5bb80e18a31c0589b47670aac24193b83f')
    require(len(plan)==18 and all(r['run']=='HP07-a01' and r['state']=='NOT_SPENT' for r in plan))
    p=ast.parse(payload['cl1307_hp_heldout/pins.py'])
    pins=next(ast.literal_eval(n.value) for n in p.body if isinstance(n,ast.Assign) and n.targets[0].id=='PINS')
    work='/home/thsxw/cl999_ho7b_decision'
    prior=work+'/private_ho7b_a1'
    names={'attributes':work+'/inputs/window_attributes.csv','cache':work+'/cache','common':prior+'/common.npz'}
    for s,p in sorted(pins.items()):
        names.update({f'ledger_{s}':p['ledger_dir'],f'a1_{s}':prior+f'/system_{s}.npz',
            f'fit_{s}':work+f'/inputs/handoffs/s{s}.bin',
            f'combo_{s}':f'/home/thsxw/cl131/cl1005_multiobj/heldout/prelabel/a1/prelabel_{s}.npz'})
    for s,p in sorted(pins.items()):
        names[f'weight_{s}']=f"/home/thsxw/cl131/formal_s{s}/ckpt/"+p['checkpoint_filename']
    require(list(names)==[r['item'] for r in plan])
    objects=[[r['phase'],r['item'],names[r['item']],r['historical_bindings'],int(r['members'])] for r in plan]
    require(sum(r[4] for r in objects if r[0]=='H')==24104 and sum(r[4] for r in objects if r[0]=='pair')==3)
    buf=io.BytesIO()
    with zipfile.ZipFile(buf,'w',compression=zipfile.ZIP_STORED) as z:
        for name,data in sorted(payload.items()):
            info=zipfile.ZipInfo(name)
            info.create_system=3
            info.external_attr=0o100400<<16
            z.writestr(info,data)
    with zipfile.ZipFile(buf) as z:
        require(len(z.namelist())==51 and all(z.read(k)==v for k,v in payload.items()))
    print('files',len(files),'syntax',49,'H',24104,'pair',3,'reviews',len(refs))
    print('manifest',sha(raw),'tree',sha(wire(sorted(files.items()))))
    print('object list binding',sha(wire(objects)))
    print('code zip',sha(buf.getvalue()),len(buf.getvalue()))
    return buf.getvalue()
if __name__=='__main__':
    bundle=build()
    out=here/'code_only.zip'
    if not out.exists():
        with out.open('xb') as f: f.write(bundle)
    require(out.read_bytes()==bundle)
    print('PASS PC bytes. No admission, no reservation, no execution.')

from pathlib import Path
import hashlib,ast,base64,zipfile,io,json
D=Path(__file__).resolve().parent
S=D.parent/'cl1329_keyan10/hp29'
H=lambda b:hashlib.sha256(b).hexdigest()
M='8df213de9cb2d8476f538312df868bf8b6db9735b1b305616fb46e92d625d7df'
index=(S/'FILES.tsv').read_bytes()
assert H(index)==M and H((S/'delta.diff').read_bytes())=='79c9828c673888050025dc9c9040c982c8400e7b73eb2f0f99c3207cc60273c4'
groups={}
data={}
for line in index.decode().splitlines():
    h,path=line.split('\t')
    sub,n=path.split('/')
    assert Path(n).name==n and n not in data
    b=(S/n).read_bytes()
    assert H(b)==h
    if n.endswith('.py'):ast.parse(b,feature_version=(3,10))
    data[n]=b
    groups.setdefault(sub,{})[n]=(h,base64.b64encode(b).decode())
assert len(data)==18 and sorted(map(len,groups.values()))==[1,4,6,7]
with zipfile.ZipFile(io.BytesIO(data['bound24_r2.zip'])) as z,zipfile.ZipFile(D.parent/'cl1324_hp_origin/bound24_r2.zip') as prior:
    assert z.namelist()==prior.namelist() and len(z.namelist())==22
    changes=[]
    for n in z.namelist():
        old,new=prior.read(n),z.read(n)
        if new!=old:
            changes.append(n)
            if n!='projection.json':
                assert old.replace(b'mtr06_accepted',b'mtr06_resource_clear')==new
    assert sorted(Path(x).name for x in changes)==['limits18.py','operator_inputs.py','projection.json']
    for x in json.loads(z.read('projection.json'))['modules'].values():
        assert H(z.read(x['path']))==x['sha256']
    print(changes)
def literals(name):
    return {s.targets[0].id:ast.literal_eval(s.value) for s in ast.parse(data[name]).body if isinstance(s,ast.Assign) and isinstance(s.targets[0],ast.Name) and isinstance(s.value,(ast.Dict,ast.Constant))}
for key in ['accept24_split','custody24','load24']:
    for name,h in literals(key+'.py')['PINS'].items():
        if '.' not in name:name+='.zip' if name=='bound24_r2' else '.py'
        assert H(data[name])==h
for name,keys in {'disk26':'hp25 quota26','hp25':'coordinator24 supply25','coordinator24':'registrar24','registrar24':'custody24','event241_r2':'accept24_split load24','origin_inputs24':'event241_r2 load24'}.items():
    for target in keys.split():
        assert H(data[target+'.py']).encode() in data[name+'.py']
assert literals('supply25.py')['TERMINAL29']==json.loads((D.parent/'cl131_post_seed2_tools/phase_b/ssh_log/9830_10.4.42.241/stdout.txt').read_bytes().splitlines()[1])
template=(D/'install.src').read_text()
source=template.replace('@GROUPS@',repr(groups)).replace('@MAN@',M)
ast.parse(source.split("<<'INSTALL'\n")[1].split('\nINSTALL')[0],feature_version=(3,10))
assert source.isascii()
with (D/'install29.sh').open('xb') as out:out.write(source.encode())
print(len(data),sum(map(len,data.values())),H(source.encode()))

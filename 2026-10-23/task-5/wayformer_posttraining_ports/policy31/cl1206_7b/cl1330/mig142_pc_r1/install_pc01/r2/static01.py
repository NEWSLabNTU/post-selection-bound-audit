"""PC only, ensure the synthetic request contains exactly the three reviewed byte strings.
No script generation on disk, shell execution, credentials, network, real permit or run().
"""
from pathlib import Path
import ast,hashlib,re,json
D=Path(__file__).resolve().parent
def read(p,h):
    b=p.read_bytes()
    got=hashlib.sha256(b).hexdigest()
    print(p.name,'expected',h,'observed',got)
    assert h==got
    return b
render=read(D/'render142.py','dc4eb5300eb33cd2f3ef55ba4fd0e773a91cf30b2cd3ce40556d84e97bbb000e')
code=read(D/'put142.py','9959461f5185acfe02c528d3892adf00f41b50bbaab6299d7983f9a9977f6744')
raw=read(D.parent/'CODE29.zip','e648a7b79d0c2b09f11f9c52e7b47cd99c6d4bcb95c198117c52e7177ce3cde9')
table=read(D.parent/'FILES29.tsv','3d39728eb41c36303f3964e6fd73fc0d33d08cb1d12327733b9bb6f1840fbe7d')
wrapper=read(Path('cl471_wayformer_training/remote/ssh142.py'),'03269fe1a22f6dc1e8cdea8f7506f6be4ab5ed72ee54b70ab80379023748dc2d')
r={};p={}
exec(compile(render,'render142.py','exec'),r)
exec(compile(code,'put142.py','exec'),p)
files=p['unpack'](raw,table)
name=r['NAME']
t=dict(number=name,scope=name,grant=hashlib.sha256(b'PC ONLY NOT A GRANT').hexdigest(),program=r['PROGRAM'],
       archive=r['ARCHIVE'],manifest=r['MANIFEST'],proposal=r['PROPOSAL'])
script=r['render'](t,code,raw,table).decode('ascii')
assert script.startswith('nvidia-smi --help') and script.endswith('\nWF142_SOFTWARE\n')
for node in ast.parse(wrapper).body:
    if isinstance(node,ast.Assign) and getattr(node.targets[0],'id',None) in ('DENY','RM'):
        assert not re.search(node.value.args[0].value,script)
        print(node.targets[0].id,'expected no match observed no match')
source=script.split("<<'WF142_SOFTWARE'\n")[1].rsplit('WF142_SOFTWARE\n',1)[0]
fields=[bytes.fromhex(v) for v in re.findall(r"bytes\.fromhex\('([a-f0-9]+)'\)",source)]
assert fields==[p['pack'](t),code,raw,table]
print('expected four bound byte strings observed',len(fields))
print('expected 29 observed',len(files),'logical_bytes',sum(map(len,files.values())))
print('No issue or install. No site-side code execution.')

"""Independent local decoding and static command verification. No packer imports, process launches or network."""
from pathlib import Path
from hashlib import sha256
import ast,base64,binascii,datetime,io,json,re,zipfile
here=Path(__file__).resolve().parent
d=here.parent
root=d.parent
def H(b):return sha256(b).hexdigest()
def require(v):
    if not v:raise ValueError("HOLD")
def pin(path,expected):
    b=path.read_bytes()
    print(path.relative_to(root),len(b),expected,H(b),file=log)
    require(H(b)==expected)
    return b
def archive(data,expected):
    with zipfile.ZipFile(io.BytesIO(data)) as z:
        require(sorted(z.namelist())==sorted(expected))
        contents={k:z.read(k) for k in expected}
        for k,v in expected.items():
            print(k,v,H(contents[k]),file=log)
            require(H(contents[k])==v)
        return contents
with (here/'CHECK.txt').open('x',encoding='utf-8') as log:
    print(datetime.datetime.now().astimezone().isoformat(),'LOCAL ONLY python -I -B cl1324_wf_origin/cold24/verify.py',file=log)
    print('path bytes expected_sha256 observed_sha256',file=log)
    pin(d/'HOLD24_LOCAL.txt','0f7440ee15a7df835ea2f04abf09714d2491627745f23f771b5172b400ed3a2c')
    chain=json.loads(pin(d/'CHAIN24.json','7af51129f9a93f766d94d1fda6154da504cf06186b8a4a3e83e03445b76b3a0a'))['files']
    originals={n:pin(d/n,h) for n,h in chain.items()}
    old=pin(d/'inactive241.sh','a07a963433fc55b0c5e3d43197c596085e8c87dd64ff444c8cf82f1fe89dc8f3').decode('ascii')
    new=pin(here/'inactive241_hex.sh','4aac3c245ee4f6a1b971cb35625bfa426bcd837d9f153636de50b1f02544f68f').decode('ascii')
    guard=pin(root/'cl131_post_seed2_tools/phase_b/ssh_log.py','a921bbcccfaa8e6647291d72f8651666ff7786c9a075389d73f832d0a3abe3a2')
    rules={node.targets[0].id:ast.literal_eval(node.value.args[0]) for node in ast.parse(guard).body
           if isinstance(node,ast.Assign) and getattr(node.targets[0],'id',None) in ('DENY','RM')}
    require(set(rules)=={'DENY','RM'} and all(re.search(pattern,new) is None for pattern in rules.values()))
    decode="""/usr/bin/python3 -I -B -S -c 'import sys; sys.stdout.buffer.write(bytes.fromhex(sys.stdin.read()))'"""
    require(new.count(decode)==2)
    compare=new.replace(decode,'base64 -d')
    visible=new
    for tag,name in [('INSTALLER24','install24.py'),('STAGE24','STAGE24.zip')]:
        prefix="<<'"+tag+"'"
        require(new.count(prefix)==1)
        body=new.split(prefix,1)[1].split('\n',1)[1].split('\n'+tag+'\n',1)[0]
        require(re.fullmatch('[0-9a-f]{2,128}(?:\n[0-9a-f]{2,128})*',body))
        recovered=binascii.unhexlify(body.replace('\n',''))
        require(recovered==originals[name])
        print('exact byte match',name,len(recovered),H(recovered),file=log)
        compare=compare.replace(body,base64.b64encode(recovered).decode('ascii'),1)
        visible=visible.replace(body,'[data omitted from display: '+name+']',1)
    require(compare==old)
    print('Exact command stream after reverting ONLY decoder and representation. Wrapper DENY and RM unchanged, no matches.',visible,sep='\n',file=log)
    manifest=json.loads(originals['MANIFEST.json'])
    members=archive(originals['STAGE24.zip'],dict(manifest,**{'MANIFEST.json':chain['MANIFEST.json']}))
    wf=json.loads(members['wf24/WF21.json'])['code']
    archive(members['wf24/WF21_tree.zip'],wf)
    with zipfile.ZipFile(io.BytesIO(members['WF_O_ENTRY.zip'])) as z:
        om=json.loads(z.read('FILES.json'))
    archive(members['WF_O_ENTRY.zip'],dict(om,**{'FILES.json':'1b34aed14ec80fe887a1ed63cb9af2860e5c0913ed2cf07f66c6963004422b5f'}))
    require((len(originals),len(members),len(wf),len(om)+1)==(9,18,81,19))
    print('PC verification complete 9/9 18/18 81/81 19/19. No SSH, installation, registration, reservation or approval.',file=log)

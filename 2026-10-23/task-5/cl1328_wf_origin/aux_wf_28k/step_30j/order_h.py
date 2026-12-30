"""Pure W06 wire serializer. No actual custody, file I/O, remote call, signing or grant.
Load this and the matching contract_h in the same trusted package. Originals stay with their holders.
"""
from .contract_h import ROLES,validate,sha,pin,need,keys,encode
import ast,io,zipfile
OWNER='bf11e6d504751cd3503fca614126088f577edf6b047a776f2f8ef299a252190b'
PLAN='f0e9a6d0a5635ef52cf77cd051eddc09f6a50d9e6ed330cd39f0814a0bec6ed5'
SCOPE='8298a50555446008a14da80e79e3b978c4b80c6f36d51b27b64f2863bb5d8c20'
BUILD='8133f23b47a2007645beb3d9bfcfb1e436d936c25b328c57cd4c4016cfdd336c'
PROGRAM='bd395341e4cc3b0bb902155db9945d5c407cff80f3873d6badfd5fae18807d04'

def origin(program_bytes):
    need(type(program_bytes) is bytes and sha(program_bytes)==PROGRAM)
    with zipfile.ZipFile(io.BytesIO(program_bytes)) as z:
        tree=ast.parse(z.read('frozen/cursor.py'))
    def value(key):
        item,=[v.value for v in tree.body if isinstance(v,ast.Assign)
             and any(isinstance(t,ast.Name) and t.id==key for t in v.targets)]
        return item
    root=value('ROOT')
    need(isinstance(root,ast.Call) and isinstance(root.func,ast.Name) and root.func.id=='Path'
         and len(root.args)==1 and not root.keywords)
    release=ast.literal_eval(value('RELEASE'))
    need(pin(release))
    return ast.literal_eval(root.args[0]),release

def keeper_candidate(role,*,program_bytes,checks,gates,sources,seals,mode,first):
    """Original custodian only. Digest alone can be given to the authorized issuer in-domain."""
    v=dict(owner=OWNER,role=role,build=BUILD,checks=checks,gates=gates,
           sources=sources,seals=seals,mode=mode,first=first)
    need(validate(v,role,OWNER,BUILD)==origin(program_bytes)[1])
    b=encode(v)
    return b,sha(b)

def order_candidate(role,*,custody,start,until,controls):
    """Exact unsigned bytes. A checksum is not approval. No default assertions of authority."""
    need(role in ROLES and pin(custody) and type(start) is type(until) is int and 0<start<until)
    flags='once exclusive original unused unrevoked offline'.split()
    keys(controls,flags+['downstream_release'])
    need(all(controls[k] is True for k in flags) and controls['downstream_release'] is False)
    b=encode(dict(owner=OWNER,scope=SCOPE,plan=PLAN,role=role,program=PROGRAM,
                  custody=custody,start=start,until=until,**controls))
    return b,sha(b)

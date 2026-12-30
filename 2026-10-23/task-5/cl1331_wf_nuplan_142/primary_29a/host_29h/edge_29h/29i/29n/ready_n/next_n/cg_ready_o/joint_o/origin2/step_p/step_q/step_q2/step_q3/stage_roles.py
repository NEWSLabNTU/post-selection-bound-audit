"""Local reproducible split layout from two independently pinned software inputs only."""
import ast
import base64
import hashlib
import json
from pathlib import Path
import sys
import zlib

base=Path(__file__).resolve().parent
def eq(label,actual,expected):
    print(label,'observed',actual,'expected',expected,flush=True)
    if actual!=expected:
        raise SystemExit(1)

def digest(data):
    return hashlib.sha256(data).hexdigest()

def raw(path,h):
    data=path.read_bytes()
    eq(str(path),digest(data),h)
    return data

def put(root,name,data):
    eq('leaf '+name,Path(name).name,name)
    with (root/name).open('xb') as f:
        eq('bytes '+name,f.write(data),len(data))
    raw(root/name,digest(data))

def main():
    own,peers=sys.argv[1:]
    raw(Path(__file__),own)
    binds=json.loads(raw(base/'PEER_SOURCES.json',peers))
    script=raw(base/'install_only_q2.sh','4fed8012d7a9539705d4df8e7f13b22a35b2506f299b9bd2954b06991ea86565')
    tree=ast.parse('\n'.join(script.decode('ascii').splitlines()[4:-1]))
    payload,=[ast.literal_eval(t.value) for t in tree.body
              if isinstance(t,ast.Assign) and t.targets[0].id=='PAYLOAD']
    unpack=lambda v:base64.b64decode(v,validate=True)
    envelope=json.loads(zlib.decompress(unpack(payload)))
    index=unpack(envelope['manifest'])
    eq('image',digest(index),'47a7afc66bf2afe395daf1ffb5a329af1ef67935aa87270e68341a0e13cee542')
    programs={name:unpack(v) for name,v in envelope['files'].items()}
    first=base/'program'
    second=base/'oversight'
    local={n:raw(Path(r['file']),r['sha256']) for n,r in binds.items()}
    verify=local['MODULES_Q2.sha256']
    eq('CL812',digest(verify),'09029e5bd3db09021c4eb28934028338aa25dcf428f426a09b8e693b175d514f')
    independent={name:h for h,name in (row.split() for row in verify.decode().splitlines())}
    eq('independent list',len(independent),20)
    eq('local extras',sorted(local),['MODULES_Q2.sha256','bounded_q.py','linux_q.py','live_q2.py','local29p.py'])
    eq('shared',len(set(independent)-set(local)),16)
    eq('exact common software',all(digest(programs[n])==independent[n] for n in set(independent)-set(local)),True)
    eq('independent-only pins',all(digest(local[n])==independent[n] for n in local if n.endswith('.py')),True)
    eq('holder pin',digest(programs['live_q2.py']),'590fe712bab04ffe286d1e7136f2e7b91a952747e7d649a561bc69fc2a57391d')
    eq('two distinct live modules',programs['live_q2.py']!=local['live_q2.py'],True)
    eq('host inventory',{n:(len(buf),digest(buf)) for n,buf in programs.items()}==
       {n:(length,sha) for n,length,sha in json.loads(index)['modules']},True)
    first.mkdir()
    second.mkdir()
    for n,buf in (programs|{'MANIFEST_Q2.json':index}).items():
        put(first,n,buf)
    for n,buf in local.items():
        put(second,n,buf)
    raw(Path(__file__),own)
    print('PASS PC copies only, two roots, software 20 + 4, two manifests')

if __name__=='__main__':
    main()

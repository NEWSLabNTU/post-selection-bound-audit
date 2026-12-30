"""From T5: python -IB path/to/build.py path/to/descriptor.json NEW_NAME"""
import ast
from hashlib import sha256
import json
from pathlib import Path
import re
import stat
import sys
import zlib

OUT=Path(__file__).resolve().parent
T5=OUT.parents[2]
PROTOCOL='afca12db098980dbd8029543b9a5aa2094145eb538e7308335ce3ec3042db060'
PARENT_FILES='dd2c4e0a56e37054656fe2dacbf5e1bb15a37f9c97101c9fbfe3a98b23e957aa'
SSH='a921bbcccfaa8e6647291d72f8651666ff7786c9a075389d73f832d0a3abe3a2'
HEAD="""nvidia-smi --help >/dev/null 2>&1 || exit $?
set -eu
umask 077
ulimit -c 0
export CUDA_VISIBLE_DEVICES='' NVIDIA_VISIBLE_DEVICES=void CUDA_CACHE_DISABLE=1 XDG_CACHE_HOME=/dev/null
exec /mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python -IBS - <<'PY_AB_DELTA'
"""

def need(ok,code):
    if not ok: raise ValueError(code)

def sha(b): return sha256(b).hexdigest()

def local(rel,description=False):
    need(type(rel) is str and rel and rel.isascii(),'local')
    name=rel.replace('\\','/')
    if description and Path(name).is_absolute():
        name=Path(name).relative_to(T5).as_posix()
    need(name.endswith(('.json',) if description else ('.py','.json','.tsv','.sh')),'local-extension')
    p=T5
    seq=name.split('/')
    for i,part in enumerate(seq):
        need(re.fullmatch('[A-Za-z0-9_-][A-Za-z0-9._-]{0,254}',part) and not part.endswith('.')
             and not re.fullmatch(r'(?i)(con|aux|prn|nul|com\d|lpt\d)(?:\..*)?',part),'local-component')
        p=p/part
        s=p.lstat()
        need((stat.S_ISREG(s.st_mode) if i==len(seq)-1 else stat.S_ISDIR(s.st_mode)) and
             not getattr(s,'st_file_attributes',0)&0x400,'local-link-or-type')
    need(p.resolve(strict=True)==p,'local-origin')
    return p.read_bytes()

def protocol():
    raw=local((OUT/'protocol.py').relative_to(T5).as_posix())
    need(sha(raw)==PROTOCOL,'protocol-source')
    namespace={'__name__':'delta_lib'}
    exec(compile(raw,'protocol.py','exec'),namespace)
    return raw.decode('ascii').replace('\r\n','\n'),namespace

def pack(spec):
    source,m=protocol()
    manifest=local((OUT.parent/'abdeploy29k/FILES.tsv').relative_to(T5).as_posix())
    need(sha(manifest)==PARENT_FILES,'original-table')
    old=set(line.split('\t')[0] for line in manifest.decode('ascii').splitlines())
    need(len(old)==53,'original-count')
    protected=old.union(m['dirs_of'](old))
    need(type(spec) is list and spec,'array')
    pairs=[]
    for row in spec:
        need(type(row) is list and len(row)==3 and all(type(x) is str for x in row),'triple')
        rel,name,pin=row
        need(re.fullmatch('[0-9a-f]{64}',pin),'pin')
        m['clean'](name)
        need(name not in protected and not set(m['dirs_of']([name])).intersection(old),'original')
        data=local(rel)
        need(sha(data)==pin,'content')
        pairs.append((name,data))
    files,table=m['validate'](pairs)
    src=source+"\nBUNDLE = "+repr(sha(table))+"\nITEMS = [\n"
    src+=''.join('    '+repr((name,zlib.compress(b,9).hex()))+',\n' for name,b in pairs)
    src+=']\nraise SystemExit(main())\n'
    compile(src,'<fixed-delta>','exec')
    wire=(HEAD+src+'PY_AB_DELTA\n').encode('ascii')
    wrapper=local('cl131_post_seed2_tools/phase_b/ssh_log.py')
    need(sha(wrapper)==SSH,'wrapper')
    guards={s.targets[0].id:ast.literal_eval(s.value.args[0]) for s in ast.parse(wrapper).body
        if isinstance(s,ast.Assign) and getattr(s.targets[0],'id',None) in ('DENY','RM')}
    need(len(guards)==2 and all(re.search(pat,wire.decode('ascii')) is None for pat in guards.values()),'wrapper-rules')
    return table,wire,sum(map(len,files.values())),len(files)

def build(path,tag):
    need(re.fullmatch(r'[A-Za-z0-9_-]{1,80}',tag) and not re.fullmatch(r'(?i)(con|aux|prn|nul|com\d|lpt\d)',tag),'output-subdir')
    root=OUT/tag
    need(not root.exists(),'output-occupied')
    raw=local(path,description=True)
    table,wire,n,count=pack(json.loads(raw.decode('utf-8-sig')))
    root.mkdir(mode=0o700)
    for k,b in [('FILES.tsv',table),('request.sh',wire)]:
        f=root/k
        with f.open('xb') as stream:
            need(stream.write(b)==len(b),'write')
        need(f.read_bytes()==b,'readback')
    return dict(files=count,bytes=n,bundle_sha256=sha(table),request_bytes=len(wire),
                request_sha256=sha(wire),descriptor_sha256=sha(raw))

if __name__=='__main__':
    need(len(sys.argv)==3,'usage')
    print(json.dumps(build(*sys.argv[1:]),sort_keys=True,separators=(',',':')))

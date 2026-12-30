nvidia-smi --help >/dev/null 2>&1 || exit $?
export CUDA_VISIBLE_DEVICES= PYTHONDONTWRITEBYTECODE=1
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1
exec /mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python3.10 -IBS -X utf8 - <<'P06_BASE_PY'
"""P06 installation evidence only. No target module import or worker report."""
import base64, csv, hashlib, io, json, os, re, stat, sys
from email.parser import BytesHeaderParser

LOCK = {
    "host": "newslab-server-241",
    "alias": "/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python",
    "python": "/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python3.10",
    "exe": "181f1035a41fb4dcfe6b56fd0fc7bbe3bd80eb361b55a1d54ad44bcb36c508c8",
    "numpy": "6ae17b070c0f70a8e3cad89a510a256942e5a1f37ea5feb120cec167ed2a6236",
    "native": "c634eaf05367af02b815cf3d2020fbeee9b47426af1fe26cf3189e4798932dc5",
    "external": {
        "cl149_gate": [
            "/home/thsxw/cl131/cl149_gate/cl149_gate.py",
            14560,
            "3233149544f42ee7047c720ef71b353b2bee778d127dec928b7281f836de45f8"
        ],
        "cl131": [
            "/home/thsxw/cl131/formal_s20261007/code/cl131/__init__.py",
            31,
            "989f1fc5d0d5cb71f5ad67a55751b0d6e16c4684b19f73c59a6f0ae2a624c126"
        ],
        "cl131.common": [
            "/home/thsxw/cl131/formal_s20261007/code/cl131/common.py",
            6766,
            "26b6cd53f62f0338f41668a4da7526b055c24b6fc907240e8dff84dce12211aa"
        ],
        "cl131.scoring": [
            "/home/thsxw/cl131/formal_s20261007/code/cl131/scoring.py",
            9884,
            "3c8b467814eb20aa9fe3df65785c8776c9eef127cfd809133fb70c77845f3231"
        ]
    }
}
SCOPE = dict(step='01_s06_f3', seed=20261006, purpose='minimum_usability_gate')
PREFIX = LOCK['python'].rsplit('/bin/',1)[0]
SITE = PREFIX+'/lib/python3.10/site-packages/'
EXT = 'numpy/_core/_multiarray_umath.cpython-310-x86_64-linux-gnu.so'
# Literal lookup candidates only. Distribution versions are read from METADATA.
DIST = {'numpy':'numpy-2.2.6.dist-info/', 'h5py':'h5py-3.16.0.dist-info/'}
PATHS = {'python':LOCK['python'], 'header':PREFIX+'/include/python3.10/patchlevel.h',
         'native':SITE+EXT, **{k:v[0] for k,v in LOCK['external'].items()}}
for name, directory in DIST.items():
    PATHS[name]=SITE+name+'/__init__.py'
    for leaf in ('METADATA','RECORD'):
        PATHS[name+'.'+leaf]=SITE+directory+leaf


class Hold(Exception):
    pass


def need(ok, field):
    if not ok:
        raise Hold(field)


def sha(data):
    return hashlib.sha256(data).hexdigest()


def encode(value):
    return (json.dumps(value,sort_keys=True,separators=(',',':'),ensure_ascii=False,
                       allow_nan=False)+'\n').encode('utf8')


class Install:
    def host(self):
        return os.uname().nodename

    def alias(self):
        return os.path.realpath(LOCK['alias'],strict=True)

    def read(self, key):
        # Only the supplied literal paths. No search, fallback, or mutable input path.
        path=PATHS[key]
        directory=os.O_DIRECTORY|os.O_PATH|os.O_NOFOLLOW|os.O_CLOEXEC
        leaf=os.O_RDONLY|os.O_CLOEXEC|os.O_NOFOLLOW|os.O_NONBLOCK|os.O_NOCTTY
        handles=[]
        def take(name,flags,parent):
            fd=os.open(name,flags,dir_fd=parent)
            handles.append((parent,name,fd))
            return fd
        def version(s):
            return (s.st_dev,s.st_ino,s.st_mode,s.st_size,s.st_mtime_ns,s.st_ctime_ns)
        try:
            at=take('/',directory,None)
            parts=path.split('/')[1:]
            for part in parts[:-1]:
                at=take(part,directory,at)
            pre=os.stat(parts[-1],dir_fd=at,follow_symlinks=False)
            need(stat.S_ISREG(pre.st_mode) and pre.st_size>0,key)
            fd=take(parts[-1],leaf,at)
            need(version(pre)==version(os.fstat(fd)),key)
            with os.fdopen(fd,'rb',closefd=False) as src:
                data=src.read(pre.st_size+1)
            need(len(data)==pre.st_size and version(pre)==version(os.fstat(fd)),key)
            for parent,part,handle in handles:
                s=os.stat(part,dir_fd=parent,follow_symlinks=False)
                need(version(s)==version(os.fstat(handle)),key)
            return data
        finally:
            for _,_,fd in reversed(handles):
                os.close(fd)


def distribution(name, data):
    meta=data[name+'.METADATA']
    headers=BytesHeaderParser().parsebytes(meta)
    versions=headers.get_all('Version',[])
    need(headers.get_all('Name',[])==[name] and len(versions)==1 and
         re.fullmatch(r'[0-9]+\.[0-9]+\.[0-9]+',versions[0]),'metadata.'+name)
    need(name+'-'+versions[0]+'.dist-info/'==DIST[name], 'locator.'+name)
    records=csv.reader(io.StringIO(data[name+'.RECORD'].decode('utf8'),newline=''),strict=True)
    files={name+'/__init__.py':data[name],DIST[name]+'METADATA':meta}
    if name=='numpy':
        files[EXT]=data['native']
    seen=set()
    for row in records:
        if not row or row[0] not in files:
            continue
        rel=row[0]
        value=files[rel]
        code=base64.urlsafe_b64encode(hashlib.sha256(value).digest()).decode().rstrip('=')
        need(rel not in seen and row==[rel,'sha256='+code,str(len(value))], 'record.'+name)
        seen.add(rel)
    need(seen==set(files),'record.'+name)
    return versions[0]


def collect(reader):
    host=reader.host()
    need(host==LOCK['host'],'host')
    need(reader.alias()==LOCK['python'],'python_alias')
    data={}
    missing=[]
    for k in PATHS:
        try:
            data[k]=reader.read(k)
        except FileNotFoundError:
            missing.append(k)
    if missing:
        return dict(kind='MISSING_INSTALLATION',scope=SCOPE,missing=missing)
    need(sha(data['python'])==LOCK['exe'],'python_bytes')
    for k in ('numpy','native'):
        need(sha(data[k])==LOCK[k],k+'_bytes')
    versions=re.findall(rb'(?m)^[ \t]*#\s*define[ \t]+PY_VERSION[ \t]+"(3\.10\.[0-9]+)"[ \t]*\r?$',data['header'])
    need(len(versions)==1,'python_install_version')
    v={'python':versions[0].decode('ascii')}
    for name in DIST:
        v[name]=distribution(name,data)
    need(v['numpy']=='2.2.6','numpy_version')
    # Prior static records are continuity checks only, never deployment approval.
    for name,(_,size,digest) in LOCK['external'].items():
        need(len(data[name])==size and sha(data[name])==digest,'outer.'+name)
    def rec(k):
        return dict(path=PATHS[k],real=PATHS[k],sha256=sha(data[k]))
    return dict(kind='INSTALL_CANDIDATE_ONLY',scope=SCOPE,host=host,versions=v,
                python=rec('python'),modules={n:rec(n) for n in (*DIST,*LOCK['external'])},
                installation={n:rec(n) for n in ('header','native','numpy.METADATA','numpy.RECORD',
                                                  'h5py.METADATA','h5py.RECORD')})


def main():
    try:
        need(sys.flags.isolated and sys.flags.no_site and sys.dont_write_bytecode,'isolated')
        evidence=collect(Install())
        sys.stdout.buffer.write(encode(evidence))
        return 0 if evidence['kind']=='INSTALL_CANDIDATE_ONLY' else 4
    except Hold as e:
        sys.stdout.buffer.write(encode(dict(kind='HOLD',reason=str(e))))
    except Exception:
        sys.stdout.buffer.write(encode(dict(kind='HOLD',reason='installation_unverified')))
    return 5


if __name__=='__main__':
    raise SystemExit(main())
P06_BASE_PY

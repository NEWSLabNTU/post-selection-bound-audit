nvidia-smi --help >/dev/null 2>&1 || exit $?
export CUDA_VISIBLE_DEVICES= PYTHONDONTWRITEBYTECODE=1
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1
exec /mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python3.10 -IBS -X utf8 - <<'P06_ID_Q7'
"""Metadata delta only. No package import, discovery, release decision or live grant."""
import base64, csv, hashlib, io, json, os, re, stat, sys
from email.parser import BytesHeaderParser

HOST='newslab-server-241'
PREFIX='/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128'
PY=PREFIX+'/bin/python3.10'
EXE='181f1035a41fb4dcfe6b56fd0fc7bbe3bd80eb361b55a1d54ad44bcb36c508c8'
DIST='h5py-3.16.0.dist-info/'
INFO=PREFIX+'/lib/python3.10/site-packages/'+DIST
PATHS={'python':PY,'RECORD':INFO+'RECORD','WHEEL':INFO+'WHEEL'}
LIMIT={'python':128<<20,'RECORD':4<<20,'WHEEL':64<<10}
EXT=r'h5py/(?:[A-Za-z_]\w*/)*[A-Za-z_]\w*(?:\.cpython-310-x86_64-linux-gnu|\.abi3)?\.so'
FIXED=('h5py/__init__.py',DIST+'METADATA',DIST+'WHEEL')


class Hold(Exception):
    pass


def need(ok, key):
    if not ok:
        raise Hold(key)


def sha(data):
    return hashlib.sha256(data).hexdigest()


class Installed:
    def interpreter(self):
        need(sys.flags.isolated and sys.flags.no_site and sys.dont_write_bytecode, 'isolation')
        need(os.uname().nodename==HOST,'host')
        need(sys.executable==PY and sys.prefix==sys.base_prefix==PREFIX,'prefix')
        need(sys.implementation.name=='cpython' and sys.version_info[:2]==(3,10)
             and sys.version_info.releaselevel=='final','interpreter')
        need(sha(self.read('python'))==EXE,'executable')
        return '.'.join(map(str,sys.version_info[:3]))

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
            need(stat.S_ISREG(pre.st_mode) and 0<pre.st_size<=LIMIT[key],key)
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


def projection(record, wheel):
    rows={}
    for r in csv.reader(io.StringIO(record.decode('utf8'),newline=''),strict=True):
        need(len(r)==3,'record_shape')
        rel,h,size=r
        if rel not in FIXED and not (rel.startswith('h5py/') and rel.endswith('.so')):
            continue
        need(rel in FIXED or re.fullmatch(EXT,rel,re.ASCII),'extension_name')
        need(rel not in rows and len(rows)<259 and len(rel)<=255,'unique')
        need(re.fullmatch('sha256=[A-Za-z0-9_-]{43}',h) and re.fullmatch('[1-9][0-9]{0,11}',size),
             'record_fields')
        code=base64.urlsafe_b64decode(h[7:]+'=')
        need('sha256='+base64.urlsafe_b64encode(code).decode().rstrip('=')==h and any(code),'encoding')
        rows[rel]=[code.hex(),int(size)]
    need(all(k in rows for k in FIXED) and len(rows)>3,'coverage')
    need(rows[DIST+'WHEEL']==[sha(wheel),len(wheel)],'wheel_record')
    headers=BytesHeaderParser().parsebytes(wheel)
    tags=headers.get_all('Tag',[])
    builds=headers.get_all('Build',[])
    need(not headers.defects and headers.get_all('Wheel-Version',[])==['1.0'] and
         headers.get_all('Root-Is-Purelib',[])==['false'],'wheel_type')
    need(0<len(tags)<=16 and len(tags)==len(set(tags)) and all(
         re.fullmatch(r'cp310-(?:cp310|abi3)-[A-Za-z0-9_.]{1,128}',t) for t in tags),'tag')
    need(not builds or (len(builds)==1 and re.fullmatch(r'[0-9][A-Za-z0-9_.]{0,63}',builds[0])),'build')
    return dict(directory=DIST,record_sha256=sha(record),tags=sorted(tags),
                build=builds[0] if builds else None,declared=rows)


def collect(reader):
    ver=reader.interpreter()
    dist=projection(reader.read('RECORD'),reader.read('WHEEL'))
    return dict(kind='P06_ID_Q7_OBSERVATION',host=HOST,python=PY,exe_sha256=EXE,
                reported=ver,h5py=dist,release=False,loaded=False,authorization=False)


def main():
    try:
        row=collect(Installed())
    except Hold as e:
        row=dict(kind='HOLD',reason=str(e))
    except Exception:
        row=dict(kind='HOLD',reason='identity_unavailable')
    sys.stdout.buffer.write((json.dumps(row,sort_keys=True,separators=(',',':'))+'\n').encode('ascii'))
    return 0 if row['kind']=='P06_ID_Q7_OBSERVATION' else 5


if __name__=='__main__':
    raise SystemExit(main())
P06_ID_Q7

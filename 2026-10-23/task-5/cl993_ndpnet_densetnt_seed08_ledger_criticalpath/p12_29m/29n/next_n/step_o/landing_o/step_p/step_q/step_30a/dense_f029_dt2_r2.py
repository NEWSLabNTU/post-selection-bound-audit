"""DenseTNT F0-29 application binding for the supplied DT2/t5 overlay.
Replaces dense_f029_dt2.py for the channel-aware worker interface. The
application manifest deliberately excludes the old single-core launcher.
Only source assembly. No launch, workers, records of subjects or site access.
"""
from pathlib import Path
import sys
from hashlib import sha256
from pathlib import PurePosixPath
import json

BASE = '083737f5c53df34dc06403efc97be9167caea2da98228ea11c593e26f9508162'
DT2 = '195a81b14dd35c30ebfa2f89c315dc493b375718ae857b3191b1a84b8aacca44'
ROLES = dict(link='link_n.py', measure='measured_next.py', job='job29r2.py',
             consumer='f029.py', reader='dense_m.py')
LOCAL = ('basis.json', 'meter_r3.py', 'batch_n.py', 'launch_dense.py')


def sha(data):
    if type(data) is not bytes:
        raise TypeError('software bytes')
    return sha256(data).hexdigest()


def entries(buf, pin):
    if sha(buf) != pin:
        raise ValueError('manifest')
    lines = buf.decode('ascii').splitlines()
    if pin == DT2 and lines.pop(0) != 'path\tbytes\tsha256':
        raise ValueError('header')
    result = {}
    for line in lines:
        path, n, h = line.split('\t')
        if path in result:
            raise ValueError('duplicate')
        result[path] = (int(n), h)
    return result


def replace_hash(data, before, after):
    a, b = sha(before).encode('ascii'), sha(after).encode('ascii')
    if a == b or data.count(a) != 1:
        raise ValueError('pin occurrence')
    return data.replace(a, b, 1)


def route(source):
    # Only an already authorized owner may supply channels and worker identities.
    # No start, join, lazy creation, or in-process fallback at this layer.
    edits = [
        (b'def worker(keeper,mt):',
         b'def worker(keeper,mt,*,channels,worker_pids):'),
        (b"    need(keeper.attach_observer() is True,'access-control')\n    def owner(run):",
         b"""    from multiprocessing.connection import Connection
    profile=ctx.job.link.paired_h
    need(type(channels) is tuple and len(channels)==profile.TEAM_SIZE==6 and
         all(type(ch) is Connection and not ch.closed and ch.readable and ch.writable
             for ch in channels) and len({ch.fileno() for ch in channels})==6,'channels')
    need(type(worker_pids) is tuple and len(worker_pids)==6 and
         all(type(i) is int and i>0 and i not in (os.getpid(),os.getppid()) for i in worker_pids)
         and len(set(worker_pids))==6,'team')
    need(keeper.attach_observer() is True,'access-control')
    def owner(run):
        profile.require_team()
        peers=profile._parts._current.get()
        need(tuple(peers)==channels and tuple(peers.values())==worker_pids,'peer-order')"""),
        (b'    return link.worker(ctx,owner,teacher)',
         b'    return link.worker(ctx,owner,teacher,channels=channels)'),
    ]
    for a,b in edits:
        if source.count(a)!=1:
            raise ValueError('batch binding')
        source=source.replace(a,b,1)
    return source


def file(p, expected):
    if p.resolve()!=p or not p.is_file():
        raise ValueError('software origin')
    data=p.read_bytes()
    if (len(data),sha(data))!=expected:
        raise ValueError('software identity '+p.name)
    return data


def bind(old, new, originals):
    # Use complete logical names. The two R9 directories have identical basenames.
    if (len(old),len(new),len(new.keys() & old.keys()))!=(56,18,13):
        raise ValueError('scope')
    names={}
    for key in (*LOCAL,*ROLES.values()):
        (names[key],)=[p for p in old if PurePosixPath(p).name==key]
    if any(names[k] in new for k in LOCAL):
        raise ValueError('owner scope')
    b=originals['basis.json']
    expected=json.loads(b)
    for role,key in ROLES.items():
        p=names[key]
        if expected[role]!=[p,old[p][1]]:
            raise ValueError('original '+role)
        h=old[p][1].encode()
        if b.count(h)!=1 or new[p][1]==old[p][1]:
            raise ValueError('basis slot')
        b=b.replace(h,new[p][1].encode(),1)
        expected[role]=[p,new[p][1]]
    if json.loads(b)!=expected:
        raise ValueError('role mapping')
    m=replace_hash(originals['meter_r3.py'],originals['basis.json'],b)
    a=route(replace_hash(originals['batch_n.py'],originals['meter_r3.py'],m))
    delta=dict(zip(LOCAL[:3],(b,m,a),strict=True))
    table={**old,**new}
    del table[names['launch_dense.py']]
    for name,data in delta.items():
        table[names[name]]=(len(data),sha(data))
    delta['F029_APP.tsv']=('path\tbytes\tsha256\n'+''.join(
        f'{p}\t{n}\t{h}\n' for p,(n,h) in sorted(table.items()))).encode('ascii')
    return delta


def assemble():
    here=Path(__file__).resolve()
    if sha(here.read_bytes())!=sys.argv[1]:
        raise ValueError('assembler')
    d=here.parent
    root=d.parents[8]
    base=d/'work'/'variant'
    fast=root/'cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/fast30p/train30p/w6/DT2'
    old=entries((base/'SOFTWARE.tsv').read_bytes(),BASE)
    new=entries((fast/'F029.tsv').read_bytes(),DT2)
    for p,entry in new.items():
        file(fast/'t5'/p,entry)
    originals={}
    for name in LOCAL[:3]:
        (p,)=[v for v in old if PurePosixPath(v).name==name]
        originals[name]=file(root/p if name=='basis.json' else base/name,old[p])
    delta=bind(old,new,originals)
    out=d/'dt2_application'
    out.mkdir()
    for name,data in delta.items():
        p=out/name
        with p.open('xb') as f:
            if f.write(data)!=len(data):
                raise IOError('write')
        actual=sha(p.read_bytes())
        print(name,'observed',actual,'expected',sha(data),flush=True)
        if actual!=sha(data):
            raise IOError('readback')


if __name__=='__main__':
    assemble()

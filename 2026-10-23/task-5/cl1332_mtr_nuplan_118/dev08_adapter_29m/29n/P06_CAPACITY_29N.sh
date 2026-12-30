nvidia-smi --help >/dev/null 2>&1 || exit $?
export CUDA_VISIBLE_DEVICES= PYTHONDONTWRITEBYTECODE=1
exec /mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python3.10 -IBS -X utf8 - <<'CAPACITY_29N'
"""P06/29F. Review-only Linux source callback, no execution or transport entry."""
import hashlib
import math
import os
import posixpath
import re
import sys
import time

PARENTS = {'home':'/home/thsxw/cl829_mtr_scoring/dev0607_26',
           'evo':'/mnt/evo/thsxw/cl829_mtr_scoring/dev0607_26'}
CONTROL = '/home/thsxw/cl829_mtr_scoring/site_20261225/dev0607_control/01_s06_f3'


class Missing(Exception):
    """Administrative reason only. Never forward a system error or partial sample."""


def require(test, why):
    if not test:
        raise Missing(why)


class Linux:
    def __init__(self):
        require(sys.platform == 'linux', 'linux_only')

    @staticmethod
    def directory(path, parent):
        # Root-relative component walk; no symlink traversal or directory listing.
        flags = os.O_PATH | os.O_DIRECTORY | os.O_NOFOLLOW | os.O_CLOEXEC
        fd = os.open('/', flags)
        try:
            for part in path.split('/')[1:]:
                newfd = os.open(part, flags, dir_fd=fd)
                os.close(fd)
                fd = newfd
            st = os.fstat(fd)
            if not parent:
                return st.st_dev
            require(os.access('.',os.W_OK|os.X_OK,dir_fd=fd,effective_ids=True),'parent_permission')
            sv = os.fstatvfs(fd)
            require(not sv.f_flag & os.ST_RDONLY,'readonly')
            return (st.st_dev, st.st_ino, '%d:%d' % (os.major(st.st_dev),os.minor(st.st_dev)),
                    sv.f_bavail,sv.f_frsize)
        finally:
            os.close(fd)

    @staticmethod
    def resolve(path):
        return os.path.realpath(path,strict=True)

    @staticmethod
    def text(path):
        # Only the exact sysfs attributes selected below for the mounted device.
        with open(path,'r',encoding='ascii') as f:
            return f.read(4096).strip()

    now = staticmethod(time.time_ns)
    pause = staticmethod(time.sleep)


def _identity(io, number):
    # Reject virtual, stacked, remote and ambiguous devices; never enumerate slaves.
    require(re.fullmatch(r'[1-9]\d*:\d+',number),'device_number')
    leaf = io.resolve('/sys/dev/block/'+number)
    require(leaf.startswith('/sys/devices/') and '/virtual/' not in leaf,'unsupported_stack')
    require(io.text(leaf+'/dev') == number,'device_number')
    try:
        partition = io.text(leaf+'/partition')
    except FileNotFoundError:
        disk = leaf
    else:
        require(partition.isdecimal() and int(partition)>0,'partition')
        disk = posixpath.dirname(leaf)
    whole = io.text(disk+'/dev')
    require(re.fullmatch(r'[1-9]\d*:\d+',whole) and
            io.resolve('/sys/dev/block/'+whole) == disk,'parent_device')
    controller = io.resolve(disk+'/device')
    require(controller.startswith('/sys/devices/') and '/virtual/' not in controller,'controller')
    bus = io.resolve(disk+'/device/subsystem')
    # Only direct ATA exposed via SCSI, or a direct PCIe NVMe namespace.
    if bus == '/sys/bus/scsi' and re.search(r'/ata\d+/',controller):
        require(io.text(disk+'/device/type') == '0','not_direct')
        uid = io.text(disk+'/device/wwid')
    elif bus == '/sys/class/nvme':
        require(io.text(disk+'/device/transport') == 'pcie','not_direct')
        uid = io.text(disk+'/wwid')
    else:
        raise Missing('unproven_transport')
    kind, _, value = uid.lower().partition('.')
    value = value.replace('-','') if kind == 'uuid' else value
    require(kind in ('naa','eui','uuid') and len(value) in ((32,) if kind=='uuid' else (16,32))
            and re.fullmatch('[0-9a-f]+',value) and int(value,16)>0,'physical_id')
    # Keep the hardware identifier and controller path inside the measurement.
    token = hashlib.sha256(value.encode('ascii')).hexdigest()
    return leaf,disk,controller,whole,token


# 29N. Mount metadata and this uid only. Never issue writes or report mount names.
import ctypes
import json
import pwd
import stat

def local_mounts(records):
    result = {}
    for line in records:
        a, b = line.rstrip().split(" - ", 1)
        f, g = a.split(), b.split()
        if not re.fullmatch(r"[1-9]\d*:\d+", f[2]):
            continue
        if g[0] not in ("ext2","ext3","ext4","xfs") or f[3] != "/":
            continue
        if "rw" not in f[5].split(",") or "rw" not in g[2].split(","):
            continue
        if not re.fullmatch(r"/dev/[A-Za-z0-9_.+-]+", g[1]):
            continue
        point = f[4]
        if "\\" in point or not point.startswith("/"):
            continue
        opts = set(g[2].split(",") + f[5].split(","))
        flags = sorted(opts.intersection({"usrquota","uquota","quota","usrjquota","grpquota",
                     "gquota","prjquota","pquota","noquota","uqnoenforce","gqnoenforce","pqnoenforce"}))
        result.setdefault(f[2],[]).append((point,g[1],flags))
    return result

def candidates(point):
    # No private trees. Check the filesystem root and only our own account anchor.
    if point == "/":
        return [point]
    if re.fullmatch(r"/(?:mnt|media|srv|data)/[A-Za-z0-9_+-]+|/(?:home|mnt|data|disk|storage|scratch|local|work|ssd|hdd|nvme|evo)\d*", point):
        return [point+"/thsxw",point]
    if point.endswith("/thsxw") and point in candidates(point[:-6]):
        return [point]
    return []

def quota_bound(q):
    # Linux generic user quota, dqb_b*limit in 1024-byte units, dqb_curspace in bytes.
    if q is None or q[8] & 15 != 15:
        return dict(status="UNVERIFIED",byte_ceiling=None,inode_ceiling=None)
    def headroom(hard,soft,used,scale):
        return min((max(0,v*scale-used) for v in (hard,soft) if v),default=None)
    return dict(status="UID_QUERY",byte_ceiling=headroom(*q[:3],1024),
                inode_ceiling=headroom(*q[3:6],1))

class Limits(ctypes.Structure):
    _fields_ = [("fields",ctypes.c_uint64*8),("valid",ctypes.c_uint32)]

def uid_quota(dev,source):
    try:
        s = os.stat(source,follow_symlinks=False)
        if not stat.S_ISBLK(s.st_mode) or s.st_rdev != dev:
            return quota_bound(None)
        q = Limits()
        get = ctypes.CDLL(None).quotactl
        get.argtypes = (ctypes.c_int,ctypes.c_char_p,ctypes.c_int,ctypes.POINTER(Limits))
        get.restype = ctypes.c_int
        if get(0x80000700,os.fsencode(source),os.geteuid(),ctypes.byref(q)) == 0:
            return quota_bound(list(q.fields)+[q.valid])
    except (OSError,AttributeError,OverflowError,ctypes.ArgumentError):
        pass
    return quota_bound(None)

def same(x,y):
    return any(u == v for u,v in zip(x,y))

def sample(path,table,expect=None):
    flags = os.O_PATH | os.O_DIRECTORY | os.O_NOFOLLOW | os.O_CLOEXEC
    fd = os.open("/",flags)
    try:
        for part in path.strip("/").split("/") if path != "/" else ():
            child = os.open(part,flags,dir_fd=fd)
            os.close(fd)
            fd = child
        st = os.fstat(fd)
        dev = st.st_dev
        number = "%d:%d"%(os.major(dev),os.minor(dev))
        require(expect is None or expect == number,"wrong_mount")
        require(os.access(".",os.W_OK|os.X_OK,dir_fd=fd,effective_ids=True),"access")
        v = os.fstatvfs(fd)
        require(not v.f_flag & os.ST_RDONLY and v.f_bavail >= 0 and v.f_frsize > 0,"statvfs")
        require(0 < v.f_files and 0 <= v.f_favail <= v.f_files,"inode")
        leaf,disk,controller,whole,token = _identity(Linux,number)
        attrs = [m for m in table.get(number,()) if path == m[0] or path.startswith(m[0].rstrip("/")+"/")]
        require(attrs,"mount")
        point,source,options = max(attrs,key=lambda x:len(x[0]))
        q = uid_quota(dev,source)
        fields = Linux.text(leaf+"/stat").split()
        require(len(fields)>=11 and all(x.isdecimal() for x in fields[:11]),"sectors")
        return dict(dev=dev,ident=(dev,st.st_ino,number,point,source,options,leaf,disk,controller,whole,token),
                    physical=(disk,controller,whole,token),quota=q,options=options,
                    available=v.f_bavail*v.f_frsize,inodes=v.f_favail,sectors=int(fields[6]))
    finally:
        os.close(fd)

def round29(table,probe,ctrl):
    fixed = {k:probe(path,table) for k,path in PARENTS.items()}
    require(ctrl == fixed["home"]["dev"],"control")
    require(not same(fixed["home"]["physical"],fixed["evo"]["physical"])
            and fixed["home"]["dev"] != fixed["evo"]["dev"],"shared")
    seen = [s["physical"] for s in fixed.values()]
    extra,unresolved = {},0
    for dev,rows in sorted(table.items()):
        if dev in (fixed["home"]["ident"][2],fixed["evo"]["ident"][2]):
            continue
        found = None
        for point,_,_ in sorted(rows):
            for path in candidates(point):
                try:
                    found = probe(path,table,dev)
                except (Missing,OSError):
                    continue
                break
            if found is not None:
                break
        if found is None:
            unresolved += 1
        elif not any(same(found["physical"],x) for x in seen):
            seen.append(found["physical"])
            extra[dev] = found
    return fixed,extra,unresolved

def public(a,b,ns):
    require(a["ident"] == b["ident"] and a["physical"] == b["physical"],"changed")
    delta = b["sectors"]-a["sectors"]
    require(ns>0 and delta>=0,"counter")
    numerator = delta*512*3600*10**9
    def bound(key,cap):
        return min([a[key],b[key]]+[r["quota"][cap] for r in (a,b) if r["quota"][cap] is not None])
    return dict(available_bytes=[a["available"],b["available"]],available_inodes=[a["inodes"],b["inodes"]],
                wx=True,quota_options=b["options"],uid_quota=[a["quota"],b["quota"]],
                upper_bytes=bound("available","byte_ceiling"),upper_inodes=bound("inodes","inode_ceiling"),
                written_sectors=delta,bytes_per_hour_ceil=(numerator+ns-1)//ns,
                rate_ok=numerator<=10**10*ns)

def project(x,y,start,end,ns):
    a,e,i = x
    b,f,j = y
    require(0<start<end and ns>0 and set(e)==set(f) and i==j,"unstable")
    fixed = {k:public(a[k],b[k],ns) for k in PARENTS}
    extra = [public(e[k],f[k],ns) for k in sorted(e)]
    return dict(kind="P06_CAPACITY_29N_ONLY",wall_ns=[start,end],interval_ns=ns,
                distinct=True,**fixed,extra=extra,unresolved=i,
                positive_extra=sum(v["upper_bytes"]>0 and v["upper_inodes"]>0 for v in extra),
                commitment_clearance=False,quota_clearance=False,authorization=False)

def collect():
    require(sys.platform=="linux" and os.uname().nodename=="newslab-server-241","host")
    require(os.geteuid()==os.getuid()!=0 and pwd.getpwuid(os.geteuid()).pw_name=="thsxw","user")
    def once():
        with open("/proc/self/mountinfo","r",encoding="ascii",errors="surrogateescape") as f:
            table = local_mounts(f)
        return round29(table,sample,Linux.directory(CONTROL,False))
    t0 = time.time_ns()
    begin = time.monotonic_ns()
    first = once()
    time.sleep(1)
    t1 = time.time_ns()
    ns = time.monotonic_ns()-begin
    return project(first,once(),t0,t1,ns)

if __name__ == "__main__":
    try:
        result = collect()
    except Exception:
        print('{"kind":"HOLD","reason":"unverified_capacity"}')
        raise SystemExit(5)
    print(json.dumps(result,sort_keys=True,separators=(",",":")))
CAPACITY_29N

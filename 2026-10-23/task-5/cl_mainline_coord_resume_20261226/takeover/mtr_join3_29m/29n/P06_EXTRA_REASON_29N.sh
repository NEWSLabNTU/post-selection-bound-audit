nvidia-smi --help >/dev/null 2>&1 || exit $?
export CUDA_VISIBLE_DEVICES= PYTHONDONTWRITEBYTECODE=1
exec /mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python3.10 -IBS -X utf8 - <<'CAPACITY_29N'
"""Reason counts only. No directory listing, stored state, write or device probe."""
import json
import os
import pwd
import re
import sys
import errno
from collections import Counter

PARENTS = {'home':'/home/thsxw/cl829_mtr_scoring/dev0607_26',
           'evo':'/mnt/evo/thsxw/cl829_mtr_scoring/dev0607_26'}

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


def fixed_for(path, mount_rows):
    # Do not open existing parents or measure their volumes.
    relevant=[(len(m),n) for m,n in mount_rows if path==m or path.startswith(m.rstrip("/")+"/")]
    if not relevant:
        raise ValueError
    size=max(k for k,_ in relevant)
    hits=[n for k,n in relevant if k==size]
    if len(hits)!=1:
        raise ValueError
    return hits[0]


def probe(path, number, excluded):
    flags=os.O_PATH | os.O_DIRECTORY | os.O_NOFOLLOW | os.O_CLOEXEC
    fd=os.open("/",flags)
    try:
        for component in path.strip("/").split("/") if path!="/" else ():
            if component in ("", ".", ".."):
                return "anchor_uncertain"
            child=os.open(component,flags,dir_fd=fd)
            os.close(fd)
            fd=child
        dev=os.fstat(fd).st_dev
        actual="%d:%d"%(os.major(dev),os.minor(dev))
        if actual!=number or actual in excluded:
            return "anchor_uncertain"
        if not os.access(".",os.X_OK,dir_fd=fd,effective_ids=True):
            return "permission_unknown"
        if not os.access(".",os.W_OK,dir_fd=fd,effective_ids=True):
            return "no_write_access"
        v=os.fstatvfs(fd)
        if (v.f_flag & os.ST_RDONLY or v.f_bavail<0 or v.f_frsize<=0
                or not 0<v.f_files or not 0<=v.f_favail<=v.f_files):
            return "vfs_unknown"
        if v.f_bavail==0 or v.f_favail==0:
            return "no_remaining_capacity"
        return "access_and_space_only"
    finally:
        os.close(fd)


def report(groups):
    if sum(groups.values())!=2:
        raise ValueError
    return dict(kind="P06_EXTRA_REASON_29N", reasons=dict(groups),
                historical_match=False, independent_volume=False,
                quota_clearance=False, commitment_clearance=False, authorization=False)


def diagnose(lines, read):
    table=local_mounts(lines)
    mounts=[(l.split()[4],l.split()[2]) for l in lines]
    fixed={fixed_for(p,mounts) for p in PARENTS.values()}
    if len(fixed)!=2 or not fixed<=set(table):
        raise ValueError
    extras=set(table)-fixed
    if len(extras)!=2:
        raise ValueError
    grouped=Counter()
    # One coarse classification per logical candidate, never emit individual figures.
    for number in sorted(extras):
        reasons=set()
        for point,_,_ in sorted(table[number]):
            for path in candidates(point):
                if fixed_for(path,mounts)!=number:
                    reasons.add("anchor_uncertain")
                    continue
                try:
                    why=read(path,number,fixed)
                except OSError as exc:
                    why=("permission_unknown" if exc.errno in (errno.EACCES,errno.EPERM)
                         else "missing_or_unsafe" if exc.errno in (errno.ENOENT,errno.ENOTDIR,errno.ELOOP)
                         else "io_unknown")
                reasons.add(why)
                if why in ("access_and_space_only","no_remaining_capacity"):
                    break
            if reasons.intersection(("access_and_space_only","no_remaining_capacity")):
                break
        priority=("access_and_space_only","no_remaining_capacity","vfs_unknown","io_unknown",
                  "permission_unknown","anchor_uncertain","no_write_access","missing_or_unsafe")
        reason=next((r for r in priority if r in reasons),None)
        if reason is None:
            if reasons:
                raise ValueError
            reason="no_approved_anchor"
        grouped[reason]+=1
    return report(grouped)


def collect():
    if sys.platform!="linux" or os.uname().nodename!="newslab-server-241":
        raise ValueError
    if not (os.geteuid()==os.getuid()!=0 and pwd.getpwuid(os.geteuid()).pw_name=="thsxw"):
        raise ValueError
    with open("/proc/self/mountinfo", "r", encoding="ascii", errors="surrogateescape") as fp:
        rows=fp.readlines()
    return diagnose(rows,probe)


if __name__=="__main__":
    try:
        result=collect()
    except Exception:
        print('{"kind":"HOLD","reason":"unverified_scope_or_sample"}')
        raise SystemExit(5)
    print(json.dumps(result,sort_keys=True,separators=(",",":")))
CAPACITY_29N

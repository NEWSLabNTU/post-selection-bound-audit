"""HP07-a04 on 241 only. Use in the original scheduler before order commitment.
No import-time observation, workload, registration, credential or issuance.
The caller authenticates the supplied administrative facts and retains the
returned canonical evidence with the existing resource record.
"""
import ctypes
import errno
import hashlib
import json
import os
from pathlib import Path
import resource
import socket
import stat
import subprocess
import time

RUN = 'HP07-a04'
ROOT = Path('/home/thsxw/cl131/cl1005_multiobj/heldout')
UID = 1000090
HOST = 'newslab-server-241'
FLOOR = 2**31
DISPATCH = '04c3c07a98faf65ed54323183f77b3aeed9a528babd7ce99a7372b5d06c012f8'
C22 = 'a4acc93ed2a7cf4b05a96043606149efa10029a120fea70f00f993c1988ff5c8'
TYPES = ('user','group','project')


def need(ok, why):
    if not ok:
        raise ValueError('HP07 disk HOLD: '+why)


def integer(n):
    need(type(n) is int and n>=0,'nonnegative finite integer required')
    return n


def pin(h):
    need(type(h) is str and len(h)==64 and
         all(c in '0123456789abcdef' for c in h) and int(h,16)>0,'basis')
    return h


def amounts(rows):
    need(type(rows) is dict and all(type(k) is str and k.strip() for k in rows),'named amounts')
    return {k:integer(v) for k,v in rows.items()}


def _mount():
    out = subprocess.check_output(
        ['/usr/bin/findmnt','-n','-T',str(ROOT),'-o','TARGET,SOURCE,FSTYPE,OPTIONS'],
        env={'PATH':'/usr/bin:/bin','LC_ALL':'C'},stdin=subprocess.DEVNULL,timeout=8)
    mount,device,kind,opts = out.decode('ascii').strip().split()
    need((mount,device,kind)==('/home','/dev/sdb1','ext4'),'C22 filesystem changed')
    options = opts.split(',')
    need('rw' in options and 'ro' not in options,'mount access')
    return dict(mount=mount,device=device,fs=kind,options=opts)


def _query(device):
    # Same read-only Q_GETFMT for each quota class as C22 and #9738.
    q = ctypes.CDLL(None,use_errno=True).quotactl
    q.argtypes = (ctypes.c_int,ctypes.c_char_p,ctypes.c_int,ctypes.c_void_p)
    q.restype = ctypes.c_int
    answers = {}
    for i,who in enumerate(TYPES):
        buf = ctypes.c_int()
        ctypes.set_errno(0)
        rc = q(ctypes.c_int((0x800004<<8)|i),device.encode('ascii'),0,ctypes.byref(buf))
        err = ctypes.get_errno()
        need(rc==-1 and err==errno.ESRCH,'reassess '+who+' quota')
        answers[who] = dict(rc=rc,errno=err)
    return answers


def _measure(boot):
    begin = time.time_ns()
    need(socket.gethostname()==HOST and os.geteuid()==os.getuid()==UID and
         os.getgid()==os.getegid(),'observer identity')
    need(Path('/proc/sys/kernel/random/boot_id').read_text().strip()==boot,'boot mismatch')
    need(ROOT.resolve(strict=True)==ROOT,'output alias')
    fd = os.open(ROOT,os.O_RDONLY|os.O_CLOEXEC|os.O_DIRECTORY|os.O_NOFOLLOW)
    try:
        a = os.fstat(fd)
        need(stat.S_ISDIR(a.st_mode) and stat.S_IMODE(a.st_mode)==0o700 and
             a.st_uid==UID and os.access(ROOT,os.W_OK|os.X_OK),'private writable directory')
        mount = _mount()
        dev = a.st_dev
        need(dev==os.stat('/home').st_dev==os.stat(mount['device']).st_rdev,'device mismatch')
        try:
            pair = os.stat('pair1303_a04',dir_fd=fd,follow_symlinks=False)
        except FileNotFoundError:
            pair_inode = None
        else:
            need(stat.S_ISDIR(pair.st_mode) and pair.st_uid==UID and
                 stat.S_IMODE(pair.st_mode)==0o700 and pair.st_dev==dev,'pair directory identity')
            pair_inode = pair.st_ino
        formats = _query(mount['device'])
        v = os.fstatvfs(fd)
        need(v.f_frsize>0 and v.f_favail>0 and not v.f_flag & os.ST_RDONLY,'inode or access')
        need(os.path.samestat(a,ROOT.lstat()) and ROOT.resolve(strict=True)==ROOT and
             os.fstat(fd).st_ctime_ns==a.st_ctime_ns,'output changed')
        soft = resource.getrlimit(resource.RLIMIT_FSIZE)[0]
        return dict(start_ns=begin,observed_ns=time.time_ns(),host=HOST,uid=UID,boot=boot,
                    root=str(ROOT),inode=a.st_ino,dev=dev,pair_inode=pair_inode,
                    mode=stat.S_IMODE(a.st_mode),mount=mount,formats=formats,
                    fragment=v.f_frsize,bavail=v.f_bavail,inodes=v.f_favail,
                    fsize_cap=None if soft==resource.RLIM_INFINITY else integer(soft))
    finally:
        os.close(fd)


def finite(ordinary_bytes,unreflected,site_net_caps,slot_bytes):
    """Pure byte calculation. Named incremental commitments exclude the slot.
    Each applicable site cap is already NET of all charges, including slot.
    An explicit empty cap mapping means verified no tighter site cap.
    Unknown or unchecked inputs must not be passed as empty mappings.
    """
    physical = integer(ordinary_bytes)-sum(amounts(unreflected).values())-integer(slot_bytes)
    caps = amounts(site_net_caps)
    effective = min([physical,*caps.values()])
    need(effective>=FLOOR,'less than 2 GiB net')
    return dict(available=physical,effective_quota=effective)


def bind(site,schedule,*,unreflected,site_net_caps,commitments_sha256):
    """Call once at live administrative preparation, BEFORE coordinator24.project.
    commitments_sha256 identifies the original scheduler's authenticated review
    of both named mappings for this filesystem and interval, including any
    tighter site limits. No default if either review is missing. Unreflected
    includes pending occupancy through the run, e.g. other writers, placement
    and metadata slack, but not this one allocation block or already charged bytes.
    Give both returned copies unchanged to the original authority. Preserve
    evidence bytes. The original issuer authenticates the joint projection.
    """
    need(site['run']==schedule['run']==schedule['assigned']==RUN,'scope')
    need(site.get('target','241')=='241' and site['host']==schedule['host']==HOST and
         site['uid']==schedule['uid']==UID and site['boot']==schedule['boot'],'site')
    for row in (site,schedule):
        need(not set(row).intersection({'release_pin','sha256','pc_prelog','admission_sha256'}),
             'already bound')
    prior = site.get('quota_basis')
    need(prior==schedule.get('quota_basis'),'different prior bases')
    if prior is not None:
        pin(prior)
    need(not set(site['limits']).difference({'disk','ram','gpu','process'}),'limit axes')
    need('disk' not in site['limits'] or site['limits']['disk']=={},'use unbound disk inputs')
    pending, caps = amounts(unreflected),amounts(site_net_caps)
    source = pin(commitments_sha256)
    m = _measure(site['boot'])
    begin = integer(schedule['start_ns'])
    end = integer(schedule['end_ns'])
    need(0<begin<end and integer(site['valid_from_ns'])<=m['start_ns']<=m['observed_ns']<
         end<=integer(site['valid_until_ns']),'validity')
    # slot24 commits a single small fixed-schema administrative order before
    # statvfs is checked again. Keep one filesystem fragment for that write.
    slot = m['fragment']
    gross = integer(m['bavail'])*slot
    disk = finite(gross,pending,caps,slot)
    if m['fsize_cap'] is not None:
        # Conservative single-file ceiling, never additional free space.
        disk['effective_quota'] = min(disk['effective_quota'],m['fsize_cap'])
        need(disk['effective_quota']>=FLOOR,'file size ceiling')
    record = dict(dispatch=DISPATCH,c22=C22,run=RUN,measurement=m,physical=gross,
                  start_ns=begin,end_ns=end,
                  unreflected=pending,slot_bytes=slot,site_net_caps=caps,
                  commitments_sha256=source,prior=prior,disk=disk)
    raw = json.dumps(record,sort_keys=True,separators=(',',':'),allow_nan=False).encode('ascii')
    basis = hashlib.sha256(raw).hexdigest()
    return (dict(site,limits=dict(site['limits'],disk=disk),quota_basis=basis),
            dict(schedule,quota_basis=basis),raw)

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


def _one(io, path, name):
    try:
        dev,ino,number,avail,size = io.directory(path, True)
    except (FileNotFoundError, NotADirectoryError):
        raise Missing(name+'_parent_missing') from None
    require(dev>0 and size>0 and avail>=0,'capacity')
    leaf,disk,controller,whole,token = _identity(io,number)
    # Linux block stat, field 7. Use the mounted device, never a sibling or a sum.
    fields = io.text(leaf+'/stat').split()
    require(len(fields)>=11 and all(x.isdecimal() for x in fields[:11]),'write_sectors')
    v = dict(resolved=path,directory=True,writable=True,searchable=True,st_dev=dev,
             underlying=[token],f_bavail=avail,f_frsize=size,write_sectors=int(fields[6]))
    return v,(disk,controller,whole,token),(dev,ino,number,leaf,disk,controller,whole,token)


def _round(io):
    tick = io.now()
    require(type(tick) is int and tick>0,'clock')
    vals, physical, keys = {}, {}, {}
    for k,path in PARENTS.items():
        try:
            vals[k],physical[k],keys[k] = _one(io,path,k)
        except (FileNotFoundError, NotADirectoryError):
            raise Missing(k+'_device_missing') from None
    require(all(a!=b for a,b in zip(physical['home'],physical['evo'])) and
            vals['home']['st_dev']!=vals['evo']['st_dev'],'shared_device')
    try:
        ctrl = io.directory(CONTROL, False)
    except (FileNotFoundError, NotADirectoryError):
        raise Missing('control_missing') from None
    require(ctrl == vals['home']['st_dev'],'control_device')
    return dict(at_ns=tick,parents=vals),keys,ctrl


def disks(parents, control, *, interval_s, io=None):
    """Supply interval from separately reviewed sampling window; PC tests inject fake I/O."""
    require(parents == PARENTS and control == CONTROL,'scope')
    require(type(interval_s) in (int,float) and math.isfinite(interval_s) and interval_s>0,'interval')
    if io is None:
        io = Linux()
    try:
        first, prior, dev = _round(io)
        io.pause(interval_s)
        last, current, last_dev = _round(io)
        require(prior == current and dev == last_dev,'device_change')
        require(first['at_ns'] < last['at_ns'],'clock')
        for k in PARENTS:
            require(first['parents'][k]['write_sectors'] <= last['parents'][k]['write_sectors'],
                    'counter_wrap')
        return dict(control=CONTROL,control_dev=dev,rounds=[first,last])
    except (AttributeError,NotImplementedError,OSError,UnicodeError,OverflowError,ValueError,RuntimeError):
        raise Missing('linux_metadata_unavailable') from None

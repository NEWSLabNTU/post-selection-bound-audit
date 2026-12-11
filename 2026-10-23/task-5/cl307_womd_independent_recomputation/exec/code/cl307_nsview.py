"""CL307 data-view builder for views with more individual file mounts than bwrap 0.6.1 accepts (9,000 arguments).

  python -I -B cl307_nsview.py SPEC.json        (then this process becomes bwrap via execvp)
SPEC: root (an empty directory of this task), files {path: [dev, ino, size, mtime_ns]} (authenticated and pinned by the
supervisor), groups [top directories to expose], bwrap_args (the view's other arguments), argv (python + script + args).

Steps, all in a private namespace of this process only (nothing changes on the host):
  unshare(user | mount) with the caller's own uid/gid mapped to themselves (no other id is mapped);
  make every mount private; mount an empty tmpfs on ROOT;
  for each authenticated file: create an empty placeholder at ROOT + path, bind the file onto it, remount read-only
  (keeping the source mount's locked flags), and check that the placeholder now has the pinned identity;
  exec bwrap with the original view arguments plus one recursive read-only bind per group (ROOT + group -> group).
The capabilities held in the private user namespace are dropped by the exec (non-root effective uid), so bwrap runs as
an ordinary unprivileged sandbox exactly as for the small views.
"""
import ctypes
import ctypes.util
import json
import os
import sys

CLONE_NEWUSER, CLONE_NEWNS = 0x10000000, 0x00020000
MS_RDONLY, MS_NOSUID, MS_NODEV, MS_NOEXEC, MS_REMOUNT = 1, 2, 4, 8, 32
MS_NOATIME, MS_NODIRATIME, MS_BIND, MS_REC, MS_PRIVATE, MS_RELATIME = 1024, 2048, 4096, 16384, 1 << 18, 1 << 21
ST_FLAGS = ((2, MS_NOSUID), (4, MS_NODEV), (8, MS_NOEXEC), (1024, MS_NOATIME), (2048, MS_NODIRATIME), (4096, MS_RELATIME))


def main(argv):
    spec = json.load(open(argv[1], encoding='utf-8'))
    libc = ctypes.CDLL(ctypes.util.find_library('c'), use_errno=True)
    libc.mount.argtypes = (ctypes.c_char_p, ctypes.c_char_p, ctypes.c_char_p, ctypes.c_ulong, ctypes.c_void_p)

    def mnt(src, tgt, fs, flags, data=None):
        r = libc.mount(src.encode() if src else None, tgt.encode(), fs.encode() if fs else None, flags,
                       ctypes.c_char_p(data.encode()) if data else None)
        if r != 0:
            e = ctypes.get_errno()
            raise OSError(e, 'mount failed (%s)' % os.strerror(e))
    uid, gid = os.getuid(), os.getgid()
    if libc.unshare(CLONE_NEWUSER | CLONE_NEWNS) != 0:
        raise OSError(ctypes.get_errno(), 'unshare failed')
    with open('/proc/self/setgroups', 'w') as f:
        f.write('deny')
    with open('/proc/self/uid_map', 'w') as f:
        f.write('%d %d 1' % (uid, uid))
    with open('/proc/self/gid_map', 'w') as f:
        f.write('%d %d 1' % (gid, gid))
    mnt(None, '/', None, MS_REC | MS_PRIVATE)
    root = spec['root']
    if os.listdir(root):
        raise SystemExit('view root not empty')
    mnt('tmpfs', root, 'tmpfs', MS_NOSUID | MS_NODEV, 'mode=0755')
    n = 0
    for path, pin in spec['files'].items():
        ph = root + path
        os.makedirs(os.path.dirname(ph), exist_ok=True)
        open(ph, 'x').close()
        mnt(path, ph, None, MS_BIND)
        sv = os.statvfs(path)
        extra = 0
        for st, ms in ST_FLAGS:
            if sv.f_flag & st:
                extra |= ms
        mnt(None, ph, None, MS_BIND | MS_REMOUNT | MS_RDONLY | extra)
        st = os.stat(ph)
        if [st.st_dev, st.st_ino, st.st_size, st.st_mtime_ns] != list(pin):
            raise SystemExit('pinned identity differs after mount')
        n += 1
    args = ['bwrap'] + spec['bwrap_args']
    for g in spec['groups']:
        args += ['--ro-bind', root + g, g]
    os.execvp('bwrap', args + spec['argv'])


if __name__ == '__main__':
    try:
        main(sys.argv)
    except SystemExit as e:
        sys.stderr.write('CL307-NSVIEW-STOP %s\n' % str(e)[:120])
        sys.exit(5)
    except Exception as e:
        sys.stderr.write('CL307-NSVIEW-FAIL %s\n' % type(e).__name__)
        sys.exit(5)

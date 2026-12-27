set -eu
date -Is
/usr/bin/python3 -IB - <<'PY'
import os,ctypes,errno
lib=ctypes.CDLL(None,use_errno=True)
for dev in [b'/dev/nvme0n1p2',b'/dev/sda1']:
 for k,id_ in enumerate([os.getuid(),os.getgid()]):
    buf=ctypes.create_string_buffer(256)
    rc=lib.quotactl((0x800007<<8)|k,dev,id_,buf)
    print(dev,k,rc,errno.errorcode.get(ctypes.get_errno()) if rc else 'enabled')
PY
date -Is

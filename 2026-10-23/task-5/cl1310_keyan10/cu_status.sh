set -eu
date -Is
test "$(hostname)" = newslab-server-241
export CUDA_VISIBLE_DEVICES=GPU-0b2c709a-5d79-56b4-b644-14f02a3cc18f CUDA_DEVICE_ORDER=PCI_BUS_ID
nvidia-smi -i 0 --query-gpu=uuid,driver_version,memory.free --format=csv
nvidia-smi -i 0 --query-compute-apps=pid,used_memory --format=csv
/home/thsxw/cl870_mtr_5090_short/venv/bin/python -IB - <<'PY'
import ctypes as c
lib=c.CDLL("libcuda.so.1")
def check(op,*args):
    rc=getattr(lib,op)(*args)
    print(op,rc)
    if rc: raise SystemExit(3)
n=c.c_int()
check("cuInit",0)
check("cuDeviceGetCount",c.byref(n))
print("count",n.value)
if n.value!=1: raise SystemExit(4)
d=c.c_int()
check("cuDeviceGet",c.byref(d),0)
b=c.create_string_buffer(32)
check("cuDeviceGetPCIBusId",b,len(b),d)
print("bus",b.value.decode())
if b.value.decode()!="0000:02:00.0": raise SystemExit(5)
PY
date -Is

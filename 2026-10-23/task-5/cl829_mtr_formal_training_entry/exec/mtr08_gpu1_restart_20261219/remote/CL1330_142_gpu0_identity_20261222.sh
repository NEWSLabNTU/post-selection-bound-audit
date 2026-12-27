nvidia-smi -i 0 --query-gpu=index,uuid,pci.bus_id,name,mig.mode.current,memory.total,memory.used,memory.free,driver_version --format=csv
set -eu
set -o pipefail
date -Is
test "$(id -un)" = thsxw
test "$(hostname)" = arm-a100
id -un
hostname
V=/home/thsxw/cl464/venv310
P=$V/bin/python
M=MIG-1f985427-c4d5-5325-8248-9d6294931ce8
L=$(nvidia-smi -i 0 -L | awk '/^GPU /{ok=($2=="0:")} ok')
printf '%s\n' "$L"
nvidia-smi -i 0 | awk '/MIG devices:/{show=1} /Processes:/{exit} show'
nvidia-smi -i 0 --query-compute-apps=pid --format=csv,noheader | awk '/^[[:space:]]*[0-9]+/{n++} END{print "GPU0 compute rows",n+0}'
nproc
awk '/Cpus_allowed_list/{print}' /proc/self/status
awk '{print "load1/5/15",$1,$2,$3}' /proc/loadavg
awk '/^(MemTotal|MemAvailable|SwapFree):/{print}' /proc/meminfo
df -B1 --output=source,target,size,avail /home/thsxw /tmp3 /home/thsxw/labdrive_home
sha256sum "$P"
for f in "$V"/lib/python3.10/site-packages/{torch,numpy,nvidia_cuda_runtime_cu12}-*.dist-info/METADATA; do
 if test -f "$f"; then awk '/^(Name|Version):/{print} /^Version:/{exit}' "$f"; fi
done
test -z "${LD_PRELOAD:-}"
test "$(sha256sum "$P" | cut -d' ' -f1)" = 03bb5d246e83c44204ef38044b062fdc46c2835881874e763c44c48b4304c490
test "$(printf '%s\n' "$L"|awk '/MIG /{n++} END{print n+0}')" = 1
case "$L" in *"7g.40gb"*"$M"*) ;; *) echo "GPU0 identity differs"; exit 1;; esac
export CUDA_VISIBLE_DEVICES="$M" CUDA_DEVICE_ORDER=PCI_BUS_ID CUDA_CACHE_DISABLE=1
"$P" -I -B -S - <<'GPU0_ID'
"""Identity only. CUDA driver API, no context, allocations or model imports."""
import ctypes as c
import os, uuid, sys
if os.environ['CUDA_VISIBLE_DEVICES']!='MIG-1f985427-c4d5-5325-8248-9d6294931ce8':
    raise RuntimeError('instance differs')
print('python',sys.version.split()[0],sys.executable,'visible',os.environ['CUDA_VISIBLE_DEVICES'],flush=True)
cu=c.CDLL('libcuda.so.1')
def call(name,*args):
    rc=getattr(cu,name)(*args)
    if rc: raise RuntimeError((name,rc))
call('cuInit',0)
n=c.c_int()
call('cuDeviceGetCount',c.byref(n))
print('CUDA count',n.value,flush=True)
if n.value!=1: raise RuntimeError('visibility')
dev=c.c_int()
call('cuDeviceGet',c.byref(dev),0)
u=c.create_string_buffer(16)
bus=c.create_string_buffer(64)
mem=c.c_size_t()
call('cuDeviceGetUuid_v2',u,dev)
call('cuDeviceGetPCIBusId',bus,64,dev)
call('cuDeviceTotalMem_v2',c.byref(mem),dev)
actual='MIG-'+str(uuid.UUID(bytes=u.raw))
print('CUDA ordinal 0',actual,bus.value.decode(),'bytes',mem.value,flush=True)
if actual!=os.environ['CUDA_VISIBLE_DEVICES']: raise RuntimeError('uuid')
GPU0_ID
date -Is

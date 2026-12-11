set -u
# CL829 WOMD 241: read-only query requested by the user on 12-07. Per GPU: CUDA attribute kernelExecTimeout
# (CU_DEVICE_ATTRIBUTE_KERNEL_EXEC_TIMEOUT = cudaDevAttrKernelExecTimeout = 17), nvidia-smi -q Display Mode /
# Display Active, model and memory. Driver API only (cuInit + cuDeviceGetAttribute, no context, no allocation);
# no writes, no signals, the running a0012 is not touched.
date -Iseconds
echo "== query-gpu model/memory"
nvidia-smi --query-gpu=index,name,uuid,pci.bus_id,memory.total,memory.used,memory.free,driver_version --format=csv
echo "== query-gpu display_mode/display_active"
nvidia-smi --query-gpu=index,display_mode,display_active --format=csv || true
echo "== query-gpu display_attached/display_active"
nvidia-smi --query-gpu=index,display_attached,display_active --format=csv 2>&1 || true
echo "== compute apps"
nvidia-smi --query-compute-apps=gpu_uuid,pid,used_memory --format=csv,noheader
echo "== nvidia-smi -q selected lines"
nvidia-smi -q | grep -E '^GPU [0-9A-F]|Driver Version|CUDA Version|Product Name|Product Architecture|GPU UUID|    Bus Id|Display Mode|Display Attached|Display Active|Persistence Mode|Compute Mode'
echo "== nvidia-smi -q -d MEMORY"
nvidia-smi -q -d MEMORY | grep -E '^GPU [0-9A-F]|FB Memory Usage|Total|Reserved|Used|Free'
echo "== display server processes (read-only listing)"
ps -e -o pid,user,comm | grep -E 'Xorg|Xwayland|gnome-shell|gdm|sddm|lightdm' | grep -v grep || echo none
echo "== CUDA driver API attributes"
CUDA_DEVICE_ORDER=PCI_BUS_ID /usr/bin/python3 -I -S -B - <<'CL829_GPU_ATTR'
import ctypes, json
cu = ctypes.CDLL('libcuda.so.1')
def ck(r, what):
    if r != 0:
        s = ctypes.c_char_p(); cu.cuGetErrorString(r, ctypes.byref(s))
        raise RuntimeError('%s -> %d %s' % (what, r, s.value))
ck(cu.cuInit(0), 'cuInit')
ver = ctypes.c_int(); ck(cu.cuDriverGetVersion(ctypes.byref(ver)), 'cuDriverGetVersion')
n = ctypes.c_int(); ck(cu.cuDeviceGetCount(ctypes.byref(n)), 'cuDeviceGetCount')
ATTR = {'KERNEL_EXEC_TIMEOUT': 17, 'INTEGRATED': 18, 'COMPUTE_MODE': 20}
print('CL829_CUDA_DRIVER', json.dumps({'cuDriverGetVersion': ver.value, 'device_count': n.value, 'CUDA_DEVICE_ORDER': 'PCI_BUS_ID'}))
for i in range(n.value):
    d = ctypes.c_int(); ck(cu.cuDeviceGet(ctypes.byref(d), i), 'cuDeviceGet')
    name = ctypes.create_string_buffer(256); ck(cu.cuDeviceGetName(name, 256, d), 'cuDeviceGetName')
    mem = ctypes.c_size_t(); ck(cu.cuDeviceTotalMem_v2(ctypes.byref(mem), d), 'cuDeviceTotalMem_v2')
    bus = ctypes.create_string_buffer(64); ck(cu.cuDeviceGetPCIBusId(bus, 64, d), 'cuDeviceGetPCIBusId')
    raw = (ctypes.c_ubyte * 16)(); ck(cu.cuDeviceGetUuid(raw, d), 'cuDeviceGetUuid')
    h = bytes(raw).hex()
    uuid = 'GPU-%s-%s-%s-%s-%s' % (h[:8], h[8:12], h[12:16], h[16:20], h[20:])
    attrs = {}
    for key, code in ATTR.items():
        v = ctypes.c_int(); ck(cu.cuDeviceGetAttribute(ctypes.byref(v), code, d), 'cuDeviceGetAttribute %s' % key)
        attrs[key] = v.value
    print('CL829_CUDA_DEVICE', json.dumps({'ordinal': i, 'name': name.value.decode(), 'uuid': uuid, 'pci_bus_id': bus.value.decode(),
                                           'total_mem_bytes': mem.value, 'attributes': attrs}, sort_keys=True))
CL829_GPU_ATTR
echo GPU_ATTR_END

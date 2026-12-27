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
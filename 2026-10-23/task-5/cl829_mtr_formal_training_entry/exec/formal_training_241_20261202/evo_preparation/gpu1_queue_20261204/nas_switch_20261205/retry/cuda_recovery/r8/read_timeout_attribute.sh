set -euo pipefail
/usr/bin/python3 -I -S -B - <<'CL829_TIMEOUT_ATTRIBUTE'
import ctypes,json
from datetime import datetime,timezone
lib=ctypes.CDLL('libcuda.so.1')
lib.cuInit.argtypes=[ctypes.c_uint];lib.cuInit.restype=ctypes.c_int
lib.cuDeviceGetByPCIBusId.argtypes=[ctypes.POINTER(ctypes.c_int),ctypes.c_char_p];lib.cuDeviceGetByPCIBusId.restype=ctypes.c_int
lib.cuDeviceGetAttribute.argtypes=[ctypes.POINTER(ctypes.c_int),ctypes.c_int,ctypes.c_int];lib.cuDeviceGetAttribute.restype=ctypes.c_int
lib.cuDeviceGetName.argtypes=[ctypes.c_void_p,ctypes.c_int,ctypes.c_int];lib.cuDeviceGetName.restype=ctypes.c_int
result={'observed_utc':datetime.now(timezone.utc).isoformat(),'pci_bus_id':'0000:04:00.0','operation':'Read-only driver/device attributes; no context creation, allocation or kernel launch calls'}
result['cuInit_rc']=lib.cuInit(0)
if result['cuInit_rc']==0:
    device=ctypes.c_int();result['device_lookup_rc']=lib.cuDeviceGetByPCIBusId(ctypes.byref(device),b'0000:04:00.0')
    if result['device_lookup_rc']==0:
        name=ctypes.create_string_buffer(128);result['device_name_rc']=lib.cuDeviceGetName(name,len(name),device.value);result['device_name']=name.value.decode()
        value=ctypes.c_int();result['attribute_query_rc']=lib.cuDeviceGetAttribute(ctypes.byref(value),17,device.value)
        if result['attribute_query_rc']==0:result['CU_DEVICE_ATTRIBUTE_KERNEL_EXEC_TIMEOUT']=value.value
print('CL829_TIMEOUT_ATTRIBUTE',json.dumps(result,sort_keys=True))
CL829_TIMEOUT_ATTRIBUTE

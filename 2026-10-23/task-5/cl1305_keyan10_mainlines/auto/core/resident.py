"""Draft for the existing in-domain provider. No file, mapping, job or device launch."""
from types import MappingProxyType
import hashlib, math
def require(ok):
    if not ok: raise ValueError("private residency contract failed")
def checked_view(authority, handle, signed, np):
    # A read-only NumPy flag alone is insufficient. The provider proves there is no writer.
    require(authority.validate_cache_object(handle, signed) is True)
    require(authority.all_writers_excluded(handle) is True)
    view = memoryview(handle).cast("B")
    require(view.readonly and len(view)==signed.size and hashlib.sha256(view).hexdigest()==signed.sha)
    out={};used=[]
    # Intended for already validated, contiguous numerical fields, local to one window.
    # signed spans are derived independently from the authenticated NPZ layout (never pickle).
    for key, dtype, shape, start, stop, digest in signed.spans:
        d=np.dtype(dtype)
        require(all(stop<=l or hi<=start for l,hi in used))
        used.append((start,stop))
        require(key in signed.allowed and key not in out and d.kind in "buif")
        require(0<=start<stop<=len(view) and all(type(n) is int and n>0 for n in shape))
        require(stop-start==d.itemsize*math.prod(shape))
        require(hashlib.sha256(view[start:stop]).hexdigest()==digest)
        a=np.frombuffer(view[start:stop],dtype=d).reshape(shape)
        require(not a.flags.writeable and a.flags.c_contiguous)
        out[key]=a
    require(set(out)==set(signed.allowed))
    return MappingProxyType(out)
def reserve(available, planned, cpu_h, process_allowance, gpu):
    # All fields in bytes, fresh evidence supplied and bound by an independent supervisor.
    # No permissive zero, no admission on an unknown peak. These figures are not a measurement.
    required={'models_cpu','cpu_scratch','ipc_extra','unpack_peak','libs_and_sandbox',
              'features_policy','plan_objects','digest_work','parent_recompute','other_and_reserve'}
    require(set(planned)==required and set(cpu_h)=={6,7,8} and set(process_allowance)=={6,7,8})
    require(set(gpu)=={'free','model','contexts','workspace','inputs_outputs','reserve'})
    require(all(type(v)is int and v>0 for v in (available,*planned.values(),*cpu_h.values(),
                                               *process_allowance.values(),*gpu.values())))
    require(available>77468840271+sum(planned.values())+sum(cpu_h.values()))
    require(all(process_allowance[s]>cpu_h[s] for s in cpu_h))
    require(gpu['free']>sum(v for k,v in gpu.items() if k!='free'))
    return True

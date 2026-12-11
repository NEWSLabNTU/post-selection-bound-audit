"""Exact comparison at the native dataset boundary; no alignment inside tensors."""
import math
import struct
import numpy as np


def compare(a, b, path='$', out=None):
    out = [] if out is None else out
    def fail(kind, **more):
        out.append({'path': path, 'kind': kind, **more})
    if type(a) is not type(b):
        fail('type', old=str(type(a)), new=str(type(b))); return out
    # Torch is optional for independent comparator tests, but no subclass coercion.
    if type(a).__module__ == 'torch' and type(a).__name__ == 'Tensor':
        if a.device.type != 'cpu' or b.device.type != 'cpu':
            raise TypeError('only CPU tensors supported')
        if a.dtype != b.dtype or a.layout != b.layout or a.shape != b.shape:
            fail('tensor_descriptor', old=str((a.dtype,a.layout,a.shape)), new=str((b.dtype,b.layout,b.shape)))
            return out
        if a.requires_grad or b.requires_grad:
            raise TypeError('unexpected autograd tensor')
        return compare(a.numpy(), b.numpy(), path, out)
    if type(a) is dict:
        if any(type(k) is not str for k in a) or any(type(k) is not str for k in b):
            raise TypeError('non-string input dictionary key')
        if set(a) != set(b):
            fail('keys', missing=sorted(set(a)-set(b)), unexpected=sorted(set(b)-set(a)))
        for k in a:
            if k in b: compare(a[k], b[k], path+'['+repr(k)+']', out)
    elif type(a) in (list, tuple):
        if len(a) != len(b): fail('length', old=len(a), new=len(b))
        for i in range(min(len(a),len(b))): compare(a[i],b[i],f'{path}[{i}]',out)
    elif type(a) is np.ndarray or isinstance(a,np.generic):
        if a.dtype != b.dtype or a.shape != b.shape:
            fail('array_descriptor', old=str((a.dtype,a.shape)), new=str((b.dtype,b.shape))); return out
        if a.dtype.fields is not None or a.dtype.kind not in 'biufSU':
            raise TypeError('unsupported dtype '+str(a.dtype))
        av, bv = np.asarray(a), np.asarray(b)
        if a.dtype.kind == 'f':
            both_nan = np.isnan(av) & np.isnan(bv)
            # tobytes preserves element values/order, without cast or rounding.
            raw_a=np.frombuffer(av.tobytes(order='C'),dtype=np.uint8).reshape(-1,a.dtype.itemsize)
            raw_b=np.frombuffer(bv.tobytes(order='C'),dtype=np.uint8).reshape(-1,b.dtype.itemsize)
            diff=np.any(raw_a != raw_b,axis=1) & ~both_nan.reshape(-1)
        else:
            diff=np.asarray(av != bv).reshape(-1)
        bad=np.flatnonzero(diff)
        if bad.size:
            indices=[list(np.unravel_index(int(i),a.shape)) if a.shape else [] for i in bad[:16]]
            fail('element_bits' if a.dtype.kind=='f' else 'element_value', count=int(bad.size), indices=indices,
                 old_hex=av.tobytes().hex()[:128] if av.size<16 else None,
                 new_hex=bv.tobytes().hex()[:128] if bv.size<16 else None)
    elif type(a) is float:
        if not (math.isnan(a) and math.isnan(b)) and struct.pack('>d',a)!=struct.pack('>d',b):
            fail('float_bits',old=struct.pack('>d',a).hex(),new=struct.pack('>d',b).hex())
    elif type(a) in (str,bytes,int,bool,type(None)):
        if a != b: fail('exact_value',old=repr(a),new=repr(b))
    else:
        raise TypeError('unsupported native type '+str(type(a))+' at '+path)
    return out


def selftest():
    cases=[]
    def test(name,a,b,different):
        actual=bool(compare(a,b)); assert actual==different,(name,actual,different)
        cases.append({'name':name,'expected_difference':different,'actual_difference':actual})
    f=np.array([1.],dtype='<f4'); bit=f.view('<u4').copy();bit[0]^=1
    test('one_bit_float',f,bit.view('<f4'),True)
    test('signed_zero',np.array([0.]),np.array([-0.]),True)
    na=np.array([0x7fc00001],dtype='<u4').view('<f4')
    nb=np.array([0xffc00002],dtype='<u4').view('<f4')
    test('nan_payload_and_sign_ignored',na,nb,False)
    test('one_side_nan',na,np.array([1.],dtype='<f4'),True)
    test('nan_position',np.array([np.nan,1.]),np.array([1.,np.nan]),True)
    test('inf_sign',np.array([np.inf]),np.array([-np.inf]),True)
    test('mask',np.array([True,False]),np.array([True,True]),True)
    test('center_index',{'track_index_to_predict':np.int64(1)},{'track_index_to_predict':np.int64(2)},True)
    test('agent_slot_order',np.array([[1,2],[3,4]]),np.array([[3,4],[1,2]]),True)
    test('map_slot_order',[1,2],[2,1],True)
    test('identity',{'id':'a'},{'id':'b'},True)
    test('missing_key',{'a':1},{},True)
    test('dtype',np.array([1],dtype='i4'),np.array([1],dtype='i8'),True)
    test('shape',np.array([[1]]),np.array([1]),True)
    test('scalar_type',1,True,True)
    test('dict_insertion_order_only',{'a':1,'b':2},{'b':2,'a':1},False)
    test('np_scalar_equal',np.float32(1),np.float32(1),False)
    test('bytes_vs_str',b'a','a',True)
    try: compare(object(),object())
    except TypeError: cases.append({'name':'unknown_type','rejected':True})
    else: raise AssertionError('unknown type accepted')
    try: compare(np.array([object()],dtype=object),np.array([object()],dtype=object))
    except TypeError: cases.append({'name':'object_array','rejected':True})
    else: raise AssertionError('object dtype accepted')
    return {'status':'PASS','count':len(cases),'cases':cases}

if __name__=='__main__':
    import json
    print(json.dumps(selftest(),sort_keys=True))

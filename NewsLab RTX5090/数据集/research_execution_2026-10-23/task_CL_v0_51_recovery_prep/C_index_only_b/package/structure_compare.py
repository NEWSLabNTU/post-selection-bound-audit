"""Read-only structural comparator. No SDK, I/O, rounding, or array sorting.

Dictionary insertion order is separately reported, never normalized in inputs.
Object sharing/pickle memo IDs and layout/strides are not deep-value semantics.
"""
import collections
import io
import json
import math
import pickle
import struct
import numpy as np

RULES = {
 'types':'Exact Python class, including dict/OrderedDict/defaultdict and NumPy scalar classes; no coercion.',
 'dicts':'Typed key sets and values compared independently of insertion order; every differing order emits full path and complete old/new typed key sequences.',
 'lists_arrays':'List/tuple type, length and order retained; ndarray exact class/dtype/shape and position-by-position values; no tolerance, rounding, permutation or sorting.',
 'dtype':'Equality plus dtype.str, dtype.descr, itemsize and metadata; unsupported metadata fails closed.',
 'finite':'Exact == plus sign of zero; +0/-0 is a content difference.',
 'nonfinite':'NaN matches only NaN at same position/component; payload/sign-bit differences recorded separately. Inf requires same sign and position; complex real and imaginary parts compared independently.',
 'unsupported':'Unsupported object/key/dtype/cycle yields complete=false, never PASS; no generic fallback equality.',
 'scope':'Deep values and ordered sequences, not pickle byte reproducibility, object aliasing, ndarray strides/storage layout, training acceptance or arbitrary SDK behavior.',
 'numeric_differences':'Every differing array field reports full count and up to 20 example indices, explicitly marked; dictionary order paths/key sequences never truncated.'}

class Unsupported(Exception): pass

def type_name(x):return type(x).__module__+'.'+type(x).__qualname__

def scalar_description(x):
 if x is None:return {'type':'builtins.NoneType','value':None}
 if isinstance(x,np.generic):
  return {'type':type_name(x),'dtype':x.dtype.str,'repr':repr(x),'bytes_hex':x.tobytes().hex()}
 if type(x) in (str,int,bool):return {'type':type_name(x),'value':x}
 if type(x) is bytes:return {'type':'builtins.bytes','hex':x.hex()}
 if type(x) is float:return {'type':'builtins.float','repr':repr(x),'hex':x.hex(),'bits_hex':struct.pack('>d',x).hex()}
 if type(x) is complex:return {'type':'builtins.complex','real':scalar_description(x.real),'imag':scalar_description(x.imag)}
 if type(x) is tuple:return {'type':'builtins.tuple','items':[scalar_description(v) for v in x]}
 raise Unsupported('unsupported key/scalar '+type_name(x))

def key_signature(x):
 if isinstance(x,np.generic) and x.dtype.kind not in 'biufcSU':raise Unsupported('unsupported numpy dictionary key '+str(x.dtype))
 if isinstance(x,(float,np.floating)) and bool(np.isnan(x)):raise Unsupported('NaN dictionary key has no reliable identity match')
 return json.dumps(scalar_description(x),sort_keys=True,ensure_ascii=False,allow_nan=False)

def segment(k):
 return '['+json.dumps(k,ensure_ascii=False)+']' if type(k) is str else '[key:'+key_signature(k)+']'

def summary(x):
 if type(x) is np.ndarray:return {'type':type_name(x),'dtype':x.dtype.str,'shape':list(x.shape)}
 if isinstance(x,np.generic) or type(x) in (str,int,float,complex,bool,bytes,type(None)):return scalar_description(x)
 return {'type':type_name(x),'length':len(x) if hasattr(x,'__len__') else None}

class Comparator:
 def __init__(self):
  self.differences=[];self.orders=[];self.representations=[];self.stats=collections.Counter();self.types=collections.Counter();self.dtypes=collections.Counter();self.stack=set()
 def add(self,path,kind,a,b,**extra):self.differences.append({'path':path,'kind':kind,'old':summary(a),'new':summary(b),**extra})
 def mask_diff(self,path,kind,mask,a,b):
  mask=np.asarray(mask);count=int(np.count_nonzero(mask))
  if not count:return
  flat=np.flatnonzero(mask.reshape(-1));examples=[]
  for i in flat[:20]:
   ix=tuple(int(n) for n in np.unravel_index(int(i),mask.shape)) if mask.shape else ()
   examples.append({'index':list(ix),'old':summary(a[ix]),'new':summary(b[ix])})
  self.differences.append({'path':path,'kind':kind,'count':count,'examples':examples,'examples_truncated':count>20})
 def floats(self,a,b,path):
  an,bn=np.isnan(a),np.isnan(b);ap,bp=np.isposinf(a),np.isposinf(b);am,bm=np.isneginf(a),np.isneginf(b)
  for name,m in [('old_nan',an),('new_nan',bn),('old_posinf',ap),('new_posinf',bp),('old_neginf',am),('new_neginf',bm)]:self.stats[name]+=int(np.count_nonzero(m))
  self.mask_diff(path,'nan_placement',an!=bn,a,b)
  self.mask_diff(path,'infinity_sign_or_placement',(ap!=bp)|(am!=bm),a,b)
  finite=np.isfinite(a)&np.isfinite(b)
  self.mask_diff(path,'finite_numeric_value',finite&(a!=b),a,b)
  self.mask_diff(path,'signed_zero',finite&(a==0)&(b==0)&(np.signbit(a)!=np.signbit(b)),a,b)
  both_nan=an&bn
  if np.any(both_nan):
   av=np.ascontiguousarray(a).view(np.uint8).reshape(-1,a.dtype.itemsize)
   bv=np.ascontiguousarray(b).view(np.uint8).reshape(-1,b.dtype.itemsize)
   raw=np.any(av!=bv,axis=1).reshape(a.shape)&both_nan
   if np.any(raw):self.representations.append({'path':path,'kind':'nan_payload_or_sign_bits','count':int(np.count_nonzero(raw)),'does_not_change_declared_nan_value_rule':True})
 def array(self,a,b,path):
  self.stats['arrays']+=1;self.stats['array_elements']+=a.size;self.dtypes[a.dtype.str]+=1
  if a.dtype.metadata or b.dtype.metadata:raise Unsupported(path+': dtype metadata unsupported')
  da=(a.dtype.str,a.dtype.descr,a.dtype.itemsize);db=(b.dtype.str,b.dtype.descr,b.dtype.itemsize)
  if a.dtype!=b.dtype or da!=db:self.add(path,'dtype',a,b,old_dtype=repr(da),new_dtype=repr(db));return
  if a.shape!=b.shape:self.add(path,'shape',a,b);return
  kind=a.dtype.kind
  if kind=='f':self.floats(a,b,path)
  elif kind=='c':self.floats(a.real,b.real,path+'::<real>');self.floats(a.imag,b.imag,path+'::<imag>')
  elif kind in 'biuSU':self.mask_diff(path,'array_values',a!=b,a,b)
  elif kind=='O':
   for ix in np.ndindex(a.shape):self.walk(a[ix],b[ix],path+'['+','.join(map(str,ix))+']')
  elif kind=='V' and a.dtype.names:
   for name in a.dtype.names:self.array(a[name],b[name],path+'::<field '+repr(name)+'>')
  elif kind=='V':
   av=np.ascontiguousarray(a).view(np.uint8).reshape(-1,a.dtype.itemsize);bv=np.ascontiguousarray(b).view(np.uint8).reshape(-1,b.dtype.itemsize)
   self.mask_diff(path,'void_bytes',np.any(av!=bv,axis=1).reshape(a.shape),a,b)
  else:raise Unsupported(path+': unsupported dtype '+str(a.dtype))
 def walk(self,a,b,path='$'):
  self.stats['nodes']+=1;self.types[type_name(a)]+=1
  if type(a)!=type(b):self.add(path,'type',a,b);return
  ta=type(a)
  if ta in (dict,collections.OrderedDict,collections.defaultdict,list,tuple,np.ndarray):
   pair=(id(a),id(b))
   if pair in self.stack:raise Unsupported(path+': cyclic containers unsupported')
   self.stack.add(pair)
   try:self.container(a,b,path)
   finally:self.stack.remove(pair)
  elif isinstance(a,np.generic):
   self.stats['numpy_scalars']+=1;self.array(np.asarray(a),np.asarray(b),path+'::<numpy-scalar>')
  elif ta in (str,bytes,int,bool,type(None)):
   if a!=b:self.add(path,'scalar_value',a,b)
  elif ta is float:
   self.stats['python_floats']+=1
   # Python float is binary64; array construction preserves it exactly.
   self.floats(np.array(a),np.array(b),path+'::<python-float>')
  elif ta is complex:
   self.walk(a.real,b.real,path+'::<real>');self.walk(a.imag,b.imag,path+'::<imag>')
  elif ta in (set,frozenset):
   ak={key_signature(k):k for k in a};bk={key_signature(k):k for k in b}
   if set(ak)!=set(bk):self.add(path,'set_members',a,b,old_members=list(ak),new_members=list(bk))
  else:raise Unsupported(path+': unsupported type '+type_name(a))
 def container(self,a,b,path):
  if type(a) is np.ndarray:self.array(a,b,path);return
  if isinstance(a,dict):
   if type(a) is collections.defaultdict:
    allowed=(None,int,float,str,bool,list,dict,set,tuple)
    if a.default_factory not in allowed or b.default_factory not in allowed:raise Unsupported(path+': unsupported defaultdict factory')
    if a.default_factory is not b.default_factory:self.differences.append({'path':path,'kind':'default_factory','old':repr(a.default_factory),'new':repr(b.default_factory)})
   ak=[key_signature(k) for k in a];bk=[key_signature(k) for k in b]
   if len(set(ak))!=len(ak) or len(set(bk))!=len(bk):raise Unsupported(path+': typed key collision')
   am=dict(zip(ak,a));bm=dict(zip(bk,b))
   if set(ak)!=set(bk):self.differences.append({'path':path,'kind':'missing_or_extra_keys','old_only':[scalar_description(am[k]) for k in ak if k not in bm],'new_only':[scalar_description(bm[k]) for k in bk if k not in am]})
   if ak!=bk:self.orders.append({'path':path,'same_typed_key_set':set(ak)==set(bk),'old_key_order':[scalar_description(k) for k in a],'new_key_order':[scalar_description(k) for k in b]})
   for sig in ak:
    if sig in bm:self.walk(a[am[sig]],b[bm[sig]],path+segment(am[sig]))
  else:
   if len(a)!=len(b):self.add(path,'sequence_length',a,b)
   for i in range(min(len(a),len(b))):self.walk(a[i],b[i],path+'['+str(i)+']')
 def compare(self,a,b):
  complete=True;error=None
  try:self.walk(a,b)
  except Unsupported as exc:complete=False;error=str(exc)
  return {'complete':complete,'deep_content_equal_ignoring_dict_order':complete and not self.differences,
   'content_differences':self.differences,'dictionary_order_differences':self.orders,'representation_differences':self.representations,
   'unsupported_error':error,'counts':dict(self.stats),'types':dict(self.types),'array_dtypes':dict(self.dtypes)}

class LimitedUnpickler(pickle.Unpickler):
 def find_class(self,module,name):
  if module in ('numpy','numpy.core.multiarray','numpy._core.multiarray','numpy.core.numeric','numpy._core.numeric') and name in ('ndarray','dtype','_reconstruct','scalar','_frombuffer'):
   return super().find_class(module,name)
  if module=='collections' and name in ('OrderedDict','defaultdict'):return getattr(collections,name)
  if module=='builtins' and name in ('set','frozenset','slice','dict','list','tuple','int','float','str','bool','complex','bytes'):return super().find_class(module,name)
  raise Unsupported('pickle global not allowed: '+module+'.'+name)

def deserialize(data):return LimitedUnpickler(io.BytesIO(data)).load()

def selftest():
 cases=[]
 def check(name,a,b,eq,kinds=(),orders=None,complete=True):
  r=Comparator().compare(a,b);seen={d['kind'] for d in r['content_differences']}
  assert r['complete']==complete,(name,r)
  assert r['deep_content_equal_ignoring_dict_order']==eq,(name,r)
  assert set(kinds)<=seen,(name,r)
  if orders is not None:assert len(r['dictionary_order_differences'])==orders,(name,r)
  cases.append({'name':name,'expected_equal':eq,'expected_complete':complete,'required_difference_kinds':list(kinds),'actual':r,'status':'PASS'})
 check('reversed_dictionary_only',{'x':1,'y':2},{'y':2,'x':1},True,orders=1)
 check('nested_order_full_path',{'metadata':{'a':1,'b':2}},{'metadata':{'b':2,'a':1}},True,orders=1)
 assert cases[-1]['actual']['dictionary_order_differences'][0]['path']=='$["metadata"]'
 check('numeric_one_to_two',{'x':1},{'x':2},False,('scalar_value',))
 check('identity_changed',{'scenario_id':'anchor-a'},{'scenario_id':'anchor-b'},False,('scalar_value',))
 check('missing_key',{'id':'a','x':1},{'id':'a'},False,('missing_or_extra_keys',))
 check('bool_not_int',True,1,False,('type',))
 check('typed_key_bool_not_int',{True:'a'},{1:'a'},False,('missing_or_extra_keys',))
 check('sequence_order',[1,2],[2,1],False,('scalar_value',))
 check('tuple_not_list',(1,),[1],False,('type',))
 check('sequence_length',[1],[1,2],False,('sequence_length',))
 check('ndarray_order',np.array([1,2]),np.array([2,1]),False,('array_values',))
 check('dtype_difference',np.array([1],dtype='f4'),np.array([1],dtype='f8'),False,('dtype',))
 check('shape_difference',np.array([1,2]),np.array([[1,2]]),False,('shape',))
 check('finite_no_tolerance',np.array([1.0]),np.array([np.nextafter(1.,2.)]),False,('finite_numeric_value',))
 check('same_nan_positions',np.array([np.nan,1.]),np.array([np.nan,1.]),True)
 check('nan_placement',np.array([np.nan,1.]),np.array([1.,np.nan]),False,('nan_placement',))
 check('inf_sign',np.array([np.inf]),np.array([-np.inf]),False,('infinity_sign_or_placement',))
 check('same_signed_inf',np.array([np.inf,-np.inf]),np.array([np.inf,-np.inf]),True)
 check('signed_zero',np.array([0.]),np.array([-0.]),False,('signed_zero',))
 check('python_nan',float('nan'),float('nan'),True)
 check('numpy_scalar_identity',np.int64(4),np.int64(5),False,('array_values',))
 check('numpy_scalar_type',np.int32(4),np.int64(4),False,('type',))
 check('numpy_float_scalar',np.float32(1.),np.float32(2.),False,('finite_numeric_value',))
 check('complex_nan_other_component',np.array([complex(float('nan'),1.)]),np.array([complex(float('nan'),2.)]),False,('finite_numeric_value',))
 check('object_array_order',np.array(['a',1],dtype=object),np.array([1,'a'],dtype=object),False,('type',))
 check('defaultdict_factory',collections.defaultdict(int,{'a':1}),collections.defaultdict(list,{'a':1}),False,('default_factory',))
 nan1=np.array([0x7ff8000000000001],dtype=np.uint64).view(np.float64);nan2=np.array([0x7ff8000000000002],dtype=np.uint64).view(np.float64)
 check('nan_payload_reported',nan1,nan2,True)
 assert cases[-1]['actual']['representation_differences'][0]['count']==1
 class Unknown:pass
 check('unsupported_not_pass',Unknown(),Unknown(),False,complete=False)
 check('unsupported_datetime',np.array([0],dtype='datetime64[ns]'),np.array([0],dtype='datetime64[ns]'),False,complete=False)
 cycle=[];cycle.append(cycle);check('cycle_not_skipped',cycle,cycle,False,complete=False)
 return {'status':'PASS','case_count':len(cases),'cases':cases,'numpy_version':np.__version__,'rules':RULES}

if __name__=='__main__':print(json.dumps(selftest(),ensure_ascii=False,allow_nan=False))

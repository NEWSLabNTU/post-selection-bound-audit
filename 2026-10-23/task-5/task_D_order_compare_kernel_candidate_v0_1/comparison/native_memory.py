"""Storage-only adaptation of the frozen native one-scene HDF5 writer.

No target/agent/map sorting, preprocessing algorithm or model code is replaced.
"""
import builtins
import io
import os
import pickle
import time
import warnings
from pathlib import Path
from types import SimpleNamespace
from single_directory import starting_frame
import h5py
import numpy as np
from omegaconf import OmegaConf
from unitraj.datasets import base_dataset as native
from unitraj.datasets.autobot_dataset import AutoBotDataset
from unitraj.datasets.wayformer_dataset import WayformerDataset

REAL_H5=h5py.File
MAX_BUFFER=512*1024**2

class BoundedBuffer(io.BytesIO):
    def __init__(self,limit=MAX_BUFFER):
        super().__init__();self.limit=limit;self.peak=0
    def write(self,data):
        n=self.tell()+len(data)
        if n>self.limit: raise MemoryError('in-memory HDF5 buffer limit')
        result=super().write(data);self.peak=max(self.peak,n);return result
    def truncate(self,size=None):
        n=self.tell() if size is None else size
        if n>self.limit: raise MemoryError('in-memory HDF5 truncate limit')
        self.peak=max(self.peak,n);return super().truncate(size)

def compatibility():
    b=BoundedBuffer(1024**2)
    with REAL_H5(b,'w',driver='fileobj') as h:
        g=h.create_group('g')
        g.create_dataset('z',data=np.array([1.,-0.,np.nan],dtype='<f4'))
        g.create_dataset('a',data=np.bytes_('identity'))
    b.seek(0)
    with REAL_H5(b,'r',driver='fileobj') as h:
        assert list(h['g'].keys())==['a','z']
        assert h['g']['a'][()].decode()=='identity'
        assert h['g']['z'][()].dtype==np.dtype('<f4')
    over=BoundedBuffer(8)
    try: over.write(b'123456789')
    except MemoryError: pass
    else: raise AssertionError('buffer ceiling not enforced')
    return {'status':'PASS','driver':'fileobj','real_h5py':h5py.__version__,'memory_only':True,
            'key_order':'native HDF5 group.keys(), default track_order unchanged','buffer_bytes':b.peak}

class SceneView:
    def __init__(self,model,config,scene_path,scenario_id):
        self.buffer=BoundedBuffer();self.handle=None
        cls={'autobot':AutoBotDataset,'wayformer':WayformerDataset}[model]
        self.dataset=cls.__new__(cls)
        ds=self.dataset;ds.config=OmegaConf.create(config);ds.is_validation=False
        ds.starting_frame=starting_frame(config, directory_count=1);ds.file_cache={};ds.data_loaded_memory=[]
        ds.cache_path='__memory_native_cache__'
        self.h5_path=os.path.join(ds.cache_path,'0.h5')
        p=Path(scene_path)
        chunk=pickle.dumps((str(p.parent),{p.name:'.'},[p.name],'nuplan_v1.1'),protocol=pickle.HIGHEST_PROTOCOL)
        old_open=native.__dict__.get('open',None);old_h5=native.h5py
        old_filter=ds.trajectory_filter;filter_calls=[]
        def traced_filter(value):
            returned=old_filter(value)
            filter_calls.append({'returned_ids':list(returned.keys())})
            return returned
        ds.trajectory_filter=traced_filter
        def input_open(path,mode='r',*args,**kwargs):
            if os.fspath(path)==os.path.join('tmp','0.pkl') and mode=='rb': return io.BytesIO(chunk)
            raise RuntimeError('unexpected native module open: '+str(path))
        def output_file(path,mode=None,*args,**kwargs):
            if os.fspath(path)!=self.h5_path or mode!='w' or args or kwargs:
                raise RuntimeError('unexpected native HDF5 writer call')
            return REAL_H5(self.buffer,'w',driver='fileobj')
        native.open=input_open;native.h5py=SimpleNamespace(File=output_file)
        started=time.monotonic()
        try:
            # Native code catches preprocessing exceptions. Empty/partial targets
            # are independently rejected below, and emitted warnings are retained.
            with warnings.catch_warnings(record=True) as caught:
                warnings.simplefilter('always')
                self.files=ds.process_data_chunk(0)
            self.warnings=[{'category':w.category.__name__,'message':str(w.message)} for w in caught]
        finally:
            native.h5py=old_h5
            if old_open is None: del native.open
            else: native.open=old_open
            ds.trajectory_filter=old_filter
        self.seconds=time.monotonic()-started
        if not self.files: raise RuntimeError('native preprocessing returned no targets')
        self.buffer.seek(0);self.handle=REAL_H5(self.buffer,'r',driver='fileobj')
        ds.file_cache[self.h5_path]=self.handle
        ds.data_loaded=self.files;ds.data_loaded_keys=list(self.files)
        self.index={};self.native_order=[];self.key_orders={}
        for i,key in enumerate(ds.data_loaded_keys):
            record=ds[i]
            sid,tid=record['scenario_id'],record['center_objects_id']
            if not isinstance(sid,str) or not isinstance(tid,str) or sid!=scenario_id:
                raise RuntimeError('native internal scenario/target identity mismatch')
            if tid in self.index: raise RuntimeError('duplicate native target identity')
            self.index[tid]=i;self.native_order.append(tid);self.key_orders[tid]=list(self.handle[key].keys())
        self.filter_calls=filter_calls
    def get(self,tid):
        rec=self.dataset[self.index[tid]]
        return rec,self.dataset.collate_fn([rec])
    def close(self):
        if self.handle is not None:self.handle.close()
        self.dataset.file_cache.clear();self.buffer.close()

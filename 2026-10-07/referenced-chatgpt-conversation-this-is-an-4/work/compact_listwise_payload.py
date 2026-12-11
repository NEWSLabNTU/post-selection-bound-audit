from pathlib import Path
import sys,zipfile,io,json,hashlib
base=Path(__file__).absolute().parent.parent;sys.path.insert(0,str(base/'work/torch271'))
import numpy as np
folder=base/'outputs/listwise_objective';manifest={};mapping=[];heads=set();checksum=lambda b:hashlib.sha256(b).hexdigest()
def blob(**x):
    buf=io.BytesIO();np.savez_compressed(buf,**x);return buf.getvalue()
with zipfile.ZipFile(folder/'frozen_inputs.zip') as source,zipfile.ZipFile(folder/'compact_inputs.zip','w',zipfile.ZIP_DEFLATED) as target:
    panel=json.loads(source.read('panel.json'))
    def put(name,data):manifest[name]=checksum(data);target.writestr(name,data)
    for name in source.namelist():
        if name=='SHA256_MANIFEST.json':continue
        data=source.read(name)
        if not name.startswith(('inner_features/','outer_features/')) or not name.endswith('.npz'):put(name,data);continue
        parts=name.split('/');model=parts[1];sid=Path(name).stem;k=18 if model=='SF' else 19;n=panel['native_N'][model][sid]
        with np.load(io.BytesIO(data)) as z:x=z['X']
        head=x[:,:120].copy();key=checksum(head.tobytes())
        if key not in heads:put('shared/'+key+'.npz',blob(X=head));heads.add(key)
        if n>k:
            r=x.reshape(k,n-k,184);f=np.concatenate([r[:,0,120:136],r[0,:,136:152]])
            o,i=np.meshgrid(np.arange(k),np.arange(k,n),indexing='ij');o=o.ravel();i=i.ravel()
            rebuilt=np.column_stack([head,f[o],f[i],f[i]-f[o],np.abs(f[i]-f[o])])
            assert rebuilt.dtype==x.dtype and rebuilt.tobytes()==x.tobytes()
        else:f=np.empty((n,16),np.float32)
        desc='descriptors/'+str(len(mapping))+'.npz';put(desc,blob(f=f))
        mapping.append(dict(file=name,head='shared/'+key+'.npz',descriptors=desc,K=k,N=n,shape=list(x.shape),array_sha256=checksum(x.tobytes()),original_npz_sha256=checksum(data)))
    put('feature_mapping.json',json.dumps(mapping).encode())
    target.writestr('COMPACT_MANIFEST.json',json.dumps(manifest,indent=2))
print('COMPACT_FROZEN_INPUTS',len(mapping),'unique_shared120',len(heads),'bytes',(folder/'compact_inputs.zip').stat().st_size)

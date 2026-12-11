import zipfile, io, json, numpy as np
Z=zipfile.ZipFile('/mnt/user-data/uploads/outputs/objective_ablation_frozen_inputs_v1.zip')
P=json.loads(Z.read('panel.json'))
K={'SF':18,'WF':19}
def npz(path): return np.load(io.BytesIO(Z.read(path)),allow_pickle=False)
def gains(m,sid): d=npz(f'formal_reference/gains/{m}/{sid}.npz'); return d['D']
def X(m,f,part,sid): return npz(f'features/{m}/{f}/{part}/{sid}.npz')['X']
def split(f): s=P['splits'][str(f)]; return s['outer_train'],s['outer_test']
def scene(m,f,part,sid):
    D=gains(m,sid).ravel()
    if D.size==0: return None
    x=X(m,f,part,sid); assert x.shape[0]==D.size, (m,sid,x.shape,D.size)
    return x,D

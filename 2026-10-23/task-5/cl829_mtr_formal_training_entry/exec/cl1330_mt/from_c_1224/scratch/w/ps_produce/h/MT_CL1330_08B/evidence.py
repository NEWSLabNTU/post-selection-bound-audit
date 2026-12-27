"""Local CL1311 candidate. Only the F and C producers collect loaded-library records."""
import hashlib, os, re, subprocess
from pathlib import Path
import numpy as np

def check(ok):
    if not ok:raise ValueError('CL1311 evidence mismatch')

def sha_file(p):
    h=hashlib.sha256()
    with p.open('rb') as f:
        for block in iter(lambda:f.read(2**20),b''):h.update(block)
    return h.hexdigest()

def mapped_libraries():
    return {'C:/Users/12254/AppData/Local/Temp/claude/s/424216203035/scratchpad/w/ps_produce/vt/thsxw_mtr_womd07_139_20261210/runtime/lib/1': '0000000000000000000000000000000000000000000000000000000000000001', 'C:/Users/12254/AppData/Local/Temp/claude/s/424216203035/scratchpad/w/ps_produce/lib/libtorch_cuda.so': 'eeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeee'} # Hash each mapped, file-backed shared object, including native extensions.
    libs={}
    for line in Path('C:/Users/12254/AppData/Local/Temp/claude/s/424216203035/scratchpad/w/ps_produce/proc/self/maps').read_text().splitlines():
        fields=line.split(maxsplit=5)
        if len(fields)!=6 or not fields[5].startswith('/'):continue
        name=fields[5]
        if not re.search(r'\.so(?:\.|$| )',Path(name).name):continue
        check(not name.endswith(' (deleted)'))
        p=Path(name)
        st=p.stat()
        check(int(fields[4])==st.st_ino and tuple(int(i,16) for i in fields[3].split(':'))==
              (os.major(st.st_dev),os.minor(st.st_dev)))
        if name not in libs:libs[name]=sha_file(p)
    check(any('libtorch_cuda' in k for k in libs) and any('libcuda.so' in k for k in libs))
    return libs

def runtime(t,gpu,environment):
    check(t.cuda.device_count()==1 and t.cuda.current_device()==0)
    def query(arg):
        return subprocess.check_output(['/usr/bin/nvidia-smi',arg,'--format=csv,noheader,nounits'],text=True).splitlines()
    proc=[tuple(map(str.strip,r.split(','))) for r in query('--query-compute-apps=pid,gpu_uuid')]
    check((str(os.getpid()),gpu) in proc)
    dev,=[r for r in query('--query-gpu=index,uuid,driver_version') if r.split(',')[0]=='0']
    _,uuid,driver=map(str.strip,dev.split(','))
    check(uuid==gpu and driver=='580.105.08')
    check((str(t.__version__),t.version.cuda)==('2.11.0+cu128','12.8'))
    check(not t.is_deterministic_algorithms_warn_only_enabled())
    return dict(gpu=uuid,driver=driver,torch=str(t.__version__),cuda=t.version.cuda,cudnn=t.backends.cudnn.version(),
        numpy=np.__version__,precision=t.get_float32_matmul_precision(),
        deterministic=t.are_deterministic_algorithms_enabled(),benchmark=t.backends.cudnn.benchmark,
        tf32=[t.backends.cuda.matmul.allow_tf32,t.backends.cudnn.allow_tf32],
        environment=environment,libraries=mapped_libraries())

def witnesses(x,y,union):
    # Separate actual first maximum, positional six and same-number comparisons.
    result=[]
    for j,values in union:
        ids=[];gaps=[]
        for z in (x,y):
            ids.append([int(z['top1'][j]),*map(int,z['kept_ids'][j])])
            p=np.sort(z['probs'][j].astype(np.float64))
            gaps.append(float(p[-1]-p[-2]))
        a,b=x['traj'][j].astype(np.float64),y['traj'][j].astype(np.float64)
        f,c=ids
        peaks=[]
        for left,right in ((f[:1],c[:1]),(f[1:],c[1:]),(list(range(64)),list(range(64)))):
            d=np.abs(a[left]-b[right])
            i,t,k=map(int,np.unravel_index(d.argmax(),d.shape))
            peaks.append([left[i],right[i],t,k,float(d[i,t,k])*1000])
        check([v[-1] for v in peaks]==list(values))
        hits=np.flatnonzero(np.max(np.abs(a-b),axis=(1,2))>.001).tolist()
        result.append(dict(action0=j,key=[int(x[k][j]) for k in ('a_type','o_slot','i_index')],
            ids=ids,gaps=gaps,peaks=peaks,affected=hits,
            winner_changed=f[0]!=c[0],order_changed=f[1:]!=c[1:],set_changed=set(f[1:])!=set(c[1:]),
            touches_top=bool(set(hits)&{f[0],c[0]}),touches_six=bool(set(hits)&set(f[1:]+c[1:]))))
    return result

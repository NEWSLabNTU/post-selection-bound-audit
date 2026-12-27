"""GPU side only. No dataset opener or sample lookup. Native components are compared in memory."""
import json,sys,os,uuid,ctypes,re,hashlib
from pathlib import Path
from contextlib import contextmanager
from cpu_origin import pack,sha,create,BASE,CONFIG,stable
from contract import GPU,exact_model_files,read_only
from roles import input_paths
from history import ADAPTER
from launch_cpu import require,hashed
from origin241 import config

def live_uuid():
    driver=ctypes.CDLL('libcuda.so.1')
    device=ctypes.c_int()
    identifier=(ctypes.c_ubyte*16)()
    require(driver.cuInit(0)==0 and driver.cuDeviceGet(ctypes.byref(device),0)==0)
    require(driver.cuDeviceGetUuid(ctypes.byref(identifier),device)==0)
    return 'GPU-'+str(uuid.UUID(bytes=bytes(identifier)))

def libraries():
    live={}
    for line in Path('/proc/self/maps').read_text().splitlines():
        parts=line.split(maxsplit=5)
        if len(parts)!=6 or not parts[-1].startswith('/'):continue
        name=parts[-1]
        if not re.search(r'\.so(?:\.|$| )',Path(name).name):continue
        require(not name.endswith(' (deleted)'))
        p=Path(name)
        st=p.stat()
        require(st.st_ino==int(parts[4]) and
            (os.major(st.st_dev),os.minor(st.st_dev))==tuple(int(x,16) for x in parts[3].split(':')))
        if name not in live:live[name]=hashed(p)
    require(any('libtorch_cuda' in n for n in live) and any('libcuda.so' in n for n in live))
    return live

def loader(ticket,rows):
    model_spec=ticket['model']
    @contextmanager
    def load(pin,ckpt,sidecar):
        import native_build as b
        import mtr_adapter,trial_eval
        t=b.torch
        seed=int(pin['seed'])
        require(hashed(Path(mtr_adapter.__file__))==ADAPTER and hashed(Path(trial_eval.__file__))==pin['entry_sha256'])
        path,h=input_paths(pin)['config']
        cfg=config(path.read_bytes(),pin,rows)
        values={k:v['value'] for k,v in cfg['fields'].items()}
        values['mtr']=cfg['mtr']
        require(values['mtr']['order']['sha256']==pin['order'] and values['run_identity']==pin['run_identity'])
        require(model_spec['files']==exact_model_files(pin,values))
        for f,d in model_spec['files'].items():
            read_only(Path(f))
            require(hashed(Path(f))==d)
        for key,val in values['required_process_env'].items():
            if key!='CUDA_VISIBLE_DEVICES':require(os.environ.get(key)==val)
        require(os.environ['CUDA_VISIBLE_DEVICES']=='0' and os.getenv('TORCH_ALLOW_TF32_CUBLAS_OVERRIDE')!='1')
        require((str(t.__version__),t.version.cuda)==('2.11.0+cu128','12.8'))
        require(t.cuda.device_count()==1 and live_uuid()==model_spec['uuid']==GPU)
        raw=sidecar.read_bytes()
        require(sha(raw)==model_spec['sidecar'])
        receipt=json.loads(raw)
        require(receipt['identity']==cfg['mtr']['registered_identity'])
        mods,_=b.import_entry_package(BASE/CONFIG[seed]/'entry_evo',values)
        settings=mods['mtr_runtime'].READ_SETTINGS
        for k,n in dict(past_len=21,max_num_agents=32,max_num_roads=768,max_points_per_lane=20,
                        num_points_each_polyline=20).items():require(settings[k]==n)
        with ckpt.open('rb') as weights:
            identity=stable(weights.fileno())
            check=hashlib.sha256()
            for block in iter(lambda:weights.read(1048576),b''):check.update(block)
            require(check.hexdigest()==pin['checkpoint_sha256'] and stable(weights.fileno())==identity)
            weights.seek(0)
            model,nms,info=b.build_route_model(mods,values,weights,receipt)
            require(stable(weights.fileno())==identity)
        from deps241 import verified_imports,INDEX,PTH_SHA
        imports=verified_imports()
        require(info['tensor_digests_equal_receipt'] is True and info['strict_load'] is True)
        require(info['anchors']['sha256']==pin['anchors_sha256'])
        require(info['intention_points_file']==info['anchors']['path'])
        for field in ('mtr_source_sha256','nms_source_sha256'):require(info[field]==pin[field])
        t.cuda.set_device(0)
        t.use_deterministic_algorithms(True)
        t.backends.cudnn.benchmark=False
        t.backends.cudnn.allow_tf32=False
        t.backends.cuda.matmul.allow_tf32=False
        t.set_float32_matmul_precision('highest')
        live=dict(seed=seed,run_identity=values['run_identity'],order=values['mtr']['order']['sha256'],
            checkpoint=str(ckpt),epoch=int(pin['epoch']),physical_device='241/GPU0',tensor_receipt_verified=True,
            precision=t.get_float32_matmul_precision(),adapter_sha256=ADAPTER,run_config_sha256=h,
            entry_sha256=pin['entry_sha256'],nms_source_sha256=info['nms_source_sha256'],
            mtr_source_sha256=info['mtr_source_sha256'],anchors_sha256=info['anchors']['sha256'],
            checkpoint_sha256=pin['checkpoint_sha256'])
        adapter=mtr_adapter.Adapter(model,nms,trial_eval.mtr_predictions,live,'cuda:0')
        before=libraries()
        require(all(model_spec['libraries'].get(n)==v for n,v in before.items()))
        yield adapter,t,live
        require(len(adapter.batch_sizes)==ticket['request']['ego'] and set(adapter.batch_sizes)=={1})
        actual=libraries()
        require(all(model_spec['libraries'].get(n)==h for n,h in actual.items()) and live_uuid()==GPU)
        require(all(actual.get(n)==h for n,h in before.items()))
        final_imports=verified_imports()
        require(all(final_imports.get(n)==h for n,h in imports.items()))
        create(Path('/live/live.json'),pack(dict(grant=ticket['grant'],request=ticket['request'],uuid=GPU,
            interpreter=sys.executable,pth=PTH_SHA,dependency_index=INDEX,imports=final_imports,
            pyvenv_sha256=model_spec['pyvenv_sha256'],
            libraries=actual,torch=str(t.__version__),cuda=t.version.cuda,precision=live['precision'],
            sidecar=sha(raw),model=live)))
    return load

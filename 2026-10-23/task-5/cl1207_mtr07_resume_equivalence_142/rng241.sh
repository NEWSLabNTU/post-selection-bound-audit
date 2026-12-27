set -eu
test "$(hostname)" = newslab-server-241
test "$(id -un)" = thsxw
date -Is
u=$(nvidia-smi -i 1 --query-gpu=uuid --format=csv,noheader)
nvidia-smi -i 1 --query-gpu=index,uuid,memory.free --format=csv,noheader
test "$(nvidia-smi -i 1 --query-gpu=memory.free --format=csv,noheader,nounits)" -ge 16384
test ! -e /home/thsxw/mtr_formal_241/cl1138_gpu1/s08/ROWS_S08.json
export CUDA_VISIBLE_DEVICES="$u" CUDA_CACHE_DISABLE=1 OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1
ulimit -c 0
nice -n 19 /mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python -I -B - <<'PY'
import io,random,torch,numpy as np
assert torch.cuda.device_count()==1
torch.cuda.set_per_process_memory_fraction(.008,0)
print(torch.__version__,torch.cuda.get_device_name(0))
class ResumeRefused(Exception):pass
def capture_rng_state(torch, np, generator, cuda_device):
    """Every random source the entry knows of.  torch.cuda is touched only when the trainer's device is cuda."""
    state = {'python': random.getstate(), 'numpy': np.random.get_state(), 'torch': torch.get_rng_state(),
             'loader_generator': generator.get_state()}
    if cuda_device:
        state['cuda'] = torch.cuda.get_rng_state_all()
    return state


def restore_global_rng(state, torch, np, cuda_device):
    """Everything except the loader generator, which is restored earlier (see RESUME_STATE_PLAN.md section 3)."""
    if cuda_device != ('cuda' in state):
        raise ResumeRefused('checkpoint CUDA RNG state does not match the current device')
    random.setstate(state['python'])
    np.random.set_state(state['numpy'])
    torch.set_rng_state(state['torch'])
    if cuda_device:
        torch.cuda.set_rng_state_all(state['cuda'])

seed=20261007
random.seed(seed)
np.random.seed(seed)
torch.manual_seed(seed)
g=torch.Generator().manual_seed(seed)
def draw():
    return (random.random(),float(np.random.random()),torch.rand(8).tolist(),torch.rand(8,generator=g).tolist(),torch.rand(8,device='cuda').cpu().tolist())
def newsc():
    return torch.cuda.amp.GradScaler(init_scale=128.,growth_interval=2)
def step(s):
    p=torch.nn.Parameter(torch.tensor([1.],device='cuda'))
    opt=torch.optim.SGD([p],lr=.25)
    s.scale((p*p).sum()).backward()
    s.step(opt)
    s.update()
    return (p.item(),s.state_dict())
assert not torch.cuda.amp.GradScaler(enabled=False).state_dict()
s=newsc()
draw()
step(s)
r=capture_rng_state(torch,np,g,True)
assert len(r['cuda'])==1
b=io.BytesIO()
torch.save((r,s.state_dict()),b)
a=draw()
ac=step(s)
assert a[-1]!=draw()[-1]
b.seek(0)
r,d=torch.load(b,map_location='cpu',weights_only=False)
g.set_state(r['loader_generator'])
restore_global_rng(r,torch,np,True)
assert torch.equal(r['cuda'][0],torch.cuda.get_rng_state_all()[0])
assert draw()==a
print('PASS exact state CUDA and next Python NumPy Torch loader CUDA draws')
t=newsc()
t.load_state_dict(d)
assert t.state_dict()==d and step(t)==ac and ac[1]['scale']==256.
print('PASS FP32 no active scaler. Separate enabled synthetic GradScaler saved/restored state + next update',d,ac[1])
print('peak reserved bytes',torch.cuda.max_memory_reserved())
PY
date -Is

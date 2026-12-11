"""Actual small CPU feasibility check, not a production donor or experiment result."""
from bootstrap import *
import torch,time
torch.set_num_threads(4);torch.use_deterministic_algorithms(True)
assert torch.__version__=='2.7.1+cpu' and not torch.cuda.is_available()
c=motion_config();p=read(SNAPSHOT/'panel.json');groups=[i['predict_ids'] for i in p['splits']['0']['inner']]
ids=sorted(groups[2]+groups[3]);assert len(ids)==40
start=time.time();bundle=fit(ASSETS,c,ids,WORKSPACE/'work/nested_smoke/motion.pt','cpu',smoke_updates=3)
forecast=predict(bundle,load_npz(ASSETS/'prepared'/groups[0][0]/'inputs.npz'))
write(HERE/'cpu_probe.json',dict(CPU=True,GPU=False,smoke_only=True,updates=3,training_scenes=40,
    elapsed_seconds=time.time()-start,forecast_shape=list(forecast.shape),not_used_for_step_selection=True))
print('CPU_NESTED_FRONTEND_PROBE_COMPLETE',time.time()-start)

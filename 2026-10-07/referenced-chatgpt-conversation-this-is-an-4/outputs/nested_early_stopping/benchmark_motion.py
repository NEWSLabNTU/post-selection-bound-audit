from bootstrap import *
import torch,time,argparse
a=argparse.ArgumentParser();a.add_argument('--threads',type=int,default=1);args=a.parse_args()
torch.set_num_threads(args.threads);torch.use_deterministic_algorithms(True)
c=motion_config();p=read(SNAPSHOT/'panel.json');groups=[i['predict_ids'] for i in p['splits']['0']['inner']]
ids=sorted(groups[2]+groups[3]);start=time.time()
m=fit(ASSETS,c,ids,WORKSPACE/'work/nested_smoke'/('t'+str(args.threads)+'_u20.pt'),'cpu',smoke_updates=20)
print('MOTION_CPU_20_UPDATES_SECONDS',args.threads,time.time()-start,flush=True)

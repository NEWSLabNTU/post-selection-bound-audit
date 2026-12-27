"""PC-only synthetic tensors and exact source functions. No real host, weights or calibration inputs."""
from pathlib import Path
import sys,ast,hashlib,types,io,json
import torch,numpy as np
from torch.nn import functional as F
from types import SimpleNamespace as NS
w=Path(__file__).resolve().parent
sys.path.insert(0,str(w))
import instrument as it,targetrow as tr,session30 as s
torch.set_num_threads(1)
source=(w.parents[3]/'cl649_three_model_tech_survey/repos/UniTraj/unitraj/models/mtr/MTR.py').read_text()
assert hashlib.sha256(source.encode()).hexdigest()=='9860bcbbf344d173a0f8ec3d7e8bb9f3455620720c728d28c31901a69514084b'
for f in ast.walk(ast.parse(source)):
 if isinstance(f,ast.FunctionDef) and f.name in ('apply_local_attn','apply_dynamic_map_collection'):
  exec(compile(ast.Module(body=[f],type_ignores=[]),'mtr','exec'))
def get_batch_offsets(batch_idxs,bs):
 return torch.arange(bs+1)*8
knn_utils=NS(knn_batch_mlogk=lambda x,y,b,o,k:torch.arange(k)[None].repeat(len(x),1))
position_encoding_utils=NS(gen_sineembed_for_position=lambda x,hidden_dim:x)
class L(torch.nn.Module):
 def forward(self,src,**kw):return src+0.125
class Enc(torch.nn.Module):
 apply_local_attn=apply_local_attn
 use_local_attn=True
 self_attn_layers=torch.nn.ModuleList([L() for i in range(6)])
class Dec(torch.nn.Module):
 apply_dynamic_map_collection=apply_dynamic_map_collection
class Adapter:
 model=NS(context_encoder=Enc(),motion_decoder=Dec(),training=False)
 def forward(self,agents,arrays,meta):
  n=len(agents['obj_trajs'])
  self.model.context_encoder.apply_local_attn(torch.zeros(n,8,2),torch.ones(n,8,dtype=torch.bool),torch.zeros(n,8,3),7)
  d=self.model.motion_decoder
  pos=torch.zeros(n,768,3);pos[:,:,0]=torch.arange(768)
  mask=torch.ones(n,768,dtype=torch.bool)
  base=None;pred=[];way=torch.zeros(n,64,1,2)
  for i in range(6):
   idx,base=d.apply_dynamic_map_collection(pos,mask,way,[0,0],64,base_map_idxs=base)
   u=torch.zeros(n,64,30,2)
   if i==0:u[:,:,:,0]=500.25 if n>1 else 501.25
   elif i==1:u[:,:,:,0]=(idx.max(-1).values.float()-564)[:,:,None]*0.01
   else:u=way.clone()
   pred.append((torch.zeros(n,64),u))
   way=u
  d.forward_ret_dict={'pred_list':pred}
  return values(n,n==1 and float(u[0,0,0,0])>0)
def values(n,cert):
 x=np.zeros((n,64,30,2),np.float32)
 if cert:x[:,:,:,0]=np.float32(.01)
 return dict(traj=x,probs=np.full((n,64),1/64,np.float32),kept_ids=np.tile(np.arange(6,dtype='<i8'),(n,1)),kept_traj=x[:,:6].copy(),top1=np.zeros(n,'<i2'))
def output(n,cert=False):
 v=values(n,cert)
 side=dict(post_ids=[[1]]*n,tensor_sha256=['a']*n)
 f=io.BytesIO()
 np.savez(f,**v,side_json=np.frombuffer(json.dumps(side).encode(),np.uint8),a_type=np.zeros(n,'i1'),o_slot=np.zeros(n,'<i2'),i_index=np.zeros(n,'<i4'))
 return tr.row(f.getvalue(),n,n-1)
e=NS(AGENT_FIELDS=['obj_trajs'],A_S0=0,A_REP=2,A_DEL=1)
e.editor=NS(enumerate_actions=lambda a,b:[(0,0,0)]*4,build_actions=lambda base,c,chunk:{k:np.stack([v]*len(chunk)) for k,v in base.items()},check_identity=lambda *args:[1],arrays_equal=np.array_equal,tensor_digest=lambda *args:'a')
phases=[]
args=(NS(entry=e),Adapter(),dict(s0_obj_trajs=np.zeros((1,2)),cand_obj_trajs=np.ones((1,2))),dict(slot_ids=[1],cand_ids=[],target_id=1),0,4,3,dict(mode=0,frame=0,key=[0,0,0]))
z=tr.one(*args,[output(4),output(4,True)],phases.append)
assert phases==['formal','certificate','clamp'] and z['first_effective']==z['clamp_layer']==1 and z['clamped_peak_mm']==0
print('exact source KNN caller and dynamic map collection, synthetic torch CPU, target NPZ, first effective fork and one clamp passed')
phases=[]
bad=output(4,True);bad[0]['probs'][:]=0
try:tr.one(*args,[output(4),bad],phases.append)
except ValueError as ex:assert str(ex)=='stored reproduction' and phases==['formal','certificate']
else:raise AssertionError('unexpected reproduction')
print('target probability byte difference stopped before intervention')

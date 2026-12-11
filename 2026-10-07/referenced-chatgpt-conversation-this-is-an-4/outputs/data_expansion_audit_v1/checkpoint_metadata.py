"""Checkpoint metadata only in source-isolated CPU processes; no model forward."""
import os,sys,json,re,hashlib
from pathlib import Path
os.environ['CUDA_VISIBLE_DEVICES']=''
ROOT=Path(__file__).absolute().parent
def main(name):
 tm=json.loads((ROOT.parent/'selector_generalization_v4/teacher_manifest.json').read_text());spec=tm['specs'][name];sys.path.insert(0,spec['project_root'])
 import torch
 saved=torch.load(spec['checkpoint'],map_location='cpu',weights_only=False);hp=saved.get('hyper_parameters',{});cfg=hp.get('config');instance=vars(cfg) if hasattr(cfg,'__dict__') else cfg if isinstance(cfg,dict) else {};fields={}
 for k in sorted(set(instance)|set(dir(cfg))):
  if not re.search('data|cache|split|seed|vae|stat|epoch|agent',str(k),re.I) or re.search('password|secret|api_key',str(k),re.I):continue
  try:v=getattr(cfg,k) if not isinstance(cfg,dict) else cfg[k]
  except (AttributeError,KeyError):continue
  if isinstance(v,(str,int,float,bool,type(None))):fields[k]=dict(value=v,serialized_instance_field=k in instance,current_class_default_not_historical_evidence=k not in instance)
 out=dict(model=name,checkpoint=spec['checkpoint'],checkpoint_sha256=spec['checkpoint_sha256'],keys=sorted(saved),epoch=saved.get('epoch'),global_step=saved.get('global_step'),hyperparameter_keys=sorted(hp),config_fields=fields,controlled_training=saved.get('controlled_training'),model_forward=False,GPU_used=False,complete_train_recording_manifest_present=any(k in saved for k in ['train_recordings','training_manifest','dataset_manifest','training_data_sha256']))
 (ROOT/f'{name}_CHECKPOINT_METADATA.json').write_text(json.dumps(out,indent=2));print(name,'METADATA_ONLY',out['epoch'],out['global_step'],out['complete_train_recording_manifest_present'])
if __name__=='__main__':main(sys.argv[1])

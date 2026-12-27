set -euo pipefail
export PYTHONDONTWRITEBYTECODE=1 CUDA_VISIBLE_DEVICES='' OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1
/mnt/disk1/thsxw/unitraj_av2_v1/env/miniforge3/envs/convert_nuplan/bin/python -I -B -u - <<'PY'
import json,pathlib,hashlib,inspect
from scenarionet.common_utils import read_dataset_summary
from metadrive.scenario import utils as sd_utils
root=pathlib.Path('/mnt/disk1/thsxw/unitraj_av2_v1/data/scenarionet/task_D_dev_anchors_2026-10-23_v1')
p=root/'dataset_summary.pkl'
b=p.read_bytes();digest=hashlib.sha256(b).hexdigest()
assert digest=='b8ade8236e6eedce147637ab1aafb3437bf483c8e02cfffb88fee4c816d7fac2'
source=inspect.getsource(sd_utils.read_dataset_summary)
print(json.dumps({'kind':'summary_reader_code','module_path':sd_utils.__file__,'module_sha256':hashlib.sha256(pathlib.Path(sd_utils.__file__).read_bytes()).hexdigest(),'function':source}),flush=True)
# This is the existing separate metadata reader, not read_scenario. Its return
# value is projected to the named scene's original ordered object-summary KEYS.
# No trajectory or numerical movement/valid-length summary value is projected.
assert 'read_scenario(' not in source
kwargs={}
sig=inspect.signature(sd_utils.read_dataset_summary)
if 'check_file_existence' in sig.parameters:kwargs['check_file_existence']=False
summary,scenario_ids,mapping=sd_utils.read_dataset_summary(str(root),**kwargs)
name='sd_nuplan_v1.1_d82968fd52805109.pkl'
selected=summary[name]
assert selected['scenario_id']=='d82968fd52805109'
assert selected['sdc_id']=='ego'
keys=list(selected['object_summary'].keys())
assert len(keys)==len(set(keys)) and 'ego' in keys
print(json.dumps({'kind':'original_source_order','source':str(p),'source_sha256':digest,'scene_member':name,
 'scenario_id':selected['scenario_id'],'sdc_id':selected['sdc_id'],'mapping':mapping[name],
 'ordered_object_ids':keys,'metadata_record':'metadata.object_summary dictionary key iteration',
 'numeric_summary_values_projected':False,'scene_opened':False,
 'producer_link':'SD.update_summaries iterates scenario tracks.items() into object_summary; production entry serializes metadata to dataset_summary.pkl without key sorting.'}),flush=True)
PY

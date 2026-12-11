set -eu
export CUDA_VISIBLE_DEVICES= PYTHONDONTWRITEBYTECODE=1 OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1
cd /home/thsxw/ndpnet_densetnt_evalprep_20261203
/home/thsxw/cl820/cl823/venv/bin/python -B - <<'PY'
import copy,gzip,json
from pathlib import Path
from google.protobuf import descriptor_pb2,descriptor_pool,message_factory
from registered_pool import validate_pool
b=Path('/mnt/renegade/thsxw/ndpnet_densetnt_evalprep_20261203/recovery_v1/native_v1')
row=next(r for r in map(json.loads,(b/'windows.jsonl').read_text().splitlines()) if r['window_id']=='c9584e07f386939f')
ref=next(r for r in map(json.loads,Path('indexes/stage0/windows.jsonl').read_text().splitlines()) if r['scenario_id']==row['window_id'])
pool=descriptor_pool.DescriptorPool()
for d in descriptor_pb2.FileDescriptorSet.FromString(Path('scenario_descriptor_set.pb').read_bytes()).file:pool.Add(d)
cls=message_factory.GetMessageClass(pool.FindMessageTypeByName('waymo.open_dataset.Scenario'))
scene=cls.FromString(gzip.decompress((b/row['payload']).read_bytes()))
d=validate_pool(scene,row,ref);assert len(d['changed_slots'])==37
print('POSITIVE expected=37 observed='+str(len(d['changed_slots'])))
for case in ('wrong_slot','duplicate','changed_eligibility','non_tie_displacement'):
    rr=copy.deepcopy(row);ff=copy.deepcopy(ref);ss=cls();ss.CopyFrom(scene)
    if case=='wrong_slot':rr['roster'][1],rr['roster'][2]=rr['roster'][2],rr['roster'][1]
    if case=='duplicate':rr['outside'][0]=rr['roster'][1]
    if case=='changed_eligibility':
        track=next(t for t in ss.tracks if t.id==3213)
        for state in track.states:state.valid=False
    if case=='non_tie_displacement':
        next(t for t in ff['outside'] if int(t['track_id'])==3213)['sorting_distance']=9999999999.0
    try:validate_pool(ss,rr,ff)
    except AssertionError:print('NEGATIVE',case,'expected=reject observed=reject')
    else:raise AssertionError(case+' was accepted')
PY

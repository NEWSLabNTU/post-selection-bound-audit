set -euo pipefail
export PYTHONDONTWRITEBYTECODE=1 CUDA_VISIBLE_DEVICES='' OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 NUPLAN_DATA_STORE=local NUPLAN_CACHE_FROM_S3=false
/mnt/disk1/thsxw/unitraj_av2_v1/env/miniforge3/envs/convert_nuplan/bin/python -I -B -u - <<'PY'
import json,pathlib,hashlib,sys,os,traceback
import numpy as np
BASE=pathlib.Path('/mnt/disk1/thsxw/unitraj_av2_v1')
REG=BASE/'runtime/task_D_dev_conversion_2026-10-23_v1/lists/dev2915.cbound.json'
b=REG.read_bytes();assert hashlib.sha256(b).hexdigest()=='7ac982fa92afaf9b44642db754195a5a588f55d3080c478a6ba029c729e24e9d'
rows=json.loads(b)
if not isinstance(rows,list):rows=next(rows[k] for k in ('rows','anchors','entries','candidates') if k in rows)
row,=[r for r in rows if r['recording_id']=='2021.05.13.17.53.42_veh-35' and int(r['actual_anchor_timestamp_us'])==1620928605001142]
DB=BASE/'data/extracted/nuplan_v1.1_split_v2'/row['member_path']
MAPROOT=BASE/'data/raw/nuplan/maps/extracted/nuplan-maps-v1.0'
start,anchor=int(row['start_timestamp_us']),int(row['actual_anchor_timestamp_us'])

def plain(v):
 if isinstance(v,np.ndarray):return v.tolist()
 if isinstance(v,np.generic):return v.item()
 raise TypeError(type(v).__name__)

def emit(kind,**data):
 print(json.dumps(dict(kind=kind,**data),default=plain,allow_nan=False,separators=(',',':')),flush=True)

from nuplan.database.nuplan_db import nuplan_scenario_queries as q
from nuplan.database.nuplan_db.nuplan_db_utils import get_lidarpc_sensor_data
from scenarionet.converter.nuplan import utils as converter
from scenarionet.converter.nuplan.type import get_traffic_obj_type
from nuplan.database.maps_db.gpkg_mapsdb import GPKGMapsDB,MAP_DIMENSIONS,MAX_ATTEMPTS,SECONDS_BETWEEN_ATTEMPTS
from nuplan.database.common.blob_store.local_store import LocalStore
from nuplan.common.maps.nuplan_map.nuplan_map import NuPlanMap
from scenarionet.converter.nuplan.block_utils.route_utils import route_roadblock_correction
modules=[converter,q,sys.modules[GPKGMapsDB.__module__],sys.modules[LocalStore.__module__],sys.modules[NuPlanMap.__module__],sys.modules[route_roadblock_correction.__module__]]
bindings=[]
for module in modules:
 p=pathlib.Path(module.__file__);raw=p.read_bytes();bindings.append({'module':module.__name__,'path':str(p),'sha256':hashlib.sha256(raw).hexdigest()})
assert bindings[0]['sha256']=='70a31a49dca460b87e514d072f545e37924fb84319dad19d43026009d9ffe11e'
assert bindings[2]['sha256']=='f8e200475596b4a4c7ba7a5ada9bf8a26d99024bf1817bb5a86d3d07d82f70e1'
emit('loaded_sources',sources=bindings,python=sys.executable)

# These are the existing SDK's bounded sampler and token-selective state readers.
# The end bound is the actual anchor, not the registered episode's future end.
tokens=list(q.get_sampled_sensor_tokens_in_time_window_from_db(str(DB),get_lidarpc_sensor_data(),start,anchor,2))
timestamps=[int(q.get_sensor_data_token_timestamp_from_db(str(DB),get_lidarpc_sensor_data(),t)) for t in tokens]
assert len(tokens)==21 and timestamps[0]==start and timestamps[-1]==anchor
assert tokens[0]==row['start_token'] and tokens[-1]==row['actual_anchor_token']
assert all(start<=t<=anchor for t in timestamps) and all(a<b for a,b in zip(timestamps,timestamps[1:]))
egos=[q.get_ego_state_for_lidarpc_token_from_db(str(DB),t) for t in tokens]
center=np.asarray([egos[0].waypoint.x,egos[0].waypoint.y])
frames=[]
for i,(token,ts,ego) in enumerate(zip(tokens,timestamps,egos)):
 objects=[]
 for j,obj in enumerate(q.get_tracked_objects_for_lidarpc_token_from_db(str(DB),token)):
  state=converter.parse_object_state(obj,center)
  objects.append(dict(enumeration_index=j,object_id=obj.track_token,observation_timestamp_us=int(obj.metadata.timestamp_us),
       nuplan_type=int(obj.tracked_object_type),converted_type=get_traffic_obj_type(obj.tracked_object_type),
       absolute_center=[obj.center.x,obj.center.y,obj.center.heading],state=state))
  assert int(obj.metadata.timestamp_us)==ts<=anchor
 frames.append(dict(frame_index=i,timestamp_us=ts,lidarpc_token=token,
       ego=dict(object_id='ego',absolute_waypoint=[ego.waypoint.x,ego.waypoint.y,ego.waypoint.heading],
                absolute_rear_axle=[ego.rear_axle.x,ego.rear_axle.y,ego.rear_axle.heading],
                state=converter.parse_ego_vehicle_state(ego,center)),objects=objects))
positions=np.asarray([[e.waypoint.x,e.waypoint.y] for e in egos]);dt=np.diff(timestamps)/1e6
velocity=np.zeros_like(positions);velocity[1:]=np.diff(positions,axis=0)/dt[:,None];velocity[0]=velocity[1]
for frame,v in zip(frames,velocity):frame['ego']['converted_backward_velocity']=v
emit('history',registered_row=row,db_path=str(DB),sampling=dict(start_us=start,end_inclusive_us=anchor,subsample_step=2,
     original_sampling_phase=True,actual_timestamp_gaps_us=np.diff(timestamps)),
     scene_center=center,anchor_pose=frames[-1]['ego']['absolute_waypoint'],frames=frames,
     frame_convention='right-handed; scene translation by frame-zero ego waypoint; no scene rotation; z=0 in converted tracks',
     order_status='Per-frame DB enumeration retained; not the original serialized tracks order',
     ego_velocity='V3 backward difference of actual waypoint positions/timestamps; frame 0 copies frame 1')

# Initialize only the already-present local map store fields. The SDK constructor
# otherwise eagerly opens all four cities and ensures a directory. Map operations
# below are unchanged existing SDK methods and the original converter function.
# This object lives only in this process; no SDK file or system setting changes.
meta_path=MAPROOT/'nuplan-maps-v1.0.json';metadata=json.loads(meta_path.read_bytes())
name=row['map_version'];gpkg=MAPROOT/name/metadata[name]['version']/'map.gpkg'
assert gpkg.is_file()
maps=GPKGMapsDB.__new__(GPKGMapsDB)
maps._map_version='nuplan-maps-v1.0';maps._map_root=str(MAPROOT)
maps._blob_store=LocalStore(str(MAPROOT));maps._metadata=metadata
maps._map_dimensions=MAP_DIMENSIONS;maps._max_attempts=MAX_ATTEMPTS;maps._seconds_between_attempts=SECONDS_BETWEEN_ATTEMPTS
maps._map_lock_dir=str(MAPROOT/'.maplocks')
api=NuPlanMap(maps,name)
route=q.get_roadblock_ids_for_lidarpc_token_from_db(str(DB),tokens[0])
assert route is not None
route_before=list(route);correction_error=None
try:route=route_roadblock_correction(egos[0],api,route)
except Exception as e:correction_error=repr(e)
features=converter.extract_map_features(api,center,route)
emit('static_map',map_root=str(MAPROOT),map_version='nuplan-maps-v1.0',map_name=name,location_version=metadata[name]['version'],
     gpkg_path=str(gpkg),gpkg_bytes=gpkg.stat().st_size,metadata_sha256=hashlib.sha256(meta_path.read_bytes()).hexdigest(),
     scene_center=center,query_radius_m=500,route_roadblock_ids_before=route_before,route_roadblock_ids=route,
     route_correction_error=correction_error,features=features,feature_order=list(features),
     complete_pre_model_extraction=True,method='Existing converter.extract_map_features with original frame-zero center and radius default; no model clipping')

# Metadata search is separate from historical state enumeration.
runtime=BASE/'runtime/task_D_dev_conversion_2026-10-23_v1'
p=runtime/'reports/dev_final_reconciliation.json'
if p.is_file():
 raw=p.read_bytes();d=json.loads(raw)
 emit('conversion_reconciliation',path=str(p),sha256=hashlib.sha256(raw).hexdigest(),data=d)
for name in ('dev.stdout.log','dev.stderr.log'):
 p=runtime/'logs'/name
 with p.open('rb') as f:
  head=f.read(6000);f.seek(max(0,p.stat().st_size-6000));tail=f.read(6000)
 emit('conversion_log_edges',path=str(p),bytes=p.stat().st_size,head=head.decode(errors='replace'),tail=tail.decode(errors='replace'))
PY

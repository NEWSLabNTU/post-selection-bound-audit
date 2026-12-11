import os,sys,json,sqlite3
from pathlib import Path
sys.dont_write_bytecode=True
N=Path('/root/autodl-tmp/autobot_data_check_v1');P=Path('/root/autodl-tmp/autobot_prepare_v1');R=Path('/root/autodl-tmp/autobot_cert_v1/repos/nuplan-devkit');RAW=(P/'raw/nuplan-v1.1/mini').resolve()
from nuplan.planning.scenario_builder.nuplan_db.nuplan_scenario import NuPlanScenario
from nuplan.planning.scenario_builder.nuplan_db.nuplan_scenario_utils import ScenarioExtractionInfo
from nuplan.common.actor_state.vehicle_parameters import get_pacifica_parameters
files=json.loads((P/'manifests/FILES.json').read_text())['files'];allow={Path(x['relative_path']).name for x in files if x['kind']=='mini_db'};deny=set(json.loads((P/'source/id_lists.json').read_text())['sealed20']);native=sqlite3.connect
def ro(path,*a,**kw):
 q=Path(str(path).removeprefix('file:').split('?')[0]).resolve();assert q.parent==RAW and q.name in allow and not any(q.name.startswith(x) for x in deny);kw.pop('uri',None);return native(q.as_uri()+'?mode=ro&immutable=1',*a,uri=True,**kw)
sqlite3.connect=ro
bad=json.loads((N/'item1/failure_timestamp_causes.json').read_text());t={x['anchor_token'] for x in bad};w=[x for x in json.loads((P/'manifests/TRAIN_CANDIDATES.json').read_text())['windows'] if x['anchor_token'] in t];out=[]
for x in w:
 sc=NuPlanScenario(data_root=str(RAW),log_file_load_path=str(RAW/x['db']),initial_lidar_token=x['initial_token'],initial_lidar_timestamp=x['initial_timestamp_us'],scenario_type='unknown',map_root=str(P/'raw/maps'),map_version='nuplan-maps-v1.0',map_name=x['map_name'],scenario_extraction_info=ScenarioExtractionInfo('unknown',5.1,0.,.5),ego_vehicle_parameters=get_pacifica_parameters())
 tok=list(sc._lidarpc_tokens);ts=[int(sc.get_time_point(j).time_us) for j in range(min(51,len(tok)))];diff=[dict(frame=j,expected_token=x['expected_tokens'][j],actual_token=tok[j],delta_us=ts[j]-x['expected_timestamps_us'][j],actual_target_delta_us=ts[j]-(x['grid_timestamp_us']+(j-20)*100000)) for j in range(min(51,len(tok))) if tok[j]!=x['expected_tokens'][j] or ts[j]!=x['expected_timestamps_us'][j]]
 out.append(dict(anchor_token=x['anchor_token'],vehicle_day=x['vehicle_day'],db=x['db'],frames_available=len(tok),differences=diff))
(N/'item1/failure_frame_differences.json').write_text(json.dumps(out,indent=1));print('FAILURE_DETAIL',len(out),'first',out[0] if out else None)
evidence=[]
for rel in ['nuplan/planning/scenario_builder/nuplan_db/nuplan_scenario.py','nuplan/planning/scenario_builder/nuplan_db/nuplan_scenario_utils.py','nuplan/database/nuplan_db/nuplan_scenario_queries.py']:
 lines=(R/rel).read_text().splitlines()
 for i,line in enumerate(lines):
  if any(k in line for k in ['def get_sampled_lidarpc_tokens','def extract_sensor_tokens','def _lidarpc_tokens','subsample_interval','subsample_ratio','ROW_NUMBER()']):
   evidence.append(dict(file=str(R/rel),line=i+1,excerpt='\n'.join(lines[max(0,i-2):min(len(lines),i+25)])))
(N/'item1/time_sampling_code.json').write_text(json.dumps(evidence,indent=1));print('SAMPLING_CODE_EVIDENCE',len(evidence))

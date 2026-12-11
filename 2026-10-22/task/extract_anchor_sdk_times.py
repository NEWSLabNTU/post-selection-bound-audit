#!/usr/bin/env python3
import argparse,json,pathlib,hashlib
from nuplan.planning.scenario_builder.nuplan_db.nuplan_scenario import NuPlanScenario
from nuplan.planning.scenario_builder.nuplan_db.nuplan_scenario_utils import ScenarioExtractionInfo
from nuplan.common.actor_state.vehicle_parameters import get_pacifica_parameters
ap=argparse.ArgumentParser();ap.add_argument('--manifest',type=pathlib.Path);ap.add_argument('--dbroot',type=pathlib.Path);ap.add_argument('--map-root',type=pathlib.Path);ap.add_argument('--out',type=pathlib.Path);a=ap.parse_args();m=json.loads(a.manifest.read_text());rows=[]
for rec in m['recordings']:
 r=rec['overlap_selection'];db=(a.dbroot/r['member_path']).resolve();dur=(int(r['end_timestamp_us'])-int(r['start_timestamp_us'])+1)/1e6;info=ScenarioExtractionInfo('anchor_81_trial',dur,0.0,0.5);s=NuPlanScenario('/',str(db),r['start_token'],int(r['start_timestamp_us']),'anchor_81_trial',str(a.map_root),'nuplan-maps-v1.0',r['map_version'],info,get_pacifica_parameters());ts=[int(s.get_time_point(i).time_us) for i in range(s.get_number_of_iterations())];ident=f"{rec['recording_id']}__overlap__{r['actual_anchor_timestamp_us']}";rows.append({'identity':ident,'timestamps_us':ts})
a.out.write_text(json.dumps({'rows':rows},indent=2,sort_keys=True)+'\n');print(len(rows))

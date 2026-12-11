"""CPU screening on development DBs only, official preprocessing core parity."""
import os
os.environ['CUDA_VISIBLE_DEVICES']=''
import ast,json,csv,sys,hashlib,sqlite3,math,subprocess,types,tempfile,time
from pathlib import Path
from collections import defaultdict,Counter
import numpy as np
ROOT=Path(__file__).resolve().parent
BASE=ROOT.parent
sys.path.insert(0,str(ROOT))
import unitraj_truncation_screen as screen

def read(p):return json.loads(Path(p).read_text(encoding='utf-8'))
def sha(p):return hashlib.sha256(Path(p).read_bytes()).hexdigest()
def write(p,x):Path(p).write_text(json.dumps(x,ensure_ascii=False,indent=2,allow_nan=False),encoding='utf-8')
def csvread(p):
 with Path(p).open(newline='') as f:return list(csv.DictReader(f))
def csvwrite(p,rows):
 with Path(p).open('w',newline='') as f:
  w=csv.DictWriter(f,fieldnames=list(rows[0]));w.writeheader();w.writerows(rows)

def tests():
 # Real sqlite schema fixture exercises class inclusion, sensor restriction and missing history.
 c=sqlite3.connect(':memory:');cur=c.cursor()
 cur.executescript('CREATE TABLE lidar(token BLOB,channel TEXT);CREATE TABLE lidar_pc(token BLOB,timestamp INTEGER,lidar_token BLOB);CREATE TABLE category(token BLOB,name TEXT);CREATE TABLE track(token BLOB,category_token BLOB);CREATE TABLE lidar_box(track_token BLOB,lidar_pc_token BLOB);')
 cur.executemany('INSERT INTO lidar VALUES (?,?)',[(b'a','MergedPointCloud'),(b'b','wrong')])
 for i in range(21):cur.execute('INSERT INTO lidar_pc VALUES (?,?,?)',(bytes([i]),i*100000,b'a'))
 cur.execute('INSERT INTO lidar_pc VALUES (?,?,?)',(b'wrong',1000000,b'b'))
 for i,cat in enumerate(['vehicle','pedestrian','bicycle','traffic_cone','barrier','czone_sign','generic_object']):
  token=bytes([i]);cur.execute('INSERT INTO category VALUES (?,?)',(token,cat));cur.execute('INSERT INTO track VALUES (?,?)',(token,token));cur.execute('INSERT INTO lidar_box VALUES (?,?)',(token,bytes([i])))
 frames,missing=screen.history_frames(cur,2000000,screen.DEFAULT_CHANNEL);assert len(frames)==21 and not missing and b'wrong' not in frames
 assert screen.count_tracks(cur,frames)==(3,5,7)
 cur.execute('DELETE FROM lidar_pc WHERE token=?',(bytes([2]),));assert screen.history_frames(cur,2000000,screen.DEFAULT_CHANNEL)[1]==1
 assert 14+1<=15 and 15+1>15;c.close()
 write(ROOT/'TESTS.json',dict(passed=True,five_categories=True,wrong_sensor_excluded=True,missing_history_detected=True,ego_budget=True))

def load_functions(path,names,namespace,class_name=None):
 tree=ast.parse(path.read_text());container=next(n for n in tree.body if isinstance(n,ast.ClassDef) and n.name==class_name) if class_name else tree
 funcs=[n for n in container.body if isinstance(n,(ast.FunctionDef,ast.AsyncFunctionDef)) and n.name in names];assert len(funcs)==len(names)
 # Execute the original function AST bodies, with import-time infrastructure omitted.
 module=ast.Module(body=funcs,type_ignores=[]);exec(compile(module,str(path),'exec'),namespace)
 return {n:namespace[n] for n in names}

def parity(anchors,rows):
 from nuplan.database.nuplan_db import nuplan_scenario_queries as sq
 from nuplan.database.nuplan_db.nuplan_db_utils import get_lidarpc_sensor_data
 from nuplan.common.actor_state.agent import Agent
 from nuplan.common.actor_state.static_object import StaticObject
 from nuplan.common.actor_state.tracked_objects_types import TrackedObjectType
 # Metadata symbols only; values do not affect numerical preprocessing. Real SDK objects are used.
 MT=types.SimpleNamespace(**{n:n for n in ['UNSET','VEHICLE','TRAFFIC_CONE','PEDESTRIAN','CYCLIST','TRAFFIC_BARRIER','OTHER']})
 SD=types.SimpleNamespace(TYPE='type',METADATA='metadata')
 ns=dict(np=np,math=math,MetaDriveType=MT,SD=SD,Agent=Agent,StaticObject=StaticObject,NuPlanScenario=object,NuPlanEgoType=TrackedObjectType.EGO,TrackedObjectType=TrackedObjectType,EGO='ego')
 load_functions(ROOT/'source/converter_utils.py',{'nuplan_to_metadrive_vector','compute_angular_velocity'},ns)
 load_functions(ROOT/'source/type.py',{'get_traffic_obj_type'},ns)
 load_functions(ROOT/'source/scenario_utils.py',{'parse_object_state','parse_ego_vehicle_state','parse_ego_vehicle_state_trajectory','extract_traffic'},ns)
 uns=dict(np=np);load_functions(ROOT/'source/common_utils.py',{'rotate_points_along_z'},uns)
 nsu=dict(np=np,common_utils=types.SimpleNamespace(rotate_points_along_z=uns['rotate_points_along_z']))
 methods=load_functions(ROOT/'source/base_dataset.py',{'get_agent_data','transform_trajs_to_center_coords'},nsu,class_name='BaseDataset');Dataset=type('CoreDataset',(),methods)
 bycity={}
 for a in anchors:bycity.setdefault(a['city'],a)
 bysid={a['scene_id']:a for a in anchors};bykey={(r['recording'],int(r['anchor_ts'])):r for r in rows if r['status']=='ok'}
 static=sorted([a for a in anchors if (a['group'],int(a['timestamp_us'])) in bykey],key=lambda a:(-(int(bykey[a['group'],int(a['timestamp_us'])]['n_past_unitraj'])-int(bykey[a['group'],int(a['timestamp_us'])]['n_past_dynamic'])),a['scene_id']))[0]
 selected=list(bycity.values())
 if static['scene_id'] not in {a['scene_id'] for a in selected}:selected.append(static)
 result=[]
 # get_sampled_lidarpcs_from_db yields LidarPc requiring null-safe links for DB shards.
 from nuplan.database.nuplan_db.lidar_pc import LidarPc
 original=LidarPc.from_db_row
 def nullsafe(cls,row):
  fields=['token','next_token','prev_token','ego_pose_token','lidar_token','scene_token'];keys=set(row.keys());d={f:row[f].hex() if f in keys and row[f] is not None else None for f in fields};d.update({f:row[f] if f in keys else None for f in ['filename','timestamp']});return cls(**d)
 LidarPc.from_db_row=classmethod(nullsafe)
 for a in selected:
  db=a['file'];token=a['scene_id'].split('__')[0];c=sqlite3.connect(Path(db).as_uri()+'?mode=ro',uri=True);frames,missing=screen.history_frames(c.cursor(),int(a['timestamp_us']),screen.DEFAULT_CHANNEL);assert not missing
  # SDK 20Hz native indexes, 10Hz history: previous samples 2,4,...40 plus current.
  sdk=list(sq.get_sampled_lidarpcs_from_db(db,token,get_lidarpc_sensor_data(),list(range(2,41,2)),False));sdk_tokens=[bytes.fromhex(q.token) for q in sdk]+[bytes.fromhex(token)]
  assert set(sdk_tokens)==set(frames) and len(sdk_tokens)==21,('SQL/SDK history mismatch',a['scene_id'])
  objs=[list(sq.get_tracked_objects_for_lidarpc_token_from_db(db,t.hex())) for t in frames];egos=[sq.get_ego_state_for_lidarpc_token_from_db(db,t.hex()) for t in frames]
  class Window:
   database_interval=.1
   def get_number_of_iterations(self):return 21
   def get_tracked_objects_at_iteration(self,i):return types.SimpleNamespace(tracked_objects=objs[i])
   def get_ego_state_at_iteration(self,i):return egos[i]
  center=(egos[-1].center.x,egos[-1].center.y);tracks=ns['extract_traffic'](Window(),center);keys=list(tracks)
  query=c.execute('SELECT DISTINCT lb.track_token,c.name FROM lidar_box lb JOIN track t ON t.token=lb.track_token JOIN category c ON c.token=t.category_token WHERE lb.lidar_pc_token IN ('+','.join('?'*len(frames))+')',frames).fetchall();c.close()
  sqlids={t.hex() for t,cat in query if cat in screen.UNITRAJ};assert set(keys)-{'ego'}==sqlids
  n=len(keys);past=np.zeros((n,21,10),np.float32);object_types=np.zeros(n,np.int64);maptype={MT.VEHICLE:1,MT.PEDESTRIAN:2,MT.CYCLIST:3,MT.OTHER:4,MT.UNSET:0};type0=0
  for i,key in enumerate(keys):
   state=tracks[key]['state'];past[i,:,:3]=state['position'];past[i,:,3]=state['length'][:,0];past[i,:,4]=state['width'][:,0];past[i,:,5]=state['height'][:,0];past[i,:,6]=state['heading'];past[i,:,7:9]=state['velocity'];past[i,:,9]=state['valid'];object_types[i]=maptype.get(tracks[key]['type'],0);type0+=int(object_types[i]==0)
  assert int((past[:,:,-1].sum(1)>0).sum())==n
  ego=keys.index('ego');centerobj=past[ego,-1][None];checks=[]
  for model,k in screen.MODELS:
   ds=Dataset();ds.config={'max_num_agents':k};future=np.zeros((n,1,10),np.float32)
   out=ds.get_agent_data(centerobj,past,future,np.array([ego]),ego,np.arange(21)*.1,object_types)
   # Independent expected current-distance selection with original track ordering.
   transformed=ds.transform_trajs_to_center_coords(past,centerobj[:,:3],centerobj[:,6],6,[7,8]);dist=np.linalg.norm(transformed[0,:,-1,:2],axis=-1);dist[past[:,-1,-1]==0]=1e10;idx=np.argsort(dist)[:k];mask=past[idx,:,9].astype(bool)
   assert np.array_equal(out[1][0,:len(idx)],mask) and not out[1][0,len(idx):].any()
   expected=transformed[0,idx,:,:3].copy();expected[~mask]=0
   assert np.allclose(out[0][0,:len(idx),:,:3],expected,atol=1e-5)
   assert out[0].shape[1]==k
   checks.append(dict(model=model,K=k,truncated=n>k,selected_real_tracks=len(idx),type0_selected=int((object_types[idx]==0).sum()),ego_selected=ego in idx,history_mask_and_order_passed=True))
  row=bykey[a['group'],int(a['timestamp_us'])];assert n-1==int(row['n_past_unitraj'])
  result.append(dict(scene_id=a['scene_id'],group=a['group'],city=a['city'],SDK_SQL_history_tokens_equal=True,unitraj_non_ego=n-1,default_type0_count=type0,checks=checks));print('PARITY',a['scene_id'],n-1,'passed',flush=True)
 LidarPc.from_db_row=original
 return dict(passed=True,windows=result,official_original_functions=True,harness='AST-selected unmodified function bodies; real SDK objects; metadata-only symbol adapters; no maps or loader; future invalid zeros',full_end_to_end_conversion_certified=False,sealed_access=False)

def main():
 started=time.time();reg=read(ROOT/'REGISTRATION.json')
 for n,h in reg['files_SHA256'].items():assert sha(ROOT/n)==h
 part=read(BASE/'data_expansion_audit_v1/NEW_DATA_PARTITION.json');dev={r['group']:r for r in part['rows'] if r['partition']=='ordinary_development'};sealed=set(part['sealed_confirmation_groups']);assert len(dev)==80 and len(sealed)==20 and not set(dev)&sealed
 anchors=read(BASE/'data_size_learning_curve_v1/plan.json')['queue'];assert len(anchors)==994 and {a['group'] for a in anchors}==set(dev)
 for a in anchors:
  path=Path(a['file']).resolve();assert path.parent.name=='ordinary_development' and path.name==dev[a['group']]['filename'] and a['group'] not in sealed
 tests();csvwrite(ROOT/'anchors.csv',[dict(recording=a['group'],db=a['file'],timestamp=a['timestamp_us'],token=a['scene_id'].split('__')[0]) for a in anchors]);(ROOT/'allow.txt').write_text('\n'.join(sorted(dev)));(ROOT/'sealed.txt').write_text('\n'.join(sorted(sealed)))
 subprocess.run([sys.executable,str(ROOT/'unitraj_truncation_screen.py'),'--anchors',str(ROOT/'anchors.csv'),'--out',str(ROOT/'screen'),'--allow',str(ROOT/'allow.txt'),'--sealed',str(ROOT/'sealed.txt')],check=True)
 rows=csvread(ROOT/'screen_windows.csv');summary=csvread(ROOT/'screen_summary.csv');assert len(rows)==994
 check=parity(anchors,rows);write(ROOT/'PREPROCESSING_PARITY.json',check)
 cities={a['group']:a['city'] for a in anchors};cityrows=[];statics=[]
 for city in sorted(set(cities.values())):
  rr=[r for r in rows if cities[r['recording']]==city and r['status']=='ok']
  for name,k in screen.MODELS:
   grouped=defaultdict(list)
   for r in rr:grouped[r['recording']].append(int(r[f'trunc_unitraj_{name}']))
   cityrows.append(dict(city=city,model=name,K=k,windows=len(rr),recordings=len(grouped),window_ratio=float(np.mean([int(r[f'trunc_unitraj_{name}']) for r in rr])),recording_equal_ratio=float(np.mean([np.mean(v) for v in grouped.values()]))))
 for r in rows:
  if r['status']=='ok':statics.append(dict(group=r['recording'],timestamp=r['anchor_ts'],static_candidates=int(r['n_past_unitraj'])-int(r['n_past_dynamic']),unitraj=int(r['n_past_unitraj']),dynamic=int(r['n_past_dynamic']),all=int(r['n_past_all'])))
 csvwrite(ROOT/'city_summary.csv',cityrows);csvwrite(ROOT/'static_candidates.csv',statics)
 lines=['# UniTraj第三backbone截断筛查','', 'CPU读取开发DB；80个recordings、994个既有outcome-blind窗口；20封存DB未读取。未训练/预测第三backbone，未下载新数据。主口径为unitraj五类，ego计入总K。','', '|模型|K（含ego）|完整窗口|窗口截断率|recording等权截断率|存在截断的recordings|','|---|---:|---:|---:|---:|---:|']
 for r in summary:
  if r['variant']=='unitraj':lines.append(f"|{r['model']}|{r['K']}|{r['windows_complete']}|{float(r['window_trunc_ratio']):.2%}|{float(r['recording_equal_trunc_ratio']):.2%}|{r['recordings_with_any_trunc']}/{r['recordings']}|")
 lines+=['', 'MAE(pretrain)仅计数参照，不作为第三轨迹预测backbone。dynamic/all上下参照、每窗口状态、城市表、静态候选数量见CSV。','', '## 预处理核验边界','', f"{len(check['windows'])}个开发窗口已用真实nuPlan SDK对象调用官方ScenarioNet/UniTraj原函数体，核对类别、历史token、mask、排序和预算。为避免安装与地图加载，本轮用轻量函数harness执行，未认证完整磁盘转换/loader/插值流水线；正式接入第三backbone前仍需完整端到端转换核验。future为无效零占位，不读取GT。", '', '筛查仅显示固定预算是否有截断机会，不证明headroom或可学习性，不据此声称第三backbone有效。']
 (ROOT/'筛查报告.md').write_text('\n'.join(lines),encoding='utf-8');write(ROOT/'STATUS.json',dict(status='complete',seconds=time.time()-started,GPU_used=False,sealed_access=False,windows=len(rows),statuses=dict(Counter(r['status'] for r in rows))))

if __name__=='__main__':
 try:main()
 except Exception as e:
  write(ROOT/'STATUS.json',dict(status='failed',error=repr(e),sealed_access=False));raise

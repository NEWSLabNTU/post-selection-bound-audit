nvidia-smi --query-gpu=index,memory.used --format=csv,noheader
date -Iseconds
C=/home/thsxw/cl131/formal_s20261007
PY=/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python
cat $C/cache_v2.rc; grep -E "Maximum resident|Elapsed|Exit status|signal" $C/cache_v2.time
grep -v "^Warning: object type" $C/cache_v2.log | tail -3
mkdir -p $C/out; cd $C/code
env PYTHONPATH=$C/code $PY -B - <<'PY'
import csv,json
from cl131 import cache_build as CB
C='/home/thsxw/cl131/formal_s20261007/cache_v2'
h,rows=CB.cache_index(C)
out=[]
for w,r in sorted(rows.items()):
    m,_=CB.load_window(C,r)   # verifies meta and npz SHA
    a=m.get('t1_attempts',{})
    out.append({'window_id':w,'vehicle_day':m['vehicle_day'],'recording_id':m['recording_id'],'status':m['status'],
      't1_all':int(bool(m.get('t1')) and all(m['t1'].values())),'t1_centers':m.get('t1_centers',''),
      'ego_failed_fields':'|'.join(a.get('ego',{}).get('t1_failed_fields',[])),'ego_error':a.get('ego',{}).get('error',''),
      'ego_map_multiset_equal':a.get('ego',{}).get('map_polyline_multiset_equal',''),
      'N_w':m['N_w'],'L_w':m['L_w'],'n_occ':m.get('n_occ',''),'pool_cur_invalid':m['pool_cur_invalid'],'cand_cur_invalid':m.get('cand_cur_invalid',''),
      'ego_speed_t0_mps':m.get('ego_speed_t0_mps',''),'ego_hist_path_m':m.get('ego_hist_path_m',''),'ego_hist_valid_frames':m.get('ego_hist_valid_frames','')})
with open('/home/thsxw/cl131/formal_s20261007/out/s3_cache_v2_windows.csv','w',newline='') as f:
    wr=csv.DictWriter(f,fieldnames=list(out[0]),lineterminator='\n'); wr.writeheader(); wr.writerows(out)
print(json.dumps({'header':h,'windows':len(out),'status':{s:sum(1 for x in out if x['status']==s) for s in {x['status'] for x in out}}}))
PY
sha256sum $C/out/s3_cache_v2_windows.csv $C/cache_v2/HEADER.json $C/cache_v2/WINDOWS.jsonl; du -sb $C/cache_v2
echo === end

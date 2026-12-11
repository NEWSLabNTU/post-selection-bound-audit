nvidia-smi
nvidia-smi --query-gpu=index,pci.bus_id,memory.total,memory.used,memory.free --format=csv,noheader
nvidia-smi --query-compute-apps=gpu_bus_id,pid,process_name,used_memory --format=csv,noheader
date -Iseconds
echo "== seed3 runtime"; ls -la /home/thsxw/unitraj_formal/runtime/task_CL129_formal_s20261008 < /dev/null
WD=$(ls -d /home/thsxw/unitraj_formal/runtime/task_CL129_formal_s20261008/*/ | head -1); WD=${WD%/}; echo "WD=$WD"
DD=/home/thsxw/unitraj_formal/code/task_CL129_formal_s20261008; echo "== DD"; ls -la $DD < /dev/null
echo "== processes of seed 3 (by path)"; ps -eo pid,user,lstart,etime,args | grep -F task_CL129_formal_s20261008 | grep -v grep | cut -c1-300 || echo none
echo "== pid 1086080/1086229"; ps -o pid,user,etime,args -p 1086080,1086229 | cut -c1-300 || echo "not running"
echo "== write domain"; ls -la $WD < /dev/null
echo "== job dir"; ls -la $DD/job < /dev/null
for f in $DD/job/terminal.json; do echo "== $f"; cat $f < /dev/null; echo; done
echo "== job.out tail"; tail -n 8 $DD/job/job.out < /dev/null
echo "== job.err size/tail"; wc -c < $DD/job/job.err; tail -n 20 $DD/job/job.err < /dev/null
echo "== logs"; ls -la $DD/logs < /dev/null
for f in $(ls $DD/logs 2>/dev/null | grep -E 'stderr|\.err$'); do echo "== $DD/logs/$f"; wc -c < $DD/logs/$f; tail -n 20 $DD/logs/$f | grep -n -i -E "error|traceback" || echo "no error/traceback in tail"; tail -n 3 $DD/logs/$f; done
echo "== checkpoints"; ls $WD/checkpoints | wc -l; ls $WD/checkpoints | grep -c '\.part$'; ls $WD/checkpoints | head -2; ls $WD/checkpoints | tail -2
echo "== lineage"; L=$WD/RUN_LINEAGE.jsonl; wc -l < $L; sha256sum $L
/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python -I -B - "$L" "$WD/checkpoints" <<'PY'
import json,sys,os
rows=[json.loads(l) for l in open(sys.argv[1])]
kinds={}
for r in rows: kinds[r['kind']]=kinds.get(r['kind'],0)+1
print('kinds',kinds)
ck=[r for r in rows if r['kind']=='checkpoint_complete']
ok=True; prev=None
for i,r in enumerate(ck):
    if r['epoch']!=i+1: ok=False; print('epoch gap at',i,r['epoch'])
    if i==0:
        if r.get('prev_same_branch') is not None: ok=False; print('first has prev')
    else:
        p=r['prev_same_branch']
        if not p or p['checkpoint_sha256']!=prev['checkpoint_sha256'] or p['epoch']!=prev['epoch']: ok=False; print('chain break at',r['epoch'])
    if not os.path.exists(r['checkpoint_path']): ok=False; print('missing file',r['checkpoint_path'])
    prev=r
print('chain_ok',ok,'n_ckpt',len(ck))
print('last',json.dumps(ck[-1]) if ck else None)
print('first_row',json.dumps(rows[0])[:400])
other=[r for r in rows if r['kind'] not in ('run_start','checkpoint_complete')]
for r in other: print('other',json.dumps(r)[:600])
PY
echo === end

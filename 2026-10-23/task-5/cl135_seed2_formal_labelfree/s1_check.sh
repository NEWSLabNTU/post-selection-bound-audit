nvidia-smi
nvidia-smi --query-compute-apps=gpu_bus_id,pid,process_name,used_memory --format=csv
date -Iseconds
WD=/home/thsxw/unitraj_formal/runtime/task_CL125_formal_s20261007/formal-s20261007-v1
DD=/home/thsxw/unitraj_formal/code/task_CL125_formal_s20261007
echo "== processes of seed 2 (by path)"; ps -eo pid,user,lstart,etime,args | grep -F task_CL125_formal_s20261007 | grep -v grep || echo none
echo "== write domain"; ls -la $WD < /dev/null
echo "== job dir"; ls -la $DD/job < /dev/null
for f in $DD/job/terminal.json; do echo "== $f"; cat $f < /dev/null; echo; done
echo "== job.out tail"; tail -n 8 $DD/job/job.out < /dev/null
echo "== job.err size/tail"; wc -c < $DD/job/job.err; tail -n 20 $DD/job/job.err < /dev/null
for f in $(ls $WD | grep -E 'stderr|\.err$' ); do echo "== $WD/$f"; wc -c < $WD/$f; tail -n 20 $WD/$f | grep -n -i -E "error|traceback" || echo "no error/traceback in tail"; done
for f in $(find $DD -maxdepth 2 -name '*.stderr' -o -maxdepth 2 -name 'entry*.err*' 2>/dev/null); do echo "== $f"; wc -c < $f; tail -n 30 $f | grep -i -E "error|traceback" || echo "no error/traceback in tail"; done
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
print('last',json.dumps(ck[-1]))
print('first_row',json.dumps(rows[0])[:400])
other=[r for r in rows if r['kind'] not in ('run_start','checkpoint_complete')]
for r in other: print('other',json.dumps(r)[:600])
PY
echo "== run dir files"; ls -la $WD/* -d | head -30
echo === end

W=/home/thsxw/cl131/cl1005_multiobj/womd; D=$W/debug3
for i in $(seq 1 50); do grep -q "^rc=" $D/run.log && break; sleep 10; done; date -Iseconds; uptime; nvidia-smi --query-gpu=index,memory.used,memory.free,utilization.gpu --format=csv,noheader
nvidia-smi --query-compute-apps=pid,used_memory --format=csv,noheader -i 0 | while IFS=, read p m; do echo "  pid=$p mem=$m $(ps -o user=,etime=,args= -p $p 2>/dev/null | cut -c1-120)"; done
echo "== debug3"; tail -9 $D/run.log; cat $D/ACCESS_LOG_DEBUG.jsonl | cut -c1-400; ls -la $D/root $D/root/run
echo "== free v1"; cat $W/run_free_v1.log | tail -8
python3 - <<'PY'
import json
D='/home/thsxw/cl131/cl1005_multiobj/womd/debug3/root/'
for f in ('RESULTS_MAIN.json','RESULTS_DESCRIPTIVE.json'):
    try: d=json.load(open(D+f))
    except OSError as e: print(f, e.__class__.__name__); continue
    print(f, sorted(d))
    if 'main' in d:
        print('debug only (40 scenes forwarded, synthetic):', {k: {kk: (round(x['point'],4), x['state_A95'], x['state_AF']) for kk,x in v.items()} for k,v in d['main'].items()}, d['design_reading'])
    else:
        print({k: d[k] for k in ('timing','child_failures','child_command_used','scenes_without_donor','stored_menu_forwards')}); print(json.dumps(d['new_forwards_per_scene']['20261006'])[:600])
PY

nvidia-smi -L >/dev/null
cd /home/thsxw/wf_train
V=/home/thsxw/cl464/venv310/bin/python
$V -B tools/make_config.py imports configs/t1_imports.json run_identity=t1-imports 2>&1 | tail -2
C=configs/t1_imports.json; S=$(sha256sum $C | cut -c1-64)
cd /home/thsxw/wf_train/entry && /usr/bin/python3 -B -I -S entry_launcher.py --config /home/thsxw/wf_train/$C --config-sha256 $S --mode segment --stop-after imports > /home/thsxw/wf_train/logs/t1.out 2> /home/thsxw/wf_train/logs/t1.err; echo "rc=$?"
tail -c 300 /home/thsxw/wf_train/logs/t1.err; echo
/usr/bin/python3 - <<'PY'
import json
d = json.loads(open('/home/thsxw/wf_train/logs/t1.out').read().strip().splitlines()[-1])
print('status', d.get('status'), 'exit', d.get('exit_code'), 'refused', str(d.get('refused'))[:800])
imp = d.get('import_report') or {}
print('sha_problems', imp.get('sha_problems'))
print('issues', json.dumps(imp.get('issues'), ensure_ascii=False)[:3000])
print('route', json.dumps((imp.get('wayformer_route') or {}).get('loaded'), ensure_ascii=False)[:1500])
print('env', json.dumps(d.get('environment') or imp.get('environment'), ensure_ascii=False)[:800])
PY

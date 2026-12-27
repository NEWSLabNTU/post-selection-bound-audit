nvidia-smi --query-gpu=index,memory.free --format=csv,noheader
S=/home/thsxw/cl820/cl823/src/unitraj
test -d $S/datasets || exit 1
sed -n 733,822p $S/datasets/base_dataset.py
grep -n -i "offset" $S/configs/config.yaml $S/configs/*.yaml $S/configs/method/MTR.yaml 2>/dev/null | head
grep -o '"center_offset_of_map[^]]*\]' /home/thsxw/mtr_eval_118_20261212/prod_r1/score_gates_r2/local_r1/job_s07.json | head -2
/home/thsxw/cl820/cl823/venv/bin/python -B - <<'PY'
import json, numpy as np
I = '/home/thsxw/labdrive_home/mtr_formal/nuplan/dev_input_20261212'
rows = [json.loads(x) for x in open(I + '/WINDOWS.jsonl')][::700]
for r in rows:
    z = np.load(I + '/windows/' + r['window_id'] + '/history.npz')
    p, m, c = z['w_map_polylines'], z['w_map_polylines_mask'], z['w_map_polylines_center']
    n = m.sum(1)
    out = {}
    for name, off in (('30', (30., 0.)), ('0', (0., 0.))):
        xy = p[:, :, :2] - np.array(off, np.float32)
        d = np.linalg.norm(xy, axis=-1)
        for how, k in (('all/valid', d.sum(1) / n), ('valid/valid', (d * m).sum(1) / n), ('centre', np.linalg.norm(c[:, :2] - np.array(off, np.float32), axis=1))):
            e = np.diff(k)
            out[name + ' ' + how] = (int((e < 0).sum()), round(float(-e.min()), 6))
    print(r['window_id'][:8], 'points', n.min(), n.max(), 'not full', int((n < m.shape[1]).sum()), json.dumps(out))
PY
echo MAPKEY_END

nvidia-smi --query-gpu=index,memory.free --format=csv,noheader
# read-only: identity fields inside the seed-08 checkpoint, seed 07 beside it
CUDA_VISIBLE_DEVICES= /home/thsxw/cl820/cl823/venv/bin/python -B - <<'EOF_P'
import torch
P = '/home/thsxw/mtr_eval_118_20261212/prod_r1/'
for p in ('score_gates_r2/local_r1/w07.ckpt', 'ckpt_s08_local/epoch=040-b6ed211df6bff4dea.ckpt'):
    c = torch.load(P + p, map_location='cpu', weights_only=False)
    m = c['cl89_meta']
    print(p, {k: (v if len(str(v)) < 200 else str(v)[:200]) for k, v in m.items()} if isinstance(m, dict) else str(m)[:1500])
EOF_P
echo META_DONE

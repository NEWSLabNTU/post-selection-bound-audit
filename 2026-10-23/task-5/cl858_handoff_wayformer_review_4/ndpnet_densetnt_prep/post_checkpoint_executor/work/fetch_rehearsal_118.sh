set -eu
export CUDA_VISIBLE_DEVICES= PYTHONDONTWRITEBYTECODE=1 OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1
/home/thsxw/cl820/cl823/venv/bin/python -B - <<'PY'
import base64,json,torch
from pathlib import Path
r=Path('/home/thsxw/ndpnet_densetnt_evalprep_20261203')
for model in ('ndpnet','densetnt'):
    for name in ('receipt.json','rehearsal.json','predictions.sqlite'):
        p=r/('rehearsal_'+model+'_r2')/name
        print('FILE',json.dumps(dict(name=model+'/'+name,b64=base64.b64encode(p.read_bytes()).decode())))
p=Path('/home/thsxw/ndpnet_densetnt_dense_linux_20261202/serial_20261006_20261007/formal_20261006/last.pt')
s=torch.load(p,map_location='cpu',weights_only=False)
print('DENSE_FORMAL_CURRENT',json.dumps(dict(epoch=s['epoch'],run=s['run'])))
PY

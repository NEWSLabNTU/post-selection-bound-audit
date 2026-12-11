set -eu
R=/home/thsxw/ndpnet_densetnt_evalprep_20261203
B=/mnt/renegade/thsxw/ndpnet_densetnt_evalprep_20261203/recovery_v1/native_v1
export CUDA_VISIBLE_DEVICES= PYTHONDONTWRITEBYTECODE=1 OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1
export TMPDIR="$R/runtime" XDG_CACHE_HOME="$R/runtime" XDG_CONFIG_HOME="$R/runtime" MPLCONFIGDIR="$R/runtime" TORCH_HOME="$R/runtime" CUDA_CACHE_PATH="$R/runtime"
cd "$R"
P=/home/thsxw/cl820/cl823/venv/bin/python
ionice -c2 -n7 nice -n 19 "$P" -B predict_ledger_r4.py --model ndpnet --seed 20261006 --checkpoint /home/thsxw/ndpnet_womd_prep_20261202/one_center_checkpoint/20261006/epoch32.ckpt --inputs "$B" --output "$R/tie_ndpnet_r4" --rehearsal --tie-rehearsal
ionice -c2 -n7 nice -n 19 "$P" -B predict_ledger_r4.py --model densetnt --seed 20261006 --checkpoint /home/thsxw/ndpnet_densetnt_dense_linux_20261202/serial_20261006_20261007/rehearsal_20261006/last.pt --inputs "$B" --output "$R/tie_densetnt_r4" --rehearsal --tie-rehearsal
"$P" -B - <<'PY'
import json,sqlite3
from pathlib import Path
r=Path('.')
both=[]
for model in ('ndpnet','densetnt'):
    db=sqlite3.connect('file:'+str(r/('tie_'+model+'_r4')/'predictions.sqlite')+'?mode=ro',uri=True)
    rows=db.execute('select window_id,sdc_id,anchor,action,consumed_ids,outgoing,incoming from predictions').fetchall()
    assert len(rows)==1
    row=rows[0];assert row[0:4]==('c9584e07f386939f',3242,20,'R:1:194') and row[5:]==(302,3213)
    ids=json.loads(row[4]);assert ids[0]==3242 and ids[-1]==3213 and 302 not in ids and len(ids)==32
    both.append(row);print('TIE_CONSUMPTION',model,json.dumps(row))
assert both[0]==both[1]
print('TIE_JOIN expected=identical observed=identical models=2')
PY

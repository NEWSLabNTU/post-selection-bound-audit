nvidia-smi --query-gpu=index,name,uuid --format=csv,noheader
date +%Y-%m-%dT%H:%M:%S%:z
uname -m
echo "== /tmp3/thsxw_mtr_formal top level"
ls -la /tmp3/thsxw_mtr_formal/
echo "== nuplan_142_inputs entries"
ls -la /tmp3/thsxw_mtr_formal/nuplan_142_inputs/ | head -40
echo "== names containing dev/val/eval under /tmp3/thsxw_mtr_formal (depth 3, names only)"
find /tmp3/thsxw_mtr_formal -maxdepth 3 \( -iname '*dev*' -o -iname '*val*' -o -iname '*eval*' \) -not -path '*/runs/*' 2>/dev/null | head -40
echo "== entry dir"
E=/tmp3/thsxw_mtr_formal/nuplan_short_20261202_a/entry
ls -la "$E" | head -30
echo "== MTR model and dataset source digests in the 142 entry"
find "$E" -path '*unitraj/models/mtr/*' -name '*.py' -o -path '*unitraj/datasets/*' -name '*.py' 2>/dev/null | sort | xargs -r sha256sum | sed "s#$E/##"
find "$E" -name '*_cuda*.so' 2>/dev/null | xargs -r sha256sum | sed "s#$E/##"
echo "== 142 eval python stack (CUDA hidden; import only)"
CUDA_VISIBLE_DEVICES= PYTHONPATH=/home/thsxw/cl464/src/MetaDrive:/home/thsxw/cl464/src/ScenarioNet /home/thsxw/cl464/venv310/bin/python -B - <<'PY' 2>&1 | head -30
import sys, importlib.util, site
print('python', sys.version.split()[0], sys.executable)
try:
    import torch
    print('torch', torch.__version__, 'cuda', torch.version.cuda, 'cudnn', torch.backends.cudnn.version())
except Exception as e:
    print('torch import error', repr(e))
for m in ('numpy', 'h5py', 'pytorch_lightning', 'hydra', 'omegaconf', 'metadrive', 'scenarionet', 'nuplan'):
    s = importlib.util.find_spec(m)
    print('spec', m, s.origin if s else None)
PY
echo "== checkpoint files of the three seeds (names and sizes only)"
for s in 20261006 20261007 20261008; do echo "seed $s"; du -sb /home/thsxw/labdrive_home/mtr_formal/nuplan/$s 2>&1; ls /home/thsxw/labdrive_home/mtr_formal/nuplan/$s 2>&1 | wc -l; ls -la /home/thsxw/labdrive_home/mtr_formal/nuplan/$s 2>&1 | tail -2; done
echo PROBE_142_DONE

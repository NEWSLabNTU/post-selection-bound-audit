nvidia-smi
set -eu
export CUDA_VISIBLE_DEVICES=''
nice -n 19 bash --noprofile --norc -s <<'CL196'
set -eu
for f in /home/thsxw/cl133/src/MetaDrive/metadrive/__init__.py /mnt/evo/thsxw/womd_probe/env_stage0_py39_plan2/lib/python3.9/site-packages/scenarionet/__init__.py /mnt/evo/thsxw/womd_probe/env_stage0_py39_plan2/lib/python3.9/site-packages/scenarionet/common_utils.py; do
  printf '%s\n' "$f"
  head -n 35 "$f"
  sha256sum "$f"
done
CL196

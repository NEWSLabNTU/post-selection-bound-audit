set -eu
R=/home/thsxw/ndpnet_womd_prep_20261202
NAS=/home/thsxw/labdrive_home
DATA="$NAS/ndpnet_densetnt_womd_train_20261202/training"
STORE="$NAS/ndpnet_womd_prep_20261202/store"
SELECTION=/home/thsxw/ndpnet_densetnt_womd_cohort_raw80_20261202/shards/00008.json
cd "$R"
export TMPDIR="$R/tmp" XDG_CACHE_HOME="$R/cache" TORCH_HOME="$R/cache/torch" MPLCONFIGDIR="$R/cache/mpl" PYTHONPATH="$R/deps" PYTHONDONTWRITEBYTECODE=1
PY=/home/thsxw/cl820/cl823/venv/bin/python
"$PY" "$R/ndpnet/formal/womd_data.py" "$DATA/training.tfrecord-00008-of-01000" "$SELECTION" "$R/densetnt/executor/records/scenario_descriptor_set.pb" "$STORE" --raw-sha e3569e30a1fea692d38c89aa4c3981667c304330d74c546c6f0aca1f244ce19c


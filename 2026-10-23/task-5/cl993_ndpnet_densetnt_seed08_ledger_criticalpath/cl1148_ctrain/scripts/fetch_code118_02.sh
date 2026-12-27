nvidia-smi --query-gpu=index,uuid,memory.used,utilization.gpu --format=csv,noheader
# CL1148, read-only: prints the training code of DenseTNT as a base64 tar of small text files. Writes nothing.
D=/home/thsxw/ndpnet_densetnt_dense_linux_20261202; N=/home/thsxw/ndpnet_womd_prep_20261202
sha256sum "$D"/run03/densetnt/formal/*.py "$D"/run03/densetnt/formal/densetnt.yaml "$D"/serial_20261006_20261007/seed_*.py "$D"/formal_20261008_gpu0/seed_*.py "$N"/ndpnet/formal/womd_data.py "$N"/ndpnet/formal/train_womd.py "$N"/ndpnet/executor/native/predictors/NDPNet.py "$N"/ndpnet/executor/native/transforms/target_builder.py
echo B64_BEGIN
tar -cz --exclude=__pycache__ --exclude='*.so' --exclude=build -C "$D" run03/densetnt/formal run03/shared serial_20261006_20261007/seed_control.py serial_20261006_20261007/seed_preflight.py serial_20261006_20261007/seed_worker.py formal_20261008_gpu0/seed_control.py formal_20261008_gpu0/seed_preflight.py formal_20261008_gpu0/seed_worker.py 2>/dev/null | base64 -w 120
echo B64_END

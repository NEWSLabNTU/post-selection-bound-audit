nvidia-smi
set -eu
export CUDA_VISIBLE_DEVICES='' PYTHONDONTWRITEBYTECODE=1
python3 -B - <<'PY'
import pathlib,hashlib,json,shutil
root=pathlib.Path('/mnt/evo/thsxw/womd_train')
base=pathlib.Path('/mnt/evo/thsxw/unitraj_av2_v1/data/h5_trainorder')
assert base.is_dir() and not list(base.iterdir()),'CL207 deletion outcome changed'
free=shutil.disk_usage('/mnt/evo').free
assert free>=156474169700+100000000000,'insufficient space for estimate plus 100 GB'
pilot=root/'pilot'
bindings={
'config_pilot.py':'fad46806c17def1ee478f8efe15d47bf9c0469bc67c63c750753e8c07ce52342',
'write_native_pilot.py':'f48b5888df5560fb5852508ca8425e9fdb5c77bd7b4a7631522bdadc1093c3dd',
'convert_training_pilot.py':'e744a4913bca5819008f3fbf8a307c86b1761c408b8120e37b0b2cfd90bbd969',
'raw_verification.json':'c067429b9fb7f277066ceff95445ea5bc6437e248319a6e823d6bc70bccf3f12',
'pilot_result.json':'1d2ba068bde32cb0bf69efbb734911efa3a3ccc3d56c6bfc4931efce4db97cc0'}
for n,h in bindings.items(): assert hashlib.sha256((pilot/n).read_bytes()).hexdigest()==h,n
assert json.loads((pilot/'raw_verification.json').read_text())['status']=='PASS'
for name in ['cache_v1','converted_v1','cl208_logs']:
    assert not (root/name).exists(),'destination already exists: '+name
raw=root/'raw/training/SHA256SUMS_RAW_TRAIN.txt'
assert hashlib.sha256(raw.read_bytes()).hexdigest()=='a330ef4eef148e5a536045d3fe17a72ae3027e9579833372a34d4c370ec0a46c'
print('PREFLIGHT_JSON',json.dumps(dict(status='PASS',free_bytes=free,required_free_bytes=256474169700,cl207_base_empty=True,pilot_bindings=bindings,raw_check_reused='CL206 100/100',new_output_roots_absent=True)))
PY
df -B1 /mnt/evo

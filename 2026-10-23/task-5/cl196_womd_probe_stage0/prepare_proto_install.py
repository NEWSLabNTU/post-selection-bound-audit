import base64
import hashlib
from pathlib import Path

here=Path(__file__).resolve().parent
proto=here.parent/'cl193_womd_feasibility/sources/causal/protos/causal_labels.proto'
data=proto.read_bytes()
assert hashlib.sha256(data).hexdigest()=='fa6db8b6ee34a6394d1f9746bec7c1585838e986be05b59db3a31d7425382053'
template='''nvidia-smi
set -eu
export CUDA_VISIBLE_DEVICES=''
exec nice -n 19 bash --noprofile --norc -s <<'CL196'
set -eu
root=/mnt/evo/thsxw/womd_probe
code=/home/thsxw/cl131/cl196_womd_stage0
export TMPDIR="$root/tmp" PIP_CACHE_DIR="$root/pip_cache" PYTHONDONTWRITEBYTECODE=1
py="$root/env_stage0_py39/bin/python"
test ! -e "$code/supp01_proto_started.txt"
date -Is > "$code/supp01_proto_started.txt"
set +e
"$py" -m pip install grpcio-tools 'tensorflow==2.11.0' 'numpy>=1.23,<2' > "$code/supp01_proto_install.log" 2>&1
rc=$?
set -e
cat "$code/supp01_proto_install.log"
"$py" -m pip freeze --all > "$code/pip_freeze_supp01_final.txt"
if [ "$rc" -ne 0 ]; then printf 'STOP_PROTO_TOOLCHAIN_INSTALL rc=%s\\n' "$rc"; exit "$rc"; fi
"$py" -m pip check
"$py" - <<'PY'
import base64,hashlib,pathlib
p=pathlib.Path('/home/thsxw/cl131/cl196_womd_stage0/compiled_proto')
p.mkdir(exist_ok=False)
data=base64.b64decode('PAYLOAD')
assert hashlib.sha256(data).hexdigest()=='fa6db8b6ee34a6394d1f9746bec7c1585838e986be05b59db3a31d7425382053'
(p/'causal_labels.proto').write_bytes(data)
PY
set +e
"$py" -m grpc_tools.protoc -I "$code/compiled_proto" --python_out="$code/compiled_proto" "$code/compiled_proto/causal_labels.proto" > "$code/supp01_proto_compile.log" 2>&1
rc=$?
set -e
cat "$code/supp01_proto_compile.log"
if [ "$rc" -ne 0 ]; then printf 'STOP_PROTO_COMPILE rc=%s\\n' "$rc"; exit "$rc"; fi
PYTHONPATH="$code/compiled_proto" "$py" -c 'from causal_labels_pb2 import CausalLabels; print(CausalLabels.DESCRIPTOR.full_name)'
sha256sum "$code/compiled_proto/causal_labels.proto" "$code/compiled_proto/causal_labels_pb2.py"
printf 'PROTO_COMPILE_PASS\\n'
CL196
'''
(here/'supp01_compile_proto_plan1_241.sh').write_bytes(template.replace('PAYLOAD',base64.b64encode(data).decode()).encode())

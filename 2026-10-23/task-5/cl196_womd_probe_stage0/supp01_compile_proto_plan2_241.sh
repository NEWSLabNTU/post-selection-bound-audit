nvidia-smi
set -eu
export CUDA_VISIBLE_DEVICES=''
exec nice -n 19 bash --noprofile --norc -s <<'CL196'
set -eu
root=/mnt/evo/thsxw/womd_probe
code=/home/thsxw/cl131/cl196_womd_stage0
export TMPDIR="$root/tmp" PIP_CACHE_DIR="$root/pip_cache" PYTHONDONTWRITEBYTECODE=1
py="$root/env_stage0_py39_plan2/bin/python"
test ! -e "$code/supp01_proto_started.txt"
date -Is > "$code/supp01_proto_started.txt"
set +e
"$py" -m pip install grpcio-tools 'tensorflow-cpu==2.12.0' 'numpy>=1.23,<2' > "$code/supp01_proto_install.log" 2>&1
rc=$?
set -e
cat "$code/supp01_proto_install.log"
"$py" -m pip freeze --all > "$code/pip_freeze_supp01_final.txt"
if [ "$rc" -ne 0 ]; then printf 'STOP_PROTO_TOOLCHAIN_INSTALL rc=%s\n' "$rc"; exit "$rc"; fi
"$py" -m pip check
"$py" - <<'PY'
import base64,hashlib,pathlib
p=pathlib.Path('/home/thsxw/cl131/cl196_womd_stage0/compiled_proto')
p.mkdir(exist_ok=False)
data=base64.b64decode('LypDb3B5cmlnaHQgMjAyMiBHb29nbGUgTExDCgpMaWNlbnNlZCB1bmRlciB0aGUgQXBhY2hlIExpY2Vuc2UsIFZlcnNpb24gMi4wICh0aGUgIkxpY2Vuc2UiKTsKeW91IG1heSBub3QgdXNlIHRoaXMgZmlsZSBleGNlcHQgaW4gY29tcGxpYW5jZSB3aXRoIHRoZSBMaWNlbnNlLgpZb3UgbWF5IG9idGFpbiBhIGNvcHkgb2YgdGhlIExpY2Vuc2UgYXQKCiAgICBodHRwczovL3d3dy5hcGFjaGUub3JnL2xpY2Vuc2VzL0xJQ0VOU0UtMi4wCgpVbmxlc3MgcmVxdWlyZWQgYnkgYXBwbGljYWJsZSBsYXcgb3IgYWdyZWVkIHRvIGluIHdyaXRpbmcsIHNvZnR3YXJlCmRpc3RyaWJ1dGVkIHVuZGVyIHRoZSBMaWNlbnNlIGlzIGRpc3RyaWJ1dGVkIG9uIGFuICJBUyBJUyIgQkFTSVMsCldJVEhPVVQgV0FSUkFOVElFUyBPUiBDT05ESVRJT05TIE9GIEFOWSBLSU5ELCBlaXRoZXIgZXhwcmVzcyBvciBpbXBsaWVkLgpTZWUgdGhlIExpY2Vuc2UgZm9yIHRoZSBzcGVjaWZpYyBsYW5ndWFnZSBnb3Zlcm5pbmcgcGVybWlzc2lvbnMgYW5kCmxpbWl0YXRpb25zIHVuZGVyIHRoZSBMaWNlbnNlLgo9PT09PT09PT09PT09PT09PT09PT09PT09PT09PT09PT09PT09PT09PT09PT09PT09PT09PT09PT09PT09PT09PT09PT09PT09PSovCgovLyBUaGlzIHByb3RvIGRlZmluZXMgdGhlIGNhdXNhbCBsYWJlbHMuCnN5bnRheCA9ICJwcm90bzIiOwoKcGFja2FnZSB3YXltby5jYXVzYWxfYWdlbnRzOwoKbWVzc2FnZSBDYXVzYWxMYWJlbHMgewogIC8vIFRoZSB1bmlxdWUgSUQgZm9yIHRoZSBzY2VuYXJpby4KICBvcHRpb25hbCBzdHJpbmcgc2NlbmFyaW9faWQgPSAyOwoKICAvLyBBIGxpc3Qgb2YgcmVzdWx0cyBmcm9tIGluZGl2aWR1YWwgbGFiZWxlcnMKICByZXBlYXRlZCBMYWJlbGVyUmVzdWx0cyBsYWJlbGVyX3Jlc3VsdHMgPSAxOwp9CgptZXNzYWdlIExhYmVsZXJSZXN1bHRzIHsKICAvLyBBIGxpc3Qgb2YgY2F1c2FsIGFnZW50IGlkcyBpZGVudGlmaWVkIGJ5IHRoZSBsYWJlbGVyLiBBIGNhdXNhbCBhZ2VudCBpcwogIC8vIGFuIGFnZW50IHdob3NlIG1vZGlmaWNhdGlvbiBjYXVzZXMgdGhlIGdyb3VuZCB0cnV0aCB0cmFqZWN0b3J5IG9mCiAgLy8gdGhlIEFWIHRvIGNoYW5nZS4KICByZXBlYXRlZCBzdHJpbmcgY2F1c2FsX2FnZW50X2lkcyA9IDE7Cn0K')
assert hashlib.sha256(data).hexdigest()=='fa6db8b6ee34a6394d1f9746bec7c1585838e986be05b59db3a31d7425382053'
(p/'causal_labels.proto').write_bytes(data)
PY
set +e
"$py" -m grpc_tools.protoc -I "$code/compiled_proto" --python_out="$code/compiled_proto" "$code/compiled_proto/causal_labels.proto" > "$code/supp01_proto_compile.log" 2>&1
rc=$?
set -e
cat "$code/supp01_proto_compile.log"
if [ "$rc" -ne 0 ]; then printf 'STOP_PROTO_COMPILE rc=%s\n' "$rc"; exit "$rc"; fi
PYTHONPATH="$code/compiled_proto" "$py" -c 'from causal_labels_pb2 import CausalLabels; print(CausalLabels.DESCRIPTOR.full_name)'
sha256sum "$code/compiled_proto/causal_labels.proto" "$code/compiled_proto/causal_labels_pb2.py"
printf 'PROTO_COMPILE_PASS\n'
CL196

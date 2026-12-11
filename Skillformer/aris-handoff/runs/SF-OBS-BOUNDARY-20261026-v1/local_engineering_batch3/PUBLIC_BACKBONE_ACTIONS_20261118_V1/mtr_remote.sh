#!/bin/bash
# Stdin payload for the reviewed 241 read-only action.
set -euo pipefail
export LC_ALL=C
export PATH=/usr/bin:/bin
read -r client_ip client_port server_ip server_port extra <<< "${SSH_CONNECTION:-}"
[[ "$server_ip" == "10.4.42.241" && "$server_port" == "22" && -z "$extra" ]] || {
    printf 'unexpected SSH server address\n' >&2
    exit 3
}
actual_host=$(hostname)
env_root=/home/thsxw/skillformer_obs_boundary_v1/env/sf_server_cu128
printf 'host=%s\narch=%s\n' "$actual_host" "$(uname -m)"
test -x "$env_root/bin/python"
"$env_root/bin/python" -I -S -B - <<'PY'
import ast
from pathlib import Path
import sys

# Inspect installed source metadata and headers only. Do not import torch.
sites = Path(sys.executable).parent.parent / "lib/python3.9/site-packages"
root = sites / "torch"
versions = {}
for node in ast.parse((root / "version.py").read_text(encoding="utf-8")).body:
    if isinstance(node, ast.AnnAssign) and isinstance(node.target, ast.Name):
        if node.target.id in {"__version__", "cuda"}:
            versions[node.target.id] = ast.literal_eval(node.value)
    if isinstance(node, ast.Assign):
        for target in node.targets:
            if isinstance(target, ast.Name) and target.id in {"__version__", "cuda"}:
                versions[target.id] = ast.literal_eval(node.value)
print(f"python={sys.version.split()[0]}")
print(f"torch={versions.get('__version__')}")
print(f"torch_cuda={versions.get('cuda')}")
for header in ("torch/csrc/api/include/torch/torch.h", "ATen/cuda/CUDAContext.h"):
    print(f"torch_header {header}={(root / 'include' / header).is_file()}")
PY

for candidate in "$env_root/bin/nvcc" /usr/local/cuda-12.8/bin/nvcc /usr/local/cuda/bin/nvcc /usr/bin/nvcc; do
    if [[ -x "$candidate" ]]; then
        resolved=$(readlink -f -- "$candidate")
        toolkit_root=$(dirname "$(dirname "$resolved")")
        printf 'nvcc_candidate=%s resolved=%s toolkit_root=%s\n' "$candidate" "$resolved" "$toolkit_root"
        timeout 2s "$candidate" --version || printf 'nvcc_version_query_failed=%s\n' "$candidate"
        timeout 2s "$candidate" --list-gpu-code || printf 'nvcc_arch_query_failed=%s\n' "$candidate"
        for header in "$toolkit_root/include/cuda_runtime.h" "$toolkit_root/targets/x86_64-linux/include/cuda_runtime.h"; do
            [[ ! -r "$header" ]] || printf 'cuda_header=%s\n' "$header"
        done
    fi
done

for tool in /usr/bin/gcc /usr/bin/g++ "$env_root/bin/ninja" /usr/bin/ninja; do
    if [[ -x "$tool" ]]; then
        printf 'build_tool=%s\n' "$tool"
        timeout 3s "$tool" --version
    fi
done
printf 'PROBE_COMPLETE\n'

nvidia-smi
set -eu
export CUDA_VISIBLE_DEVICES=''
nice -n 19 python3 -B - <<'PY'
import ast,pathlib
p=pathlib.Path('/mnt/evo/thsxw/womd_probe/env_stage0_py39/lib/python3.9/site-packages/metadrive/scenario/scenario_description.py')
source=p.read_text()
tree=ast.parse(source)
lines=source.splitlines()
for node in ast.walk(tree):
    if isinstance(node,(ast.FunctionDef,ast.AsyncFunctionDef)) and node.name in ['sanity_check','get_export_file_name','to_dict']:
        print('\n'.join(lines[node.lineno-1:node.end_lineno]))
PY
